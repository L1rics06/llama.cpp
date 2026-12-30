"""Memory and Q4_K_M controls for A3. Run only after the serial model sweep."""

import argparse
import csv
import json
from pathlib import Path
import statistics
import subprocess

from a2_fetch import BASE, digest
from a3_run import REPEATS, check, save
from a3_report import load_sweep, read_json, validate_samples
from bench import BENCH, ROOT, RUNS, command


def read_test(out):
    exe = BENCH.with_name("read-bandwidth.exe")
    subprocess.run(["cmake", "-S", ROOT / "course", "-B", ROOT / "build-course-cpu/course"], check=True)
    subprocess.run(["cmake", "--build", ROOT / "build-course-cpu/course",
                    "--config", "Release", "--target", "read-bandwidth"], check=True)
    target = out / "bandwidth.csv"
    if not target.exists():
        data = subprocess.check_output([exe])
        target.write_bytes(data)
    with target.open(encoding="ascii") as stream:
        rows = list(csv.DictReader(stream))
    for n in (1, 2, 4, 6, 8, 14, 20):
        samples = [float(r["GB_per_s"]) for r in rows if int(r["threads"]) == n]
        if len(samples) != 5 or min(samples) <= 0:
            raise ValueError("Incomplete bandwidth sweep")
        print(f"{n:2} threads: {statistics.mean(samples):.2f} GB/s", flush=True)


def repack_test(folder, out):
    plan = read_json(folder / "plan.json")
    threads = plan["default"]
    info = plan["models"]["Q4_K_M"]
    model = BASE / info["name"]
    if digest(model) != info["sha256"] or digest(BENCH) != plan["bench_sha256"]:
        raise ValueError("This test needs the model and executable from the main sweep")
    # Repeat the two thread settings and the repack comparison in reverse order.
    for label, n, enabled in [("0", None, 0), ("1", None, 1), ("wide", 20, 1),
                              ("default", None, 1), ("off", None, 0)]:
        cmd = command(model, n, REPEATS) + ["--repack", str(enabled)]
        raw = out / f"repack-{label}.json"
        if not raw.exists():
            print(f"Q4_K_M threads={n or threads}, repack={enabled}", flush=True)
            result = subprocess.run(cmd, cwd=BASE, capture_output=True)
            (out / f"repack-{label}.log").write_bytes(result.stderr)
            result.check_returncode()
            rows = json.loads(result.stdout)
        else:
            rows = read_json(raw)
        check(rows, model, n or threads)
        for r in rows:
            validate_samples(r)
            if r["repack"] != bool(enabled):
                raise ValueError("Repack flag mismatch")
            print(r["n_prompt"], r["n_gen"], r["avg_ts"], flush=True)
        if not raw.exists():
            raw.write_bytes(result.stdout)
            save(out / f"command-{label}.json", ["llama-bench", *cmd[1:]])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", nargs="?", type=Path, default=RUNS / "a3")
    folder = parser.parse_args().folder
    load_sweep(folder)
    out = folder / "controls"
    out.mkdir(exist_ok=True)
    read_test(out)
    repack_test(folder, out)
