"""B3: compare the installed ggml callback, isolated upstream builds and course C kernels."""

import argparse
import ctypes as ct
import os
from pathlib import Path
import subprocess
from time import perf_counter_ns

import numpy as np

import b_simd as b
from a2_fetch import digest
from a3_run import save
from bench import ROOT, RUNS

BUILD = ROOT / "build-course-b3"
CPU = ROOT / "build-course-cpu"
BIN = CPU / "bin/Release"
QUANTS = ROOT / "ggml/src/ggml-cpu/arch/x86/quants.c"
DOT = "ggml_vec_dot_q8_0_q8_0"
NAMES = ("msvc", "clang", "b2", "abi", "mixed1", "mixed4", "up_vnni", "vnni4")
ALL = NAMES + ("lut4", "swap4", "lut_v", "swap_v")
FOCUS = ("msvc", "clang", "mixed4", "lut4", "swap4", "up_vnni", "lut_v", "swap_v")
FLAGS = ["-O3", "-mavx2", "-mf16c", "-mfma", "-ffp-contract=off"]


def build():
    BUILD.mkdir(exist_ok=True)
    commands = []

    def compile_step(*cmd):
        subprocess.run(cmd, cwd=BUILD, check=True)
        commands.append(list(cmd))

    common = ["clang", *FLAGS, "-std=c11", "-DNDEBUG", "-I../ggml/include",
              "-I../ggml/src", "-I../ggml/src/ggml-cpu", "-c"]
    for obj, symbol, flags in [("dot", DOT, []), ("up_vnni", "upstream_vnni",
                               ["-mavxvnni", f"-D{DOT}=upstream_vnni"])]:
        compile_step(*common, *flags, "-emit-llvm", "../ggml/src/ggml-cpu/arch/x86/quants.c",
                     "-o", obj + "-all.bc")
        compile_step("llvm-extract", "--func=" + symbol, "--recursive", obj + "-all.bc", "-o", obj + ".bc")
        compile_step("clang", *FLAGS, *flags[:1], "-c", obj + ".bc", "-o", obj + ".obj")
    for obj, src, flags in [("mixed", "b3/mixed.c", []), ("vnni", "b3/mixed.c", ["-mavxvnni"]),
                            ("avx2", "simd/avx2.c", []), ("compare", "b3/compare.c", [])]:
        compile_step(*common, *flags, "../course/" + src, "-o", obj + ".obj")
    compile_step("clang", "-shared", "-fuse-ld=lld", "compare.obj", "dot.obj", "up_vnni.obj",
                 "avx2.obj", "mixed.obj", "vnni.obj", "../build-course-cpu/ggml/src/Release/ggml-cpu.lib",
                 "-o", "b3.dll")
    return commands


def disassemble(out):
    installed = CPU / "ggml/src/ggml-cpu.dir/Release/ggml-cpu/arch/x86/quants.c.obj"
    for name, obj, symbol in zip(ALL, [installed, "dot.obj", "avx2.obj", "mixed.obj", "mixed.obj",
                                      "mixed.obj", "up_vnni.obj", "vnni.obj",
                                      "mixed.obj", "mixed.obj", "vnni.obj", "vnni.obj"],
                                 [DOT, DOT, "four_rows", "course_dot", "mixed1", "mixed4",
                                  "upstream_vnni", "vnni4", "lut4", "swap4", "lut_v", "swap_v"]):
        listing = subprocess.check_output(["llvm-objdump", "-d", "--no-show-raw-insn",
                        "--x86-asm-syntax=intel", "--disassemble-symbols=" + symbol, obj],
                        cwd=BUILD, text=True)
        code = listing[listing.index(f"<{symbol}>:"):]
        expected = "vpdpbusd" if name in ("up_vnni", "vnni4", "lut_v", "swap_v") else "vpmaddwd"
        if expected not in code:
            raise ValueError(f"{name}: expected {expected}")
        (out / f"{name}.asm").write_text(code.rstrip() + "\n", encoding="utf8")


def library():
    with os.add_dll_directory(str(BIN)):
        dll = ct.CDLL(str(BUILD / "b3.dll"))
    support = dll.prepare()
    if support < 0:
        raise RuntimeError("Expected a single-row AVX2 ggml Q8_0 dot callback")
    run = dll.run_q8
    run.argtypes = [ct.c_int, ct.c_void_p, ct.c_void_p, ct.c_void_p, ct.c_int, ct.c_int, ct.c_int]
    run.restype = ct.c_int
    return run, NAMES if support else NAMES[:6]


def verify(run, names, w, x):
    if np.any(x["q"] == -128) or np.any(w["q"] == -128):
        raise ValueError("Only normal Q8_0 codes [-127,127] are compared with upstream")
    xd = x["q"] * x["scale"].astype(np.float64)[:, None]
    ref, scale = [], []
    for start in range(0, len(w), 512):
        chunk = w[start:start + 512]
        products = chunk["q"] * chunk["scale"].astype(np.float64)[:, :, None] * xd
        ref.extend(products.sum(axis=(1, 2)))
        scale.extend(np.abs(products).sum(axis=(1, 2)))
    ref = np.array(ref)
    results, checks = [], {}
    for i, name in enumerate(names):
        y = np.full(len(w), np.nan, np.float32)
        if not run(ALL.index(name), *b.arguments(w, x, y), 1):
            raise ValueError(name)
        error = np.abs(y - ref)
        if not np.all(error <= np.array(scale)*1e-5 + 1e-9):
            raise ValueError(f"{name}: numerical mismatch")
        results.append(y)
        checks[name] = dict(max_error=float(error.max()), checksum=float(y.sum(dtype=np.float64)),
                            max_delta_msvc=float(np.max(np.abs(y - results[0]))),
                            different_rows=int(np.count_nonzero(y != results[0])))
    return results, checks


def order(n, trial):
    offsets = [0] + [(i+1)//2 if i % 2 else -(i//2) for i in range(1, n)]
    return [(trial + delta) % n for delta in offsets]


def measure(run, names, w, x, outputs, case):
    y = np.empty(len(w), np.float32)
    args = b.arguments(w, x, y)

    def timed(i, count):
        variant = ALL.index(names[i])
        start = perf_counter_ns()
        ok = run(variant, *args, count)
        elapsed = perf_counter_ns() - start
        if not ok or elapsed <= 0 or not np.array_equal(outputs[i], y):
            raise ValueError("Invalid timing")
        return elapsed

    counts = []
    for i in range(len(names)):
        count = 1
        while (elapsed := timed(i, count)) < 5_000_000:
            count *= 2
        counts.append(max(1, round(count * 35_000_000 / elapsed)))
    for trial in range(2 * len(names)):
        for position, i in enumerate(order(len(names), trial), 1):
            count = counts[i]
            timed(i, 1)
            ns = timed(i, count)
            yield dict(case=case, trial=trial+1, position=position, kernel=names[i], rows=len(w),
                       blocks=len(x), repeats=count, elapsed_ns=ns, ns_per_row=ns/(len(w)*count))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=RUNS / "b3")
    parser.add_argument("--reverse", action="store_true")
    parser.add_argument("--focus", action="store_true", help="Compare lookup and sign reuse")
    out_args = parser.parse_args()
    out = out_args.out
    out.mkdir(exist_ok=True, parents=True)
    if (out / "raw.csv").exists():
        parser.error("Choose a fresh directory")
    commands = build()
    disassemble(out)
    run, names = library()
    if out_args.focus:
        names = FOCUS if len(names) == 8 else ("msvc", "clang", "mixed1", "mixed4", "lut4", "swap4")
    print("Kernels:", names, flush=True)
    wq, source = b.real_weights()
    x = b.synthetic((64,), b.SEED)
    checks = {}
    raw = []
    inputs = [("synthetic-8", 8), ("synthetic-128", 128), ("synthetic-2048", 2048),
              ("synthetic-32768", 32768), ("qwen-2048", None)]
    if out_args.reverse:
        inputs.reverse()
    with b.performance_core() as cpu:
        for case, n in inputs:
            w = b.synthetic((n, 64), b.SEED+n) if n else wq
            outputs, checks[case] = verify(run, names, w, x)
            measurements = list(measure(run, names, w, x, outputs, case))
            raw.extend(measurements)
            print(case, [round(float(np.median([s["ns_per_row"] for s in measurements if s["kernel"] == k])), 2)
                         for k in names], flush=True)
    files = [QUANTS, Path(__file__), Path(b.__file__), *sorted((ROOT / "course/b3").glob("*.c")),
             b.SRC / "q8.h", b.SRC / "avx2.c", BIN / "ggml-cpu.dll", BIN / "ggml-base.dll"]
    save(out / "manifest.json", dict(names=names, weights=source, seed=b.SEED, affinity=cpu, checks=checks,
         compiler=subprocess.check_output(["clang", "--version"], text=True).splitlines()[0],
         numpy=np.__version__, commands=commands, reverse=out_args.reverse,
         hashes={f.relative_to(ROOT).as_posix(): digest(f) for f in files}))
    b.write_table(out / "raw.csv", raw)


if __name__ == "__main__":
    main()
