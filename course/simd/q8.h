#pragma once
#include <immintrin.h>
#include <stdint.h>

// Same on-disk layout as GGUF Q8_0. The scale contains binary16 bits.
typedef struct {
    uint16_t scale;
    int8_t q[32];
} q8_block;
_Static_assert(sizeof(q8_block) == 34, "Unexpected Q8 padding");

static inline float scale_product(const q8_block *a, const q8_block *b) {
    return _cvtsh_ss(a->scale) * _cvtsh_ss(b->scale);
}

typedef void matvec_fn(const q8_block *, const q8_block *, float *, int, int);
matvec_fn scalar, automatic, avx2, deferred, broadcast, four_rows;
