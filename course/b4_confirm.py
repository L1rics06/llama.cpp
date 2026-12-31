"""Compare uninstrumented greedy output against A3, then repeat 14-thread generation alone."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import statistics
import subprocess

from a1 import format_prompt
from a2_fetch import BASE, digest
from a3_run import save
from b4_run import BIN, MODES, QUESTION, execute, validate
from bench import ROOT

ORDER = ("vnni", "off", "off", "vnni")
ORIGINAL = ROOT / "build-course-cpu/bin/Release"


def compare(model):
    tests = [QUESTION, "计算 17 × 23。只回答结果。", "请列出三个常见的 CPU 寄存器。"]
    results = []
    for question in tests:
        prompt = format_prompt(question)
        outputs = []
        for mode in ("a3", *MODES):
            folder = ORIGINAL if mode == "a3" else BIN
            args = [folder / "qwen-step.exe", model, "24"]
            if mode == "a3":
                env = {k:v for k,v in os.environ.items() if not k.startswith("QWEN_B4")}
                p = subprocess.run(args, input=prompt, cwd=BASE, env=env, capture_output=True, check=True)
                data, log = p.stdout, p.stderr.decode("utf8", errors="replace")
            else:
                data, log = execute(mode, False, args, prompt)
            ids = [int(v) for v in re.findall(r"STEP [0-9]+ ([0-9]+) ", log)]
            if not ids or not data:
                raise ValueError("Missing tokens")
            outputs.append(dict(ids=ids, sha256=hashlib.sha256(data).hexdigest()))
        if any(out != outputs[0] for out in outputs):
            raise ValueError(f"Output mismatch: {question}")
        results.append(dict(question=question, **outputs[0]))
    return dict(a3_cpu_sha256=digest(ORIGINAL / "ggml-cpu.dll"),
                compared=["a3", *MODES], results=results)


def report(folder, model):
    rates = {"off": [], "vnni": []}
    for i, mode in enumerate(ORDER, 1):
        data = json.loads((folder / f"confirm-{i}-{mode}.json").read_bytes())
        validate(data, model, 14, 0, 128, 2)
        rates[mode].extend(128e9/ns for ns in data[0]["samples_ns"])
    for name, vals in rates.items():
        print(name, "mean", statistics.mean(vals), "sd", statistics.stdev(vals))
    for part in (slice(0,2), slice(2,4), slice(None)):
        print("gain %", (statistics.mean(rates["vnni"][part])/statistics.mean(rates["off"][part])-1)*100)
    return rates


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("folder", type=Path)
    p.add_argument("--report-only", action="store_true")
    args = p.parse_args()
    folder = args.folder
    plan = json.loads((folder / "plan.json").read_bytes())
    model = plan["model"]
    if not args.report_only:
        if digest(BASE / model) != plan["sha256"]:
            raise ValueError("Wrong model")
        for name, expected in plan["binaries"].items():
            if digest(BIN / name) != expected or (name != "ggml-cpu.dll" and digest(ORIGINAL / name) != expected):
                raise ValueError(f"Binary mismatch: {name}")
        save(folder / "greedy.json", compare(model))
        print("A3 and B4 greedy checks passed", flush=True)
        for i, mode in enumerate(ORDER, 1):
            target = folder / f"confirm-{i}-{mode}.json"
            if target.exists():
                continue
            data, _ = execute(mode, False, [BIN / "llama-bench.exe", "-m", model, "-ngl", "0",
                "-t", "14", "-p", "0", "-n", "128", "-r", "2", "-o", "json"])
            validate(json.loads(data), model, 14, 0, 128, 2)
            target.write_bytes(data)
            print(target.name, flush=True)
    report(folder, model)


if __name__ == "__main__":
    main()
