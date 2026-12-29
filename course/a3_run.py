"""Run one serial, resumable CPU sweep using the three verified A2 models."""

import argparse
import json
import re
from datetime import datetime, timezone
from pathlib import Path
import subprocess
import time

from a2_fetch import BASE, digest
from bench import BENCH, ROOT, RUNS, check_rows, command

KINDS = ("Q4_K_M", "Q8_0", "F16")
THREADS = (1, 2, 4, 6, 8, 14, 20)
REPEATS = 5


def order(default):
    # Run the native default first, alternate low/high counts and rotate models.
    for i, n in enumerate(dict.fromkeys([default, 6, 20, 4, 8, 2, 1, 14])):
        for k in range(len(KINDS)):
            yield KINDS[(i + k) % len(KINDS)], n


def check(data, model, threads):
    check_rows(data, REPEATS)
    for r in data:
        if (r["model_filename"] != model.name or r["n_threads"] != threads
                or r["n_gpu_layers"] != 0 or r["n_depth"] != 0 or r["backends"] != "CPU"
                or r["model_n_params"] != 1720574976):
            raise ValueError(f"Unexpected CPU configuration for {model.name}/{threads}")


def save(path, data):
    path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=RUNS / "a3")
    args = parser.parse_args()
    out = args.out.resolve()
    out.mkdir(exist_ok=True, parents=True)
    help_text = subprocess.check_output([BENCH, "--help"], stderr=subprocess.STDOUT)
    default = int(re.search(rb"--threads .*?default: (\d+)", help_text)[1])
    manifest = json.loads((BASE / "models.json").read_bytes())
    plan = list(order(default))
    settings = {"default": default, "repeats": REPEATS, "models": manifest,
                "bench_sha256": digest(BENCH), "order": [list(x) for x in plan]}
    config = out / "plan.json"
    if config.exists() and json.loads(config.read_bytes()) != settings:
        raise ValueError("Different plan or binaries. Choose a fresh --out directory.")
    save(config, settings)
    for kind in KINDS:
        info = manifest[kind]
        if digest(BASE / info["name"]) != info["sha256"]:
            raise ValueError(f"Model mismatch: {kind}")
        if kind != "F16" and info["parent_sha256"] != manifest["F16"]["sha256"]:
            raise ValueError("Mismatched FP16 source")
    for i, (kind, n) in enumerate(plan, 1):
        model = BASE / manifest[kind]["name"]
        folder = out / f"{kind}-{n:02}"
        folder.mkdir(exist_ok=True)
        raw = folder / "bench.json"
        if raw.exists():
            check(json.loads(raw.read_bytes()), model, n)
            continue
        cmd = command(model, None if n == default else n, REPEATS)
        print(f"{i}/{len(plan)} {kind} t={n}", flush=True)
        meta = {"command": ["llama-bench", *cmd[1:]], "start": datetime.now(timezone.utc).isoformat(),
                "runner_sha256": digest(Path(__file__)), "model_sha256": manifest[kind]["sha256"],
                "git_head": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip(),
                "git_dirty": bool(subprocess.check_output(["git", "status", "--porcelain"], cwd=ROOT))}
        save(folder / "run.json", meta)
        start = time.perf_counter()
        part = folder / "bench.partial"
        with part.open("wb") as output, (folder / "stderr.log").open("wb") as error:
            subprocess.run(cmd, cwd=BASE, stdout=output, stderr=error, check=True)
        meta["elapsed_seconds"] = round(time.perf_counter() - start, 3)
        data = json.loads(part.read_bytes())
        check(data, model, n)
        save(folder / "run.json", meta)
        part.rename(raw)
        print(" ".join(f"{r['avg_ts']:.2f}" for r in data), flush=True)


if __name__ == "__main__":
    main()
