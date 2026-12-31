"""Recheck the standalone B5 patch against an identically configured upstream CPU DLL."""
import argparse
import json
import math
from pathlib import Path
import re
from statistics import mean, stdev
import subprocess

from a2_fetch import BASE, digest
from a3_run import save
from b_simd import performance_core
from bench import ROOT, RUNS

LOCAL = ROOT.parent / "local"
DIRS = {"base": LOCAL / "b5-base", "patch": LOCAL / "b5-build/bin/Release"}
REV = "4a1463166047b40dcb533ef91d66d15a485e9f75"
ORDER = ("base", "patch", "patch", "base")
REVERSED = ("patch", "base", "base", "patch")


def bench(out, model, threads, reverse, mask=None, control=False):
    length, count = (64, 3) if mask or reverse else (32, 2)
    sequence = REVERSED if reverse or control else ORDER
    for i, variant in enumerate(sequence, 1):
        file = out / f"t{threads}-{i}-{variant}.json"
        flags = ["-m", model, "-ngl", "0", "-t", str(threads), "-p", "0",
                 "-n", str(length), "-r", str(count), "-o", "json"]
        if mask:
            flags += ["-C", hex(mask), "--cpu-strict", "1"]
        if not file.exists():
            raw = subprocess.check_output([DIRS[variant] / "llama-bench.exe", *flags], cwd=BASE)
            row, = json.loads(raw)
            if (row["model_filename"] != model or row["backends"] != "CPU" or
                    row["n_gpu_layers"] or row["n_threads"] != threads or row["n_prompt"] or
                    row["n_gen"] != length or len(row["samples_ns"]) != count or
                    (mask and (int(row["cpu_mask"], 16) != mask or not row["cpu_strict"]))):
                raise ValueError("unexpected configuration")
            file.write_bytes(raw)
        print(file.name, json.loads(file.read_bytes())[0]["samples_ts"], flush=True)


def ppl(out, model):
    text = subprocess.check_output(["git", "show", f"{REV}:README.md"], cwd=ROOT)
    source = LOCAL / "b5-readme.txt"
    source.write_bytes(text)
    for name, folder in DIRS.items():
        args = ["-m", model, "-ngl", "0", "-t", "1", "-tb", "1", "-c", "64",
                "-b", "64", "-ub", "1", "--chunks", "2", "-f", str(source)]
        p = subprocess.run([folder / "llama-perplexity.exe", *args], cwd=BASE,
                           stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        log = p.stdout.decode("utf8", "replace").replace(str(source), "b5-readme.txt")
        (out / f"ppl-{name}.txt").write_text(log, encoding="utf8", newline="")
        if p.returncode or "Final estimate" not in log:
            raise RuntimeError(log[-900:])


def report(out):
    plan = json.loads((out / "plan.json").read_bytes())
    reverse, control = plan.get("reverse", False), plan.get("control", False)
    sequence = REVERSED if reverse or control else ORDER
    for t in ((14,) if control else (1, 14)):
        rates = {"base": [], "patch": []}
        for i, name in enumerate(sequence, 1):
            row, = json.loads((out / f"t{t}-{i}-{name}.json").read_bytes())
            samples = [row["n_gen"]*1e9/ns for ns in row["samples_ns"]]
            if len(samples) != (3 if t == 1 or reverse else 2) or len(row["samples_ts"]) != len(samples) or any(
                    not math.isclose(a, b, rel_tol=1e-5) for a, b in zip(samples, row["samples_ts"])):
                raise ValueError("bad samples")
            rates[name].extend(samples)
        for name, values in rates.items():
            print(t, name, mean(values), stdev(values))
        print("change %", (mean(rates["patch"])/mean(rates["base"])-1)*100)
    if reverse or control:
        return
    results = []
    for mode in DIRS:
        text = (out / f"ppl-{mode}.txt").read_text(encoding="utf8")
        results.append(re.search(r"Final estimate:.*", text)[0])
    print(results)
    if results[0] != results[1]:
        raise ValueError("Review perplexity difference")


def main(out, reverse, control):
    out.mkdir(parents=True, exist_ok=True)
    info = json.loads((BASE / "models.json").read_bytes())["Q8_0"]
    model = info["name"]
    if digest(BASE / model) != info["sha256"]:
        raise ValueError("expected the A2 model")
    hashes = {key: {f.name: digest(f) for f in sorted(folder.iterdir()) if f.suffix in (".exe", ".dll")}
              for key, folder in DIRS.items()}
    different = {k for k in hashes["base"] if hashes["base"][k] != hashes["patch"][k]}
    if different != {"ggml-cpu.dll"}:
        raise ValueError(different)
    with performance_core() as cpu:
        plan = dict(base=REV, model=model, sha256=info["sha256"], binaries=hashes, processor=cpu)
        if reverse:
            plan["reverse"] = True
        if control:
            plan["control"] = True
        path = out / "plan.json"
        if path.exists() and json.loads(path.read_bytes()) != plan:
            raise ValueError("Choose a fresh output folder")
        save(path, plan)
        if not control:
            bench(out, model, 1, reverse, 1 << cpu["logical"])
    bench(out, model, 14, reverse, control=control)
    if not reverse and not control:
        with performance_core():
            ppl(out, model)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=RUNS / "b5")
    parser.add_argument("--report-only", action="store_true")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--reverse", action="store_true", help="Reverse order and use tg64 for both thread counts")
    group.add_argument("--control", action="store_true", help="Reverse order, 14 threads, tg32 only")
    options = parser.parse_args()
    if not options.report_only:
        main(options.out, options.reverse, options.control)
    report(options.out)
