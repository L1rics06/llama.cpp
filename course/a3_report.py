"""Check an A3 sweep and export a table and two speed curves. No model files required."""

import argparse
import csv
import json
import math
from pathlib import Path
import statistics
import subprocess
import sys

from a3_run import KINDS, REPEATS, THREADS, check, save
from bench import RUNS, command


def read_json(path):
    return json.loads(path.read_bytes())


def validate_samples(row):
    times = row["samples_ns"]
    if (len(times) != REPEATS or len(row["samples_ts"]) != REPEATS
            or any(not math.isfinite(ns) or ns <= 0 for ns in times)):
        raise ValueError("Missing or invalid time measurements")
    rates = [(row["n_prompt"] + row["n_gen"]) * 1e9 / ns for ns in times]
    if not all(math.isclose(a, b, rel_tol=1e-5) for a, b in zip(rates, row["samples_ts"])):
        raise ValueError("Reported samples do not match durations")
    for value, key in [(statistics.mean(rates), "avg_ts"), (statistics.stdev(rates), "stddev_ts")]:
        if not math.isclose(value, row[key], abs_tol=1e-5, rel_tol=1e-5):
            raise ValueError(f"{key} does not match individual samples")


def load_sweep(folder):
    plan = read_json(folder / "plan.json")
    default = plan["default"]
    settings = {}
    rows = {}
    expected = {(k, t) for k in KINDS for t in set(THREADS) | {default}}
    if set(map(tuple, plan["order"])) != expected or len(plan["order"]) != len(expected):
        raise ValueError("Incomplete or duplicate configuration list")
    for kind, n in plan["order"]:
        run = folder / f"{kind}-{n:02}"
        raw = read_json(run / "bench.json")
        meta = read_json(run / "run.json")
        model = plan["models"][kind]
        name = Path(model["name"])
        check(raw, name, n)
        if meta["model_sha256"] != model["sha256"]:
            raise ValueError(f"Wrong model hash in {run}")
        cmd = command(name, None if n == default else n, REPEATS)
        if meta["command"] != ["llama-bench", *cmd[1:]]:
            raise ValueError(f"Unexpected command in {run}")
        for r in raw:
            validate_samples(r)
            for key in ("cpu_info", "build_commit", "n_batch", "n_ubatch", "type_k", "type_v",
                        "flash_attn", "cpu_mask", "cpu_strict", "repack", "poll"):
                if settings.setdefault(key, r[key]) != r[key]:
                    raise ValueError(f"Inconsistent {key} in {run}")
            rows[kind, n, "pp512" if r["n_prompt"] else "tg128"] = r
    return default, rows


def summarize(default, rows):
    for phase in ("pp512", "tg128"):
        for kind in reversed(KINDS):
            for n in sorted(set(THREADS) | {default}):
                r = rows[kind, n, phase]
                speed = r["avg_ts"]
                yield {
                    "phase": phase, "model": kind, "threads": n,
                    "mean_tps": speed, "sd_tps": r["stddev_ts"],
                    "speedup_vs_default": round(speed / rows[kind, default, phase]["avg_ts"], 4),
                    "speedup_vs_1t": round(speed / rows[kind, 1, phase]["avg_ts"], 4),
                    "speedup_vs_f16": round(speed / rows["F16", n, phase]["avg_ts"], 4),
                    "weight_GB_per_s_est": round(r["model_size"] * speed / 1e9, 3) if phase == "tg128" else "",
                }


def select_threads(table, kind, default):
    points = [p for p in table if p["model"] == kind and p["phase"] == "tg128"]
    return max(points, key=lambda p: (p["mean_tps"], p["threads"] == default))


def plot(default, rows, path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib import font_manager

    for font in ("Microsoft YaHei", "Noto Sans CJK SC", "SimHei"):
        if font in font_manager.get_font_names():
            plt.rcParams["font.family"] = font
            break
    plt.rcParams.update({"axes.unicode_minus": False, "font.size": 10})
    fig, axes = plt.subplots(1, 2, figsize=(12, 5.25))
    fig.subplots_adjust(left=.073, bottom=.21, right=.97, top=.74, wspace=.23)
    fig.text(.027, .915, "线程数对 Qwen3-1.7B 推理吞吐的影响", size=18, weight="bold", color="#142b41")
    fig.text(.027, .855, f"{rows['F16', default, 'tg128']['cpu_info']}    /    CPU 默认 {default} 线程",
             color="#485869")
    x = sorted(set(THREADS) | {default})
    for ax, stage, label in zip(axes, ("pp512", "tg128"), ("处理 512 个输入 token", "逐步生成 128 个 token")):
        ax.set_title(label, loc="left", pad=10, size=12)
        ax.grid(axis="y", color="#dce3eb", lw=.8)
        ax.set_axisbelow(True)
        ax.spines[["top", "right", "left"]].set_visible(False)
        ax.spines["bottom"].set_color("#a9b7c2")
        ax.tick_params(length=0, pad=6, colors="#42556b")
        ax.set_xticks(x)
        ax.set_xlabel("CPU 线程数", labelpad=6)
        ax.set_ylabel("tokens/s")
        for kind, color, marker in [("F16", "#576785", "s"), ("Q8_0", "#c25813", "^"), ("Q4_K_M", "#007d75", "o")]:
            values = [rows[kind, n, stage] for n in x]
            ax.errorbar(x, [r["avg_ts"] for r in values], yerr=[r["stddev_ts"] for r in values],
                        color=color, marker=marker, ms=5.5, lw=2, elinewidth=1, capsize=3, label=kind)
        ax.set_ylim(bottom=0)
    fig.legend(*axes[0].get_legend_handles_labels(), loc="upper right", ncol=3,
               frameon=False, bbox_to_anchor=(.983, .97))
    fig.text(.027, .04, "点为 5 次测量的平均值，误差线为样本标准差。两阶段独立计时，均经过预热。",
             fontsize=9, color="#485869")
    fig.savefig(path, dpi=170)
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", nargs="?", type=Path, default=RUNS / "a3")
    parser.add_argument("--plot", action="store_true")
    parser.add_argument("--run", action="store_true", help="Run or resume the sweep before analysis")
    args = parser.parse_args()
    if args.run:
        subprocess.run([sys.executable, Path(__file__).with_name("a3_run.py"),
                        "--out", args.folder], check=True)
    default, rows = load_sweep(args.folder)
    table = list(summarize(default, rows))
    with (args.folder / "summary.csv").open("w", encoding="utf-8", newline="") as out:
        writer = csv.DictWriter(out, fieldnames=table[0].keys())
        writer.writeheader()
        writer.writerows(table)
    plan = read_json(args.folder / "plan.json")
    reference = rows["F16", default, "tg128"]
    report = dict(cpu=reference["cpu_info"], build=reference["build_commit"],
                  bench_sha256=plan["bench_sha256"], default_threads=default, models={})
    for kind in reversed(KINDS):
        best = select_threads(table, kind, default)
        n = best["threads"]
        pp = rows[kind, n, "pp512"]["avg_ts"]
        seconds = sum(read_json(args.folder / f"{k}-{t:02}" / "run.json")["elapsed_seconds"]
                      for k, t in plan["order"] if k == kind)
        report["models"][kind] = dict(sha256=plan["models"][kind]["sha256"], threads=n,
                                     tg128=best["mean_tps"], pp512=pp,
                                     speedup_vs_default=best["speedup_vs_default"],
                                     sweep_seconds=round(seconds, 3))
        print(f"{kind:7} {n:2} threads  tg128 {best['mean_tps']:.2f} t/s"
              f"  {best['speedup_vs_default']:.3f}x default  pp512 {pp:.2f} t/s  sweep {seconds:.1f}s")
    save(args.folder / "selection.json", report)
    if args.plot:
        plot(default, rows, args.folder / "cpu.png")


if __name__ == "__main__":
    main()
