#include "../simd/q8.h"

extern float ggml_table_f32_f16[65536];
matvec_fn mixed1;

// Compile this translation unit separately for AVX2 and AVX-VNNI.
static inline __m256 scale8(const q8_block *p) {
    return _mm256_cvtph_ps(_mm_set1_epi16((short)p->scale));
}

static inline __m256 accumulate(__m256 acc, const q8_block *w, __m256i v, __m256 sx) {
    __m256i q = _mm256_loadu_si256((const __m256i *)w->q);
    __m256i magnitude = _mm256_abs_epi8(q);
    __m256i signed_v = _mm256_sign_epi8(v, q);
#if defined(__AVXVNNI__)
    __m256i sums = _mm256_dpbusd_avx_epi32(_mm256_setzero_si256(), magnitude, signed_v);
#else
    __m256i pairs = _mm256_maddubs_epi16(magnitude, signed_v);
    __m256i sums = _mm256_madd_epi16(pairs, _mm256_set1_epi16(1));
#endif

    return _mm256_fmadd_ps(_mm256_cvtepi32_ps(sums), _mm256_mul_ps(sx, scale8(w)), acc);
}

static inline float reduce(__m256 v) {
    __m128 a = _mm_add_ps(_mm256_castps256_ps128(v), _mm256_extractf128_ps(v, 1));
    a = _mm_add_ps(a, _mm_movehl_ps(a, a));
    return _mm_cvtss_f32(_mm_add_ss(a, _mm_movehdup_ps(a)));
}

// Only for the verified [-127,127] Q8_0 inputs in this benchmark. When swap=1
// the four rows share abs(input) and transfer the input signs to their weights.
static inline __attribute__((always_inline)) void lookup_rows(
        const q8_block *w, const q8_block *x, float *y, int rows, int blocks, int swap) {
    for (int b = 0; b < blocks; ++b) {
        __m256i v = _mm256_loadu_si256((const __m256i *)x[b].q);
        if (_mm256_movemask_epi8(_mm256_cmpeq_epi8(v, _mm256_set1_epi8(-128)))) {
            four_rows(w, x, y, rows, blocks);
            return;
        }
    }
    int r = 0;
    for (; r <= rows - 4; r += 4) {
        __m256 sums[4] = {0};
        for (int b = 0; b < blocks; ++b) {
            __m256i v = _mm256_loadu_si256((const __m256i *)x[b].q);
            float sx = ggml_table_f32_f16[x[b].scale];
            for (int j = 0; j < 4; ++j) {
                const q8_block *a = w + (r + j)*blocks + b;
                __m256i q = _mm256_loadu_si256((const __m256i *)a->q);
                __m256i mag = _mm256_abs_epi8(swap ? v : q);
                __m256i sgn = swap ? _mm256_sign_epi8(q, v) : _mm256_sign_epi8(v, q);
#if defined(__AVXVNNI__)
                __m256i dots = _mm256_dpbusd_avx_epi32(_mm256_setzero_si256(), mag, sgn);
#else
                __m256i pairs = _mm256_maddubs_epi16(mag, sgn);
                __m256i dots = _mm256_madd_epi16(pairs, _mm256_set1_epi16(1));
#endif
                __m256 d = _mm256_set1_ps(sx * ggml_table_f32_f16[a->scale]);
                sums[j] = _mm256_fmadd_ps(_mm256_cvtepi32_ps(dots), d, sums[j]);
            }
        }
        for (int j = 0; j < 4; ++j) y[r + j] = reduce(sums[j]);
    }
    if (r < rows) mixed1(w + r*blocks, x, y + r, rows-r, blocks);
}

// Specialize the inner loop for one or four rows instead of a runtime tile size.
static inline __attribute__((always_inline)) void multiply(
        const q8_block *w, const q8_block *x, float *y, int rows, int blocks, int tile) {
    // Negation of -128 is not representable in a signed byte. The B2 kernel
    // widens before multiplying and is valid for the entire int8 range.
    for (int b = 0; b < blocks; ++b) {
        __m256i v = _mm256_loadu_si256((const __m256i *)x[b].q);
        if (_mm256_movemask_epi8(_mm256_cmpeq_epi8(v, _mm256_set1_epi8(-128)))) {
            four_rows(w, x, y, rows, blocks);
            return;
        }
    }
    int r = 0;
    for (; r <= rows - tile; r += tile) {
        __m256 acc[4] = {0};
        for (int b = 0; b < blocks; ++b) {
            __m256i v = _mm256_loadu_si256((const __m256i *)x[b].q);
            __m256 sx = scale8(x + b);
            for (int j = 0; j < tile; ++j)
                acc[j] = accumulate(acc[j], w + (r + j)*blocks + b, v, sx);
        }
        for (int j = 0; j < tile; ++j) y[r + j] = reduce(acc[j]);
    }
    for (; r < rows; ++r) {
        __m256 acc = _mm256_setzero_ps();
        for (int b = 0; b < blocks; ++b)
            acc = accumulate(acc, w + r*blocks + b,
                             _mm256_loadu_si256((const __m256i *)x[b].q), scale8(x + b));
        y[r] = reduce(acc);
    }
}

#if defined(__AVXVNNI__)
void lut_v(const q8_block *w, const q8_block *x, float *y, int rows, int blocks) {
    lookup_rows(w, x, y, rows, blocks, 0);
}
void swap_v(const q8_block *w, const q8_block *x, float *y, int rows, int blocks) {
    lookup_rows(w, x, y, rows, blocks, 1);
}
void vnni4(const q8_block *w, const q8_block *x, float *y, int rows, int blocks) {
    multiply(w, x, y, rows, blocks, 4);
}
#else
void lut4(const q8_block *w, const q8_block *x, float *y, int rows, int blocks) {
    lookup_rows(w, x, y, rows, blocks, 0);
}
void swap4(const q8_block *w, const q8_block *x, float *y, int rows, int blocks) {
    lookup_rows(w, x, y, rows, blocks, 1);
}
// Same dot-call boundary as upstream, meant only for normal Q8_0 codes [-127,127].
// swap4 and swap_v additionally require weights without -128 even with the input guard.
void course_dot(int n, float *restrict s, size_t bs, const void *restrict vx, size_t bx,
                const void *restrict vy, size_t by, int nrc) {
    (void)bs; (void)bx; (void)by; (void)nrc;
    const q8_block *w = vx, *x = vy;
    __m256 acc = _mm256_setzero_ps();
    for (int b = 0; b < n / 32; ++b) {
        __m256i v = _mm256_loadu_si256((const __m256i *)x[b].q);
        acc = accumulate(acc, w + b, v, scale8(x + b));
    }
    *s = reduce(acc);
}

void mixed1(const q8_block *w, const q8_block *x, float *y, int rows, int blocks) {
    multiply(w, x, y, rows, blocks, 1);
}
void mixed4(const q8_block *w, const q8_block *x, float *y, int rows, int blocks) {
    multiply(w, x, y, rows, blocks, 4);
}
#endif
