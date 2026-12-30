#include "q8.h"

// Separate translation unit, no LTO. One Python call per timing sample.
__declspec(dllexport) int run_q8(int variant, const q8_block *w, const q8_block *x,
                                 float *y, int rows, int blocks, int repeats) {
    static matvec_fn *const functions[] = {scalar, automatic, avx2, deferred, broadcast, four_rows};
    if ((unsigned) variant >= sizeof functions / sizeof functions[0] ||
        rows <= 0 || blocks <= 0 || rows > INT32_MAX / blocks ||
        repeats <= 0 || !x || !w || !y) return 0;
    matvec_fn *fn = functions[variant];
    for (int i = 0; i < repeats; ++i) fn(w, x, y, rows, blocks);
    return 1;
}
