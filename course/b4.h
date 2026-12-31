// Experimental MSVC x64 path for the course fork. Included only by ggml-cpu.c.
#include <intrin.h>
#include <immintrin.h>

enum b4_mode { B4_OFF, B4_AVX2, B4_VNNI };
static enum b4_mode b4_mode;
static bool b4_check;
static volatile LONG64 b4_eligible, b4_verified, b4_fallback;

static void b4_report(void) {
    fprintf(stderr, "B4 rows=%lld checked=%lld fallback=%lld\n",
            b4_eligible, b4_verified, b4_fallback);
}

static void b4_init(void) {
    const char * mode = getenv("QWEN_B4");
    const char * check = getenv("QWEN_B4_CHECK");
    b4_check = check && strcmp(check, "1") == 0;
    if (mode && strcmp(mode, "avx2") == 0) {
        b4_mode = B4_AVX2;
    } else if (mode && strcmp(mode, "vnni") == 0) {
        int regs[4];
        __cpuidex(regs, 7, 0);
        if (regs[0] >= 1) {
            __cpuidex(regs, 7, 1);
            if (regs[0] & (1 << 4)) b4_mode = B4_VNNI;
        }
    }
    if (mode || b4_check) {
        fprintf(stderr, "B4 mode=%s check=%d\n",
                b4_mode == B4_VNNI ? "vnni" : b4_mode == B4_AVX2 ? "avx2" : "off", b4_check);
    }
    if (b4_check) atexit(b4_report);
}

static __forceinline float b4_sum(__m256 v) {
    __m128 a = _mm_add_ps(_mm256_extractf128_ps(v, 1), _mm256_castps256_ps128(v));
    a = _mm_add_ps(a, _mm_movehl_ps(a, a));
    return _mm_cvtss_f32(_mm_add_ss(a, _mm_movehdup_ps(a)));
}

static __forceinline __m256 b4_update(__m256 sum, const block_q8_0 * w,
        __m256i q, __m256i x, __m256i mag, float sx, bool vnni) {
    const __m256i s = _mm256_sign_epi8(q, x);
    __m256i dots;
    if (vnni) {
        dots = _mm256_dpbusd_avx_epi32(_mm256_setzero_si256(), mag, s);
    } else {
        dots = _mm256_madd_epi16(_mm256_maddubs_epi16(mag, s), _mm256_set1_epi16(1));
    }
    const __m256 d = _mm256_set1_ps(ggml_table_f32_f16[w->d] * sx);
    return _mm256_fmadd_ps(d, _mm256_cvtepi32_ps(dots), sum);
}

// Preserve the reference result for arbitrary int8 blocks. If any lane was -128,
// discard the four tentative sums and let the caller recompute using vec_dot.
static __forceinline bool b4_four(int blocks, const block_q8_0 * w, const block_q8_0 * x,
                                  float * out, bool vnni) {
    __m256 s0 = _mm256_setzero_ps(), s1 = s0, s2 = s0, s3 = s0;
    __m256i lowest = _mm256_setzero_si256();
    for (int b = 0; b < blocks; ++b) {
        const block_q8_0 * a = w + b;
        const block_q8_0 * c = a + blocks;
        const block_q8_0 * e = c + blocks;
        const block_q8_0 * g = e + blocks;
        const __m256i v = _mm256_loadu_si256((const __m256i *) x[b].qs);
        const __m256i mag = _mm256_abs_epi8(v);
        const float sx = ggml_table_f32_f16[x[b].d];
        const __m256i q0 = _mm256_loadu_si256((const __m256i *) a->qs);
        const __m256i q1 = _mm256_loadu_si256((const __m256i *) c->qs);
        const __m256i q2 = _mm256_loadu_si256((const __m256i *) e->qs);
        const __m256i q3 = _mm256_loadu_si256((const __m256i *) g->qs);
        lowest = _mm256_min_epi8(_mm256_min_epi8(lowest, v),
                _mm256_min_epi8(_mm256_min_epi8(q0, q1), _mm256_min_epi8(q2, q3)));
        s0 = b4_update(s0, a, q0, v, mag, sx, vnni);
        s1 = b4_update(s1, c, q1, v, mag, sx, vnni);
        s2 = b4_update(s2, e, q2, v, mag, sx, vnni);
        s3 = b4_update(s3, g, q3, v, mag, sx, vnni);
    }
    if (_mm256_movemask_epi8(_mm256_cmpeq_epi8(lowest, _mm256_set1_epi8(-128)))) return false;
    out[0] = b4_sum(s0);
    out[1] = b4_sum(s1);
    out[2] = b4_sum(s2);
    out[3] = b4_sum(s3);
    return true;
}

static __declspec(noinline) void b4_tile(int n, int rows, const char * weights,
        const char * input, float * out, ggml_vec_dot_t dot) {
    const int blocks = n / QK8_0;
    const block_q8_0 * w = (const block_q8_0 *) weights;
    const block_q8_0 * x = (const block_q8_0 *) input;
    int verified = 0, fallback = 0;
    for (int r = 0; r < rows;) {
        const block_q8_0 * a = w + (size_t) r * blocks;
        int count = 1;
        bool done = false;
        if (b4_mode != B4_OFF && r + 4 <= rows) {
            count = 4;
            done = b4_mode == B4_VNNI ? b4_four(blocks, a, x, out + r, true)
                                      : b4_four(blocks, a, x, out + r, false);
        }
        if (!done || b4_check) {
            for (int j = 0; j < count; ++j) {
                float ref;
                dot(n, &ref, 0, a + (size_t) j * blocks, 0, x, 0, 1);
                if (done) {
                    GGML_ASSERT(memcmp(out + r + j, &ref, sizeof(ref)) == 0);
                    ++verified;
                } else {
                    out[r + j] = ref;
                    ++fallback;
                }
            }
        }
        r += count;
    }
    if (b4_check) {
        _InterlockedExchangeAdd64(&b4_eligible, rows);
        _InterlockedExchangeAdd64(&b4_verified, verified);
        _InterlockedExchangeAdd64(&b4_fallback, fallback);
    }
}
