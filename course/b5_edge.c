// Standalone check for the fork's AVX-VNNI candidate. Unit scales are exact.
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#include "quants.h"

float ggml_table_f32_f16[65536];

int main(void) {
    enum { blocks = 7, n = blocks * QK8_0 };
    block_q8_0 w[4*blocks] = {0}, x[blocks] = {0};
    ggml_table_f32_f16[0x3c00] = 1.0f;
    int tested = 0;
    for (int trial = 0; trial < 1024; ++trial) {
        for (int i = 0; i < 4*blocks; ++i) {
            w[i].d = 0x3c00;
            for (int j = 0; j < QK8_0; ++j) {
                w[i].qs[j] = (int8_t) ((i*43 + j*101 + trial*13) % 255 - 127);
            }
        }
        for (int i = 0; i < blocks; ++i) {
            x[i].d = 0x3c00;
            for (int j = 0; j < QK8_0; ++j) {
                x[i].qs[j] = (int8_t) ((i*127 + j*73 + trial) % 255 - 127);
            }
        }
        float y[4];
        if (!ggml_vec_dot_q8_0_q8_0_4x1(n, y, w, x)) return 1;
        for (int r = 0; r < 4; ++r) {
            int ref = 0;
            for (int i = 0; i < blocks; ++i) {
                for (int j = 0; j < QK8_0; ++j) ref += w[r*blocks+i].qs[j]*x[i].qs[j];
            }
            if (y[r] != (float) ref) return 2;
            ++tested;
        }
    }
    const float initial[] = {111, 222, 333, 444};
    for (int i = 0; i < 5*blocks; ++i) {
        block_q8_0 * a = i < 4*blocks ? w+i : x+(i-4*blocks);
        for (int j = 0; j < QK8_0; ++j) {
            const int8_t q = a->qs[j];
            a->qs[j] = -128;
            float y[4];
            memcpy(y, initial, sizeof(y));
            if (ggml_vec_dot_q8_0_q8_0_4x1(n, y, w, x) || memcmp(y, initial, sizeof(y))) return 3;
            a->qs[j] = q;
            ++tested;
        }
    }
    printf("%d checks passed\n", tested);
    return 0;
}
