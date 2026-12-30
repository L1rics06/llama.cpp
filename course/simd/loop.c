#include "q8.h"

// This file is compiled twice with different vectorizer flags.
static inline int32_t dot32(const int8_t *a, const int8_t *b) {
    int32_t sum = 0;
    for (int i = 0; i < 32; ++i) {
        sum += (int32_t) a[i] * b[i];
    }
    return sum;
}

void KERNEL(const q8_block *w, const q8_block *x, float *y, int rows, int blocks) {
    for (int r = 0; r < rows; ++r) {
        float sum = 0;
        for (int b = 0; b < blocks; ++b) {
            const q8_block *a = &w[r * blocks + b];
            int32_t dot = dot32(a->q, x[b].q);
            sum += (float) dot * scale_product(a, &x[b]);
        }
        y[r] = sum;
    }
}
