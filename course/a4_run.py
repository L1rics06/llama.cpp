"""Matched CPU/CUDA measurements, using a single Windows x64 release."""

import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import re
import subprocess
import time

from a2_fetch import BASE, digest
from a3_run import KINDS, REPEATS, save
from a3_report import read_json, validate_samples
from a4_setup import BENCH, BIN, PACKAGES, RELEASE, UPSTREAM
from bench import RUNS, check_rows


THREADS = 14
ORDER = [("Q4_K_M", "CUDA0"), ("Q4_K_M", "CPU"), ("Q8_0", "CPU"),
         ("Q8_0", "CUDA0"), ("F16", "CUDA0"), ("F16", "CPU")]
QUERY = "timestamp,driver_version,memory.used,utilization.gpu,temperature.gpu,power.draw,clocks.sm,clocks.mem"


def command(model, device):
    return [BENCH.name, "-m", model, "-dev", "none" if device == "CPU" else "CUDA0",
            "-ngl", "0" if device == "CPU" else "99", "-t", str(THREADS),
            "-p", "512", "-n", "128", "-r", str(REPEATS), "-o", "json", "-v"]


def placement(log, device):
    assigned = re.findall(r"layer +([0-9]+) assigned to device (\w+)", log)
    if sorted((int(i), d) for i, d in assigned) != [(i, device) for i in range(29)]:
        raise ValueError("Incomplete or unexpected layer placement")
    count = 0 if device == "CPU" else 29
    if re.findall(r"offloaded (\d+)/29 layers to GPU", log) != [str(count)]:
        raise ValueError("Offload count mismatch")
    for field in ("KV", "compute"):
        found = re.findall(rf"(CPU|CUDA\d+) +{field} buffer size = +([0-9.]+) MiB", log)
        if len(found) != 2 or any(d != device or float(size) <= 0 for d, size in found):
            raise ValueError(f"Unexpected {field} buffers")
    if count and not re.search(r"CUDA0 model buffer size = +[1-9][0-9.]* MiB", log):
        raise ValueError("Missing GPU model allocation")


def validate(rows, log, name, device):
    check_rows(rows, REPEATS)
    placement(log, device)
    for row in rows:
        validate_samples(row)
        if (row["model_filename"] != name or row["model_n_params"] != 1720574976
                or row["build_commit"] != UPSTREAM[:9] or row["n_threads"] != THREADS
                or row["n_gpu_layers"] != (0 if device == "CPU" else 99)
                or row["devices"] != ("none" if device == "CPU" else "CUDA0")
                or row["n_depth"] or row["n_batch"] != 2048 or row["n_ubatch"] != 512
                or row["type_k"] != "f16" or row["type_v"] != "f16"):
            raise ValueError("Unexpected benchmark settings")


def run(folder, kind, device, info):
    folder.mkdir(parents=True, exist_ok=True)
    args = command(info["name"], device)
    raw = folder / "bench.json"
    if raw.exists():
        validate(read_json(raw), (folder / "placement.txt").read_text(), info["name"], device)
        return
    print(folder.name, flush=True)
    meta = dict(command=args, start=datetime.now(timezone.utc).isoformat(),
                model_sha256=info["sha256"], runner_sha256=digest(Path(__file__)))
    with (folder / "gpu.csv").open("wb") as samples:
        monitor = subprocess.Popen(["nvidia-smi", "-i", "0", "--query-gpu=" + QUERY,
                                    "--format=csv,nounits", "-lms", "250"], stdout=samples)
        try:
            time.sleep(.6)
            start = time.perf_counter()
            result = subprocess.run([BENCH, *args[1:]], cwd=BASE, capture_output=True)
            meta["wall_seconds"] = round(time.perf_counter() - start, 3)
        finally:
            monitor.terminate()
            monitor.wait()
    (folder / "stderr.log").write_bytes(result.stderr)
    result.check_returncode()
    log = result.stderr.decode(errors="replace")
    rows = json.loads(result.stdout)
    validate(rows, log, info["name"], device)
    lines = [line for line in log.splitlines() if re.search(
        r"driver [0-9.]+, runtime|using device |assigned to device |offload(ed|ing) |"
        r"CUDA0 model buffer size =|KV buffer size =|compute buffer size =|Flash Attention", line)]
    evidence = "\n".join(lines) + "\n"
    placement(evidence, device)
    (folder / "placement.txt").write_text(evidence, encoding="utf8")
    save(folder / "run.json", meta)
    raw.write_bytes(result.stdout)
    print([round(r["avg_ts"], 2) for r in rows], flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, nargs="?", default=RUNS / "a4")
    out = parser.parse_args().folder
    out.mkdir(parents=True, exist_ok=True)
    models = read_json(BASE / "models.json")
    for kind in KINDS:
        info = models[kind]
        if digest(BASE / info["name"]) != info["sha256"]:
            raise ValueError(f"Incorrect {kind} file")
        if kind != "F16" and info["parent_sha256"] != models["F16"]["sha256"]:
            raise ValueError("Different source weights")
    files = [BENCH, *sorted(BIN.glob("*.dll"))]
    plan = dict(release=RELEASE, commit=UPSTREAM, packages=PACKAGES, models=models,
                files={f.name: digest(f) for f in files}, order=[list(x) for x in ORDER + ORDER[::-1]])
    config = out / "plan.json"
    if config.exists() and read_json(config) != plan:
        raise ValueError("Changed model, binary or order. Use a new output folder.")
    save(config, plan)
    for i, (kind, device) in enumerate(plan["order"], 1):
        run(out / f"{i:02}-{kind}-{device}", kind, device, models[kind])


if __name__ == "__main__":
    main()
