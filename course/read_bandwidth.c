// Independent sequential-read check for the x64 AVX2 course build.
// Each worker reads a separate contiguous range. XOR keeps every load observable.
#include <immintrin.h>
#include <omp.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

enum { BYTES = 512 * 1024 * 1024, PASSES = 4, REPEATS = 5 };

static __declspec(noinline) uint64_t scan(const __m256i *data, int threads) {
    const int chunks = BYTES / 128;
    uint64_t checksum = 0;
#pragma omp parallel num_threads(threads) reduction(^:checksum)
    {
        if (omp_get_num_threads() != threads) abort();
        __m256i a = _mm256_setzero_si256(), b = a, c = a, d = a;
        int i;
#pragma omp for schedule(static)
        for (i = 0; i < chunks; ++i) {
            const __m256i *p = data + 4 * i;
            a = _mm256_xor_si256(a, _mm256_load_si256(p));
            b = _mm256_xor_si256(b, _mm256_load_si256(p + 1));
            c = _mm256_xor_si256(c, _mm256_load_si256(p + 2));
            d = _mm256_xor_si256(d, _mm256_load_si256(p + 3));
        }
        __m256i v = _mm256_xor_si256(_mm256_xor_si256(a, b), _mm256_xor_si256(c, d));
        uint64_t lanes[4];
        _mm256_storeu_si256((__m256i *)lanes, v);
        checksum ^= lanes[0] ^ lanes[1] ^ lanes[2] ^ lanes[3];
    }
    return checksum;
}

int main(void) {
    uint64_t *data = (uint64_t *)_aligned_malloc(BYTES, 64);
    if (!data) return 1;
    uint64_t expected = 0;
    for (size_t i = 0; i < BYTES / sizeof(*data); ++i) {
        data[i] = (i + 1) * UINT64_C(0x9e3779b97f4a7c15);
        expected ^= data[i];
    }
    const int counts[] = {1, 2, 4, 6, 8, 14, 20};
    omp_set_dynamic(0);
    puts("threads,repeat,bytes_read,seconds,GB_per_s");
    for (int i = 0; i < 7; ++i) {
        int n = counts[i];
        if (scan((const __m256i *)data, n) != expected) return 2;
        for (int j = 1; j <= REPEATS; ++j) {
            double start = omp_get_wtime();
            for (int p = 0; p < PASSES; ++p) {
                if (scan((const __m256i *)data, n) != expected) return 2;
            }
            double seconds = omp_get_wtime() - start;
            uint64_t bytes = (uint64_t)BYTES * PASSES;
            printf("%d,%d,%llu,%.9f,%.6f\n", n, j, (unsigned long long)bytes,
                   seconds, bytes / seconds * 1e-9);
        }
    }
    _aligned_free(data);
    return 0;
}
