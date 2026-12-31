"""Repeat the B4 tg32 sweep on the same logical performance CPU as B3."""
import argparse
import json
from pathlib import Path
from statistics import mean, stdev

from a2_fetch import BASE, digest
from a3_run import save
from b4_run import BIN, execute, validate


def pinned(folder, offline):
    plan = json.loads((folder / "plan.json").read_bytes())
    model, modes = plan["model"], plan["modes"]
    if not offline:
        from b_simd import performance_core
        if digest(BASE / model) != plan["sha256"] or any(
                digest(BIN / name) != sha for name, sha in plan["binaries"].items()):
            raise ValueError("Model or binary changed")
        with performance_core() as cpu:
            config = folder / "affinity.json"
            if config.exists() and json.loads(config.read_bytes()) != cpu:
                raise ValueError("CPU changed")
            save(config, cpu)
            return measure(folder, model, modes, cpu, False)
    return measure(folder, model, modes, json.loads((folder / "affinity.json").read_bytes()), True)


def measure(folder, model, modes, cpu, offline):
    rates = {k: [] for k in modes}
    mask = 1 << cpu["logical"]
    for i, mode in enumerate(modes + modes[::-1], 1):
        file = folder / f"pin-{i}-{mode}.json"
        if file.exists() or offline:
            raw = file.read_bytes()
        else:
            raw, _ = execute(mode, False, [BIN / "llama-bench.exe", "-m", model,
                "-ngl", "0", "-t", "1", "-C", hex(mask), "--cpu-strict", "1",
                "-p", "0", "-n", "32", "-r", "2", "-o", "json"])
        data = json.loads(raw)
        validate(data, model, 1, 0, 32, 2)
        r = data[0]
        if int(r["cpu_mask"], 16) != mask or not r["cpu_strict"]:
            raise ValueError("Missing strict affinity")
        if not offline and not file.exists():
            file.write_bytes(raw)
        rates[mode].extend(32e9/ns for ns in r["samples_ns"])
        print(file.name, r["samples_ts"], flush=True)
    for k, v in rates.items():
        print(k, "mean", mean(v), "sd", stdev(v), "gain %", (mean(v)/mean(rates["off"])-1)*100)
    return rates


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--report-only", action="store_true")
    args = parser.parse_args()
    pinned(args.folder, args.report_only)
