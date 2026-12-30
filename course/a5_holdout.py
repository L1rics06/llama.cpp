"""Validate A3's CPU choices on unseen generation length and context depths."""

import argparse
import json
from pathlib import Path
import subprocess

from a2_fetch import BASE, digest
from a3_report import read_json, validate_samples
from a3_run import REPEATS, save
from bench import BENCH, RUNS


def check(data, name, threads):
    if len(data) != 2 or {r["n_depth"] for r in data} != {0, 512}:
        raise ValueError("Expected the two held-out settings")
    for row in data:
        if (row["model_filename"] != name or row["n_threads"] != threads
                or row["backends"] != "CPU" or row["n_gpu_layers"] or row["n_prompt"]
                or row["n_gen"] != 256):
            raise ValueError("Wrong model, backend or held-out workload")
        validate_samples(row)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--selection", type=Path, default=RUNS / "a3/selection.json")
    parser.add_argument("--out", type=Path, default=RUNS / "a5/holdout")
    args = parser.parse_args()
    choice = read_json(args.selection)
    default = choice["default_threads"]
    if digest(BENCH) != choice["bench_sha256"]:
        raise ValueError("Use the A3 CPU build")
    args.out.mkdir(parents=True, exist_ok=True)
    save(args.out / "selection.json", choice)
    for kind, depths in [("Q8_0", "0,512"), ("Q4_K_M", "512,0")]:
        info = choice["models"][kind]
        name = f"Qwen3-1.7B-{kind}.gguf"
        if digest(BASE / name) != info["sha256"]:
            raise ValueError("Weights differ from A3")
        # When tuning kept the default, there is only one configuration to test.
        for threads in dict.fromkeys([default, info["threads"]]):
            cmd = [BENCH.name, "-m", name, "-ngl", "0", "-p", "0", "-n", "256",
                   "-d", depths, "-r", str(REPEATS), "-o", "json"]
            if threads != default:
                cmd.extend(["-t", str(threads)])
            print(cmd, flush=True)
            result = subprocess.run([BENCH, *cmd[1:]], cwd=BASE, capture_output=True, check=True)
            data = json.loads(result.stdout)
            check(data, name, threads)
            for row in data:
                print(row["n_depth"], row["avg_ts"], row["stddev_ts"], flush=True)
            path = args.out / f"{kind}-{threads}"
            save(path.with_suffix(".command.json"), cmd)
            path.with_suffix(".json").write_bytes(result.stdout)


if __name__ == "__main__":
    main()
