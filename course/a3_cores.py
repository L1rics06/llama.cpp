"""Short Windows control: compare one logical CPU per efficiency class."""

import argparse
import ctypes as ct
import json
from pathlib import Path
import struct
import subprocess

from a2_fetch import BASE, digest
from a3_run import REPEATS, save
from a3_report import read_json, validate_samples
from bench import BENCH, RUNS


def cpu_sets():
    get_sets = ct.WinDLL("kernel32", use_last_error=True).GetSystemCpuSetInformation
    size = ct.c_ulong()
    get_sets(None, 0, ct.byref(size), None, 0)
    data = ct.create_string_buffer(size.value)
    if not get_sets(data, len(data), ct.byref(size), None, 0):
        raise ct.WinError(ct.get_last_error())
    offset = 0
    cpus = []
    while offset < size.value:
        length, kind = struct.unpack_from("<II", data, offset)
        if length < 8 or length + offset > size.value:
            raise ValueError("Invalid CPU set record")
        if kind == 0:
            group, logical, core, cache, numa, level = struct.unpack_from("<HBBBBB", data, offset + 12)
            cpus.append(dict(group=group, logical=logical, core=core, cache=cache, numa=numa, level=level))
        offset += length
    return cpus


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", nargs="?", type=Path, default=RUNS / "a3")
    folder = parser.parse_args().folder
    out = folder / "controls"
    out.mkdir(exist_ok=True)
    plan = read_json(folder / "plan.json")
    info = plan["models"]["Q8_0"]
    model = BASE / info["name"]
    if digest(model) != info["sha256"] or digest(BENCH) != plan["bench_sha256"]:
        raise ValueError("Use the model and executable from the main sweep")
    cpus = cpu_sets()
    levels = sorted({c["level"] for c in cpus})
    if len(levels) != 2 or any(c["group"] for c in cpus):
        raise ValueError("Requires two CPU efficiency classes in a single Windows processor group")
    save(out / "cpu-sets.json", cpus)
    kernel = ct.WinDLL("kernel32", use_last_error=True)
    kernel.GetProcessAffinityMask.argtypes = [ct.c_void_p, ct.POINTER(ct.c_size_t), ct.POINTER(ct.c_size_t)]
    kernel.SetProcessAffinityMask.argtypes = [ct.c_void_p, ct.c_size_t]
    original, system = ct.c_size_t(), ct.c_size_t()
    if not kernel.GetProcessAffinityMask(-1, ct.byref(original), ct.byref(system)):
        raise ct.WinError(ct.get_last_error())
    for level in reversed(levels):
        choices = [c["logical"] for c in cpus if c["level"] == level and original.value & (1 << c["logical"])]
        if not choices:
            raise ValueError(f"No accessible logical processor in efficiency class {level}")
        cpu = choices[len(choices) // 2]
        mask = 1 << cpu
        cmd = [BENCH, "-m", model.name, "-ngl", "0", "-t", "1", "-C", hex(mask),
               "--cpu-strict", "1", "-p", "64", "-n", "16", "-r", str(REPEATS), "-o", "json"]
        # Limit only this driver and its child, never the system or another process.
        if not kernel.SetProcessAffinityMask(-1, mask):
            raise ct.WinError(ct.get_last_error())
        try:
            result = subprocess.run(cmd, cwd=BASE, capture_output=True, check=True)
        finally:
            if not kernel.SetProcessAffinityMask(-1, original):
                raise ct.WinError(ct.get_last_error())
        rows = json.loads(result.stdout)
        if len(rows) != 2 or {(r["n_prompt"], r["n_gen"]) for r in rows} != {(64, 0), (0, 16)}:
            raise ValueError("Expected pp64 and tg16")
        for row in rows:
            validate_samples(row)
            if (row["n_threads"] != 1 or int(row["cpu_mask"], 16) != mask or not row["cpu_strict"]
                    or row["model_filename"] != model.name or row["backends"] != "CPU"):
                raise ValueError("Unexpected affinity settings")
        save(out / f"class-{level}-command.json", ["llama-bench", *cmd[1:]])
        (out / f"class-{level}.json").write_bytes(result.stdout)
        print(level, cpu, [r["avg_ts"] for r in rows], flush=True)


if __name__ == "__main__":
    main()
