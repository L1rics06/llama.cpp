"""B4: check dispatch on real greedy decoding, then time the same CPU runtime."""
import argparse
import hashlib
import json
import math
import os
from pathlib import Path
import re
import statistics
import subprocess

from a1 import format_prompt
from a2_fetch import BASE, digest
from a3_run import save
from bench import ROOT, RUNS

BIN = ROOT / "build-course-b4-cpu/bin/Release"
MODES = ("off", "avx2", "vnni")
QUESTION = "请用两句话说明，CPU 缓存为什么能加快程序运行？"


def execute(mode, check, args, prompt=None):
    env = dict(os.environ, QWEN_B4=mode, QWEN_B4_CHECK=str(int(check)))
    p = subprocess.run(args, cwd=BASE, input=prompt, capture_output=True, env=env)
    log = p.stderr.decode("utf8", errors="replace")
    if p.returncode or f"B4 mode={mode} check={int(check)}" not in log:
        raise RuntimeError(f"Backend failed or wrong mode {mode}: {log[-1800:]}")
    return p.stdout, log


def verify(model, mode, limit=24, question=QUESTION):
    data, log = execute(mode, True, [BIN / "qwen-step.exe", model, str(limit)], format_prompt(question))
    steps = [(int(i), int(t), p) for i, t, p in re.findall(r"STEP (\d+) (\d+) ([.0-9]+)", log)]
    stats = re.findall(r"B4 rows=(\d+) checked=(\d+) fallback=(\d+)", log)
    if len(steps) < 2 or len(stats) != 1:
        raise ValueError(log[-1200:])
    rows, checked, fallback = map(int, stats[0])
    if not rows or checked + fallback != rows or (checked > 0) != (mode != "off"):
        raise ValueError(stats)
    return dict(mode=mode, steps=steps, output_sha256=hashlib.sha256(data).hexdigest(),
                eligible=rows, checked=checked, fallback=fallback)


def validate(data, model, threads, pp, tg, repeats):
    expected = [(pp, 0), (0, tg)] if pp else [(0, tg)]
    if [(r["n_prompt"], r["n_gen"]) for r in data] != expected:
        raise ValueError("Unexpected workloads")
    for r in data:
        if (r["n_threads"] != threads or r["model_filename"] != model or r["n_gpu_layers"] != 0
                or r["backends"] != "CPU" or r["n_depth"] != 0 or len(r["samples_ns"]) != repeats
                or len(r["samples_ts"]) != repeats):
            raise ValueError("Unexpected benchmark setup")
        for ns, rate in zip(r["samples_ns"], r["samples_ts"]):
            if ns <= 0 or not math.isclose((r["n_prompt"]+r["n_gen"])*1e9/ns, rate, rel_tol=1e-5):
                raise ValueError("Invalid timing sample")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=RUNS / "b4")
    parser.add_argument("--avx2-only", action="store_true")
    parser.add_argument("--check-only", action="store_true")
    args = parser.parse_args()
    modes = MODES[:2] if args.avx2_only else MODES
    out = args.out
    out.mkdir(parents=True, exist_ok=True)
    info = json.loads((BASE / "models.json").read_bytes())["Q8_0"]
    model = info["name"]
    if digest(BASE / model) != info["sha256"]:
        raise ValueError("Wrong A2 model")
    plan = dict(model=model, sha256=info["sha256"], modes=list(modes), question=QUESTION,
                binaries={f.name: digest(f) for f in sorted(BIN.iterdir()) if f.suffix in (".dll", ".exe")},
                sources={f: digest(ROOT / f) for f in ("course/b4.h", "course/b4_run.py",
                    "course/build-b4.ps1", "ggml/src/ggml-cpu/ggml-cpu.c", "ggml/src/ggml-cpu/CMakeLists.txt")})
    manifest = out / "plan.json"
    if manifest.exists() and json.loads(manifest.read_bytes()) != plan:
        raise ValueError("Different plan or binaries, choose a fresh --out")
    save(manifest, plan)
    checks = [verify(model, mode) for mode in modes]
    for key in ("steps", "output_sha256", "eligible"):
        if any(c[key] != checks[0][key] for c in checks):
            raise ValueError(f"Greedy mismatch: {key}")
    save(out / "checks.json", checks)
    print([(c["mode"], c["eligible"], c["checked"]) for c in checks], flush=True)
    if args.check_only:
        return
    for threads, pp, tg, repeats in [(14, 512, 128, 2), (1, 0, 32, 2)]:
        for i, mode in enumerate((*modes, *reversed(modes)), 1):
            target = out / f"t{threads}-{i}-{mode}.json"
            cmd = ["-m", model, "-ngl", "0", "-t", str(threads), "-p", str(pp),
                   "-n", str(tg), "-r", str(repeats), "-o", "json"]
            if target.exists():
                data = json.loads(target.read_bytes())
            else:
                raw, _ = execute(mode, False, [BIN / "llama-bench.exe", *cmd])
                data = json.loads(raw)
            validate(data, model, threads, pp, tg, repeats)
            if not target.exists():
                target.write_bytes(raw)
            print(target.name, [round(statistics.mean(r["samples_ts"]), 3) for r in data], flush=True)


if __name__ == "__main__":
    main()
