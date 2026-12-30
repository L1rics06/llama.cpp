"""Build, verify and benchmark single-threaded Windows x64 Q8 matvecs."""

import argparse
from contextlib import contextmanager
import csv
import ctypes as ct
import json
from pathlib import Path
import platform
import re
import statistics
import subprocess
from time import perf_counter_ns

import numpy as np

from a2_fetch import BASE, digest
from a3_cores import cpu_sets
from a3_run import save
from bench import ROOT, RUNS

SRC = ROOT / "course/simd"
BUILD = ROOT / "build-course-simd"
LIB = BUILD / "simd.dll"
BLOCK = np.dtype([("scale", "<f2"), ("q", "i1", 32)])
NAMES = ("scalar", "automatic", "avx2", "deferred", "broadcast", "four_rows")
FLAGS = ["-O3", "-std=c11", "-mavx2", "-mf16c", "-ffp-contract=off", "-Wall", "-Wextra", "-Werror"]
SEED = 20261230


def build():
    BUILD.mkdir(exist_ok=True)
    variants = {
        "scalar": ["loop.c", "-DKERNEL=scalar", "-fno-vectorize", "-fno-slp-vectorize"],
        "automatic": ["loop.c", "-DKERNEL=automatic"],
        "avx2": ["avx2.c"],
        "run": ["run.c"],
    }
    objects = []
    for name, (src, *extra) in variants.items():
        obj = BUILD / (name + ".obj")
        subprocess.run(["clang", *FLAGS, *extra, "-c", src, "-o", obj], cwd=SRC, check=True)
        objects.append(obj)
    subprocess.run(["clang", "-shared", "-fuse-ld=lld", *objects, "-o", LIB], cwd=BUILD, check=True)
    return variants


def assembly():
    code = {}
    for obj in ("scalar", "automatic", "avx2"):
        listing = subprocess.check_output(["llvm-objdump", "-d", "--no-show-raw-insn",
                                           "--x86-asm-syntax=intel", obj + ".obj"],
                                          cwd=BUILD, text=True)
        for symbol in re.split(r"(?m)^[0-9a-f]+ <", listing)[1:]:
            name, _, body = symbol.partition(">:")
            if name in NAMES:
                code[name] = body.strip()
    if set(code) != set(NAMES):
        raise RuntimeError("Missing function in disassembly")
    if re.search(r"\b(v?p(mul|madd)\w+|ymm\d+)\b", code["scalar"]):
        raise RuntimeError("Unexpected SIMD in the reference loop")
    for name in NAMES[2:]:
        if not all(op in code[name] for op in ("vpmovsxbw", "vpmaddwd", "ymm")):
            raise RuntimeError(f"Check SIMD instructions in {name}")
    return code


def library():
    run = ct.CDLL(str(LIB)).run_q8
    run.argtypes = [ct.c_int, ct.c_void_p, ct.c_void_p, ct.c_void_p, ct.c_int, ct.c_int, ct.c_int]
    run.restype = ct.c_int
    return run


def arguments(w, x, y):
    if (w.dtype != BLOCK or x.dtype != BLOCK or y.dtype != np.float32 or w.ndim != 2
            or x.shape != (w.shape[1],) or y.shape != (w.shape[0],)
            or not all(a.flags.c_contiguous and a.ctypes.data % 2 == 0 for a in (w, x, y))
            or not y.flags.writeable or not y.flags.aligned):
        raise ValueError("Invalid Q8 input or output layout")
    return w.ctypes.data, x.ctypes.data, y.ctypes.data, *w.shape


def test_integer(run):
    # With both scales equal to one, all possible 32-element sums are exact in FP32.
    rng = np.random.default_rng(SEED)
    w, x = np.zeros((4096, 1), BLOCK), np.zeros(1, BLOCK)
    w["scale"] = x["scale"] = 1
    y = np.empty(len(w), np.float32)
    args = arguments(w, x, y)
    for value in (-128, 127, 0, None):
        x["q"] = value if value is not None else rng.integers(-128, 128, size=32)
        w["q"] = rng.integers(-128, 128, size=w["q"].shape)
        w["q"][0] = -128
        w["q"][1] = 127
        w["q"][2] = 0
        w["q"][3] = [-128, 127] * 16
        expected = (w["q"].astype(np.int64) * x["q"]).sum(axis=(1, 2))
        for variant in range(len(NAMES)):
            if not run(variant, *args, 1):
                raise RuntimeError(NAMES[variant])
            np.testing.assert_array_equal(y, expected)
    print("16384 exact block checks per kernel passed")


@contextmanager
def performance_core():
    kernel = ct.WinDLL("kernel32", use_last_error=True)
    kernel.GetProcessAffinityMask.argtypes = [ct.c_void_p, ct.POINTER(ct.c_size_t), ct.POINTER(ct.c_size_t)]
    kernel.SetProcessAffinityMask.argtypes = [ct.c_void_p, ct.c_size_t]
    original, system = ct.c_size_t(), ct.c_size_t()
    if not kernel.GetProcessAffinityMask(-1, ct.byref(original), ct.byref(system)):
        raise ct.WinError(ct.get_last_error())
    cpus = [c for c in cpu_sets() if not c["group"] and original.value & (1 << c["logical"])]
    choices = [c for c in cpus if c["level"] == max(p["level"] for p in cpus)]
    cpu = choices[len(choices) // 2]
    if not kernel.SetProcessAffinityMask(-1, 1 << cpu["logical"]):
        raise ct.WinError(ct.get_last_error())
    try:
        yield cpu
    finally:
        if not kernel.SetProcessAffinityMask(-1, original):
            raise ct.WinError(ct.get_last_error())


def synthetic(shape, seed):
    rng = np.random.default_rng(seed)
    a = np.empty(shape, dtype=BLOCK)
    a["q"] = rng.integers(-127, 128, size=a["q"].shape, dtype=np.int8)
    a["scale"] = rng.uniform(.0005, .01, shape)
    return a


def real_weights():
    from a2_inspect import gguf, MATRIX, MODELS
    path = MODELS["Q8_0"]
    record = json.loads((BASE / "models.json").read_bytes())["Q8_0"]
    if digest(path) != record["sha256"]:
        raise ValueError("Wrong A2 model")
    reader = gguf.GGUFReader(path)
    tensor = next(t for t in reader.tensors if t.name == MATRIX)
    if tensor.tensor_type.name != "Q8_0" or tensor.n_elements != 2048 * 2048:
        raise ValueError("Expected the A2 Q8_0 query matrix")
    w = tensor.data.view(BLOCK).reshape(2048, 64).copy()
    return w, dict(tensor=MATRIX, model=path.name, sha256=record["sha256"])


def verify(run, w, x):
    # Float64 reference and per-row absolute error bound. Chunk to limit memory.
    ref, bound = [], []
    xd = x["q"] * x["scale"].astype(np.float64)[:, None]
    for start in range(0, len(w), 512):
        chunk = w[start:start + 512]
        products = chunk["q"] * chunk["scale"].astype(np.float64)[:, :, None] * xd
        ref.extend(products.sum(axis=(1, 2)))
        bound.extend(np.abs(products).sum(axis=(1, 2)))
    ref = np.array(ref)
    tolerance = 1e-5 * np.array(bound) + 1e-9
    checks = {}
    outputs = []
    for i, name in enumerate(NAMES):
        y = np.full(len(w), np.nan, np.float32)
        if not run(i, *arguments(w, x, y), 1):
            raise RuntimeError(name)
        error = np.abs(y - ref)
        if not np.all(error <= tolerance):
            raise ValueError(f"Failed numerical check: {name}")
        if i in (1, 2):
            np.testing.assert_array_equal(y, outputs[0])
        if i in (4, 5):
            np.testing.assert_array_equal(y, outputs[3])
        outputs.append(y)
        checks[name] = dict(max_abs_error=float(error.max()), rmse=float(np.sqrt(np.mean(error**2))),
                            max_delta_scalar=float(np.max(np.abs(y - outputs[0]))),
                            checksum=float(y.sum(dtype=np.float64)))
    return checks, outputs


def measure(run, case, w, x, outputs):
    y = np.empty(len(w), np.float32)
    args = arguments(w, x, y)

    def timed(i, count):
        start = perf_counter_ns()
        ok = run(i, *args, count)
        elapsed = perf_counter_ns() - start
        if not ok or elapsed <= 0 or not np.array_equal(y, outputs[i]):
            raise ValueError(f"Invalid timing for {NAMES[i]}")
        return elapsed

    counts = []
    for i in range(len(NAMES)):
        count = 1
        while (elapsed := timed(i, count)) < 8_000_000:
            count *= 2
        counts.append(max(1, round(count * 50_000_000 / elapsed)))
    # Counterbalanced order. Each kernel occupies every position twice.
    for trial in range(12):
        for position, offset in enumerate((0, 1, 5, 2, 4, 3)):
            i = (offset + trial) % len(NAMES)
            timed(i, 1)
            count = counts[i]
            elapsed = timed(i, count)
            yield dict(case=case, trial=trial + 1, position=position + 1, kernel=NAMES[i],
                       rows=len(w), blocks=len(x), weight_bytes=w.nbytes, repeats=count,
                       elapsed_ns=elapsed, ns_per_row=elapsed / (len(w) * count))


def summarize(rows):
    for case in dict.fromkeys(r["case"] for r in rows):
        group = [r for r in rows if r["case"] == case]
        medians = {}
        for name in NAMES:
            values = [float(r["ns_per_row"]) for r in group if r["kernel"] == name]
            if len(values) != 12:
                raise ValueError(f"Incomplete {case}/{name}")
            medians[name] = statistics.median(values)
        for name, ns in medians.items():
            values = [float(r["ns_per_row"]) for r in group if r["kernel"] == name]
            yield dict(case=case, kernel=name, median_ns=round(ns, 3),
                       mean_ns=round(statistics.mean(values), 3), sd_ns=round(statistics.stdev(values), 3),
                       vs_scalar=round(medians["scalar"] / ns, 4),
                       vs_auto=round(medians["automatic"] / ns, 4))


def write_table(path, rows):
    with path.open("w", encoding="utf8", newline="") as out:
        writer = csv.DictWriter(out, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=RUNS / "b-simd")
    parser.add_argument("--synthetic-only", action="store_true")
    args = parser.parse_args()
    out = args.out
    if (out / "raw.csv").exists():
        parser.error("Choose a fresh --out to retain existing measurements")
    out.mkdir(exist_ok=True, parents=True)
    variants = build()
    code = assembly()
    for name, body in code.items():
        (out / (name + ".asm")).write_text(body + "\n", encoding="ascii")
    run = library()
    test_integer(run)
    for n in (1, 2, 3, 5, 6, 7):
        verify(run, synthetic((n, 5), SEED + n), synthetic((5,), SEED))
    info = dict(compiler=subprocess.check_output(["clang", "--version"], text=True).splitlines()[0],
                cpu=platform.processor(), numpy=np.__version__, flags=FLAGS, objects=variants, seed=SEED,
                sources={p.name: digest(p) for p in [Path(__file__), *sorted(SRC.glob("*.[ch]"))]},
                checks={})
    real = None
    if not args.synthetic_only:
        real, info["weights"] = real_weights()
    x = synthetic((64,), SEED)
    samples = []
    with performance_core() as cpu:
        info["affinity"] = cpu
        for rows in [8, 128, 2048, 32768] + ([None] if real is not None else []):
            case = f"synthetic-{rows}" if rows else "qwen-2048"
            w = synthetic((rows, 64), SEED + rows) if rows else real
            info["checks"][case], outputs = verify(run, w, x)
            group = list(measure(run, case, w, x, outputs))
            samples.extend(group)
            print(case, [(r["kernel"], r["median_ns"], r["vs_auto"]) for r in summarize(group)], flush=True)
    save(out / "manifest.json", info)
    write_table(out / "raw.csv", samples)
    write_table(out / "summary.csv", list(summarize(samples)))


if __name__ == "__main__":
    main()
