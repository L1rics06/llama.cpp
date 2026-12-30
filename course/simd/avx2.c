#include "q8.h"

// Each lane holds a[2*i]*b[2*i] + a[2*i+1]*b[2*i+1].
static inline __m256i pairs16(const int8_t *a, const int8_t *b) {
    __m128i u = _mm_loadu_si128((const __m128i *) a);
    __m128i v = _mm_loadu_si128((const __m128i *) b);
    return _mm256_madd_epi16(_mm256_cvtepi8_epi16(u), _mm256_cvtepi8_epi16(v));
}

static inline __m256i partial32(const int8_t *a, const int8_t *b) {
    return _mm256_add_epi32(pairs16(a, b), pairs16(a + 16, b + 16));
}

static inline int32_t reduce_i32(__m256i v) {
    __m128i s = _mm_add_epi32(_mm256_castsi256_si128(v), _mm256_extracti128_si256(v, 1));
    s = _mm_add_epi32(s, _mm_srli_si128(s, 8));
    s = _mm_add_epi32(s, _mm_srli_si128(s, 4));
    return _mm_cvtsi128_si32(s);
}

// Preserve the original order of floating-point additions.
void avx2(const q8_block *w, const q8_block *x, float *y, int rows, int blocks) {
    for (int r = 0; r < rows; ++r) {
        float sum = 0;
        for (int b = 0; b < blocks; ++b) {
            const q8_block *a = &w[r * blocks + b];
            int32_t dot = reduce_i32(partial32(a->q, x[b].q));
            sum += (float) dot * scale_product(a, &x[b]);
        }
        y[r] = sum;
    }
}

static inline float reduce_f32(__m256 v) {
    __m128 s = _mm_add_ps(_mm256_castps256_ps128(v), _mm256_extractf128_ps(v, 1));
    s = _mm_add_ps(s, _mm_movehl_ps(s, s));
    return _mm_cvtss_f32(_mm_add_ss(s, _mm_shuffle_ps(s, s, 0x55)));
}

// Apply the correct scale per block, but reduce eight float lanes only once per row.
void deferred(const q8_block *w, const q8_block *x, float *y, int rows, int blocks) {
    for (int r = 0; r < rows; ++r) {
        __m256 sums = _mm256_setzero_ps();
        for (int b = 0; b < blocks; ++b) {
            const q8_block *a = &w[r * blocks + b];
            __m256 parts = _mm256_cvtepi32_ps(partial32(a->q, x[b].q));
            __m256 scales = _mm256_set1_ps(scale_product(a, &x[b]));
            sums = _mm256_add_ps(sums, _mm256_mul_ps(parts, scales));
        }
        y[r] = reduce_f32(sums);
    }
}

// Broadcast the raw half first. No lane depends on the previous float accumulator.
static inline __m256 scale8(const q8_block *a) {
    return _mm256_cvtph_ps(_mm_set1_epi16((short) a->scale));
}

static inline __m256 scaled_parts(const q8_block *a, const q8_block *x, __m256 sx) {
    __m256 parts = _mm256_cvtepi32_ps(partial32(a->q, x->q));
    return _mm256_mul_ps(parts, _mm256_mul_ps(scale8(a), sx));
}

void broadcast(const q8_block *w, const q8_block *x, float *y, int rows, int blocks) {
    for (int r = 0; r < rows; ++r) {
        __m256 sums = _mm256_setzero_ps();
        for (int b = 0; b < blocks; ++b) {
            const q8_block *a = &w[r * blocks + b];
            sums = _mm256_add_ps(sums, scaled_parts(a, &x[b], scale8(&x[b])));
        }
        y[r] = reduce_f32(sums);
    }
}

// Reuse the same input block across four independent output rows.
void four_rows(const q8_block *w, const q8_block *x, float *y, int rows, int blocks) {
    int r = 0;
    for (; r <= rows - 4; r += 4) {
        __m256 s0 = _mm256_setzero_ps(), s1 = s0, s2 = s0, s3 = s0;
        for (int b = 0; b < blocks; ++b) {
            const q8_block *a = &w[r * blocks + b];
            __m256 sx = scale8(&x[b]);
            s0 = _mm256_add_ps(s0, scaled_parts(a,              &x[b], sx));
            s1 = _mm256_add_ps(s1, scaled_parts(a + blocks,     &x[b], sx));
            s2 = _mm256_add_ps(s2, scaled_parts(a + 2 * blocks, &x[b], sx));
            s3 = _mm256_add_ps(s3, scaled_parts(a + 3 * blocks, &x[b], sx));
        }
        y[r]     = reduce_f32(s0);
        y[r + 1] = reduce_f32(s1);
        y[r + 2] = reduce_f32(s2);
        y[r + 3] = reduce_f32(s3);
    }
    if (r < rows) broadcast(w + r * blocks, x, y + r, rows - r, blocks);
}
