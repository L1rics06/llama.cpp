// Connect both upstream builds to the same matrix loop. No Python call per row.
#include "../simd/q8.h"
#include "ggml-cpu.h"
#include <intrin.h>

// The isolated Clang object uses the upstream half-to-float lookup convention.
// The deployed MSVC DLL initializes and owns its own table via ggml_cpu_init.
float ggml_table_f32_f16[65536];
static ggml_vec_dot_t deployed;
extern void ggml_vec_dot_q8_0_q8_0(int, float *, size_t, const void *, size_t,
                                    const void *, size_t, int);
extern void course_dot(int, float *, size_t, const void *, size_t, const void *, size_t, int);
extern void upstream_vnni(int, float *, size_t, const void *, size_t, const void *, size_t, int);
matvec_fn mixed1, mixed4, vnni4;
matvec_fn lut4, swap4, lut_v, swap_v;
static int ready, has_vnni;

__declspec(dllexport) int prepare(void) {
    int regs[4];
    __cpuidex(regs, 7, 1);
    has_vnni = (regs[0] >> 4) & 1;
    ggml_cpu_init();
    const struct ggml_type_traits_cpu *traits = ggml_get_type_traits_cpu(GGML_TYPE_Q8_0);
    if (!traits || !traits->vec_dot || traits->vec_dot_type != GGML_TYPE_Q8_0 ||
        traits->nrows != 1 || !ggml_cpu_has_avx2()) return -1;
    deployed = traits->vec_dot;
    for (int i = 0; i < 65536; ++i) ggml_table_f32_f16[i] = _cvtsh_ss((uint16_t)i);
    ready = 1;
    return has_vnni;
}

static void msvc_dot(const q8_block *w, const q8_block *x, float *y, int rows, int blocks) {
    for (int r = 0; r < rows; ++r)
        deployed(32 * blocks, y + r, 0, w + r * blocks, 0, x, 0, 1);
}

static void clang_dot(const q8_block *w, const q8_block *x, float *y, int rows, int blocks) {
    for (int r = 0; r < rows; ++r)
        ggml_vec_dot_q8_0_q8_0(32 * blocks, y + r, 0, w + r * blocks, 0, x, 0, 1);
}

static void course_abi(const q8_block *w, const q8_block *x, float *y, int rows, int blocks) {
    for (int r = 0; r < rows; ++r)
        course_dot(32 * blocks, y + r, 0, w + r * blocks, 0, x, 0, 1);
}

static void vnni_dot(const q8_block *w, const q8_block *x, float *y, int rows, int blocks) {
    for (int r = 0; r < rows; ++r)
        upstream_vnni(32 * blocks, y + r, 0, w + r * blocks, 0, x, 0, 1);
}

__declspec(dllexport) int run_q8(int variant, const q8_block *w, const q8_block *x,
                                 float *y, int rows, int blocks, int repeats) {
    static matvec_fn *const functions[] = {
        msvc_dot, clang_dot, four_rows, course_abi, mixed1, mixed4, vnni_dot, vnni4,
        lut4, swap4, lut_v, swap_v
    };
    if (!ready || (unsigned) variant >= 12 ||
        ((variant == 6 || variant == 7 || variant >= 10) && !has_vnni) ||
        rows <= 0 || blocks <= 0 || blocks > INT32_MAX/32 || rows > INT32_MAX/blocks ||
        repeats <= 0 || !x || !w || !y) return 0;
    matvec_fn *fn = functions[variant];
    for (int i = 0; i < repeats; ++i) fn(w, x, y, rows, blocks);
    return 1;
}
