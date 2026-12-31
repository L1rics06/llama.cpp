// Exercise the actual tile function with integer-exact inputs and a counting fallback.
#define _CRT_SECURE_NO_WARNINGS
#include <assert.h>
#include <stdio.h>
#include <stdlib.h>
#include <windows.h>
#include "ggml-cpu.h"
#include "quants.h"

#undef GGML_ASSERT
#define GGML_ASSERT(x) assert(x)
static float ggml_table_f32_f16[65536];
#include "b4.h"

static int calls;
static float reference(int blocks, const block_q8_0 * w, const block_q8_0 * x) {
    int sum = 0;
    for (int b = 0; b < blocks; ++b) {
        for (int i = 0; i < QK8_0; ++i) sum += w[b].qs[i] * x[b].qs[i];
    }
    return (float) sum;
}

static void dot(int n, float * s, size_t bs, const void * w, size_t bw,
                const void * x, size_t bx, int nrc) {
    assert(bs == 0 && bw == 0 && bx == 0 && nrc == 1);
    ++calls;
    *s = reference(n / QK8_0, w, x);
}

int main(void) {
    enum { blocks = 7 };
    block_q8_0 w[16 * blocks] = {0}, x[blocks] = {0};
    ggml_table_f32_f16[0] = 1.0f;
    int cases = 0;
    for (int mode = B4_AVX2; mode <= B4_VNNI; ++mode) {
        b4_mode = (enum b4_mode) mode;
        for (int rows = 1; rows <= 16; ++rows) {
            for (int bad = -2; bad < rows; ++bad) {
                for (int i = 0; i < rows * blocks; ++i)
                    for (int j = 0; j < QK8_0; ++j)
                        w[i].qs[j] = (int8_t) ((i*127 + j*43) % 255 - 127);
                for (int i = 0; i < blocks; ++i)
                    for (int j = 0; j < QK8_0; ++j)
                        x[i].qs[j] = (int8_t) ((i*32 + j*91) % 255 - 127);
                if (bad == -1) x[blocks-1].qs[31] = -128;
                if (bad >= 0) w[(bad+1)*blocks-1].qs[31] = -128;
                float out[18] = {0};
                out[0] = out[rows+1] = 987.0f;
                calls = 0;
                b4_tile(blocks*32, rows, (const char *) w, (const char *) x, out+1, dot);
                assert(out[0] == 987.0f && out[rows+1] == 987.0f);
                int expected = rows % 4;
                if (bad == -1) expected = rows;
                if (bad >= 0 && bad < rows - rows % 4) expected += 4;
                assert(calls == expected);
                for (int r = 0; r < rows; ++r)
                    assert(out[r+1] == reference(blocks, w + r*blocks, x));
                ++cases;
            }
        }
    }
    printf("%d B4 tile checks passed\n", cases);
    return 0;
}
