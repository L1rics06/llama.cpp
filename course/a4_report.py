"""Check the archived A4 experiment and compare like-for-like throughput."""

import argparse
import csv
from pathlib import Path
import re
from statistics import mean, stdev

from a3_report import read_json
from a3_run import KINDS
from a4_run import ORDER, command, validate
from a4_setup import PACKAGES, UPSTREAM
from bench import RUNS


def load(folder):
    plan = read_json(folder / "plan.json")
    expected = [list(item) for item in ORDER + ORDER[::-1]]
    if (plan["order"] != expected or plan["packages"] != PACKAGES or plan["commit"] != UPSTREAM):
        raise ValueError("Unexpected release or run order")
    groups = {}
    devices = {}
    common = {}
    for i, (kind, device) in enumerate(expected, 1):
        src = folder / f"{i:02}-{kind}-{device}"
        info = plan["models"][kind]
        if kind != "F16" and info["parent_sha256"] != plan["models"]["F16"]["sha256"]:
            raise ValueError("Inconsistent source weights")
        meta = read_json(src / "run.json")
        if meta["command"] != command(info["name"], device) or meta["model_sha256"] != info["sha256"]:
            raise ValueError(f"Command or hash mismatch in {src}")
        if common.setdefault("runner", meta["runner_sha256"]) != meta["runner_sha256"]:
            raise ValueError(f"Different runner in {src}")
        log = (src / "placement.txt").read_text(encoding="utf8")
        rows = read_json(src / "bench.json")
        validate(rows, log, info["name"], device)
        with (src / "gpu.csv").open(encoding="utf8") as stream:
            samples = list(csv.DictReader(stream, skipinitialspace=True))
        if len(samples) < 2:
            raise ValueError(f"Missing GPU telemetry in {src}")
        if any(common.setdefault("driver", s["driver_version"]) != s["driver_version"] for s in samples):
            raise ValueError(f"Driver changed in {src}")
        if device == "CUDA0":
            buf = float(re.search(r"CUDA0 model buffer size = +([0-9.]+)", log)[1])
            used = [int(r["memory.used [MiB]"]) for r in samples]
            devices.setdefault(kind, []).append((buf, used[0], max(used)))
        for r in rows:
            if common.setdefault(kind, r["model_size"]) != r["model_size"]:
                raise ValueError(f"Model size changed in {src}")
            for key in ("cpu_info", "gpu_info", "build_number", "repack", "flash_attn",
                        "type_act", "poll", "cpu_mask", "cpu_strict"):
                if common.setdefault(key, r[key]) != r[key]:
                    raise ValueError(f"Inconsistent {key} in {src}")
            phase = "pp512" if r["n_prompt"] else "tg128"
            rates = [(r["n_prompt"] + r["n_gen"]) * 1e9 / ns for ns in r["samples_ns"]]
            groups.setdefault((kind, phase, device), []).append(rates)
    return groups, devices


def summarize(groups):
    for kind in reversed(KINDS):
        for phase in ("pp512", "tg128"):
            row = dict(model=kind, phase=phase)
            for name, device in (("cpu", "CPU"), ("gpu", "CUDA0")):
                a, b = groups[kind, phase, device]
                row[name + "_round1"] = mean(a)
                row[name + "_round2"] = mean(b)
                row[name + "_mean"] = mean(a + b)
                row[name + "_sd"] = stdev(a + b)
            row["gpu_over_cpu"] = row["gpu_mean"] / row["cpu_mean"]
            yield {k: round(v, 6) if isinstance(v, float) else v for k, v in row.items()}


def plot(table, target):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib import font_manager
    for font in ("Microsoft YaHei", "Noto Sans CJK SC", "SimHei"):
        if font in font_manager.get_font_names():
            plt.rcParams["font.family"] = font
            break
    fig, axes = plt.subplots(1, 2, figsize=(12, 5.1))
    fig.subplots_adjust(left=.092, bottom=.2, right=.98, top=.73, wspace=.28)
    fig.text(.026, .903, "Qwen3-1.7B  /  CPU 与 CUDA 推理速度", size=18, weight="bold", color="#142b41")
    fig.text(.026, .835, "i7-13650HX  ·  14 线程      /      RTX 4060 Laptop  ·  29 层全部卸载",
             color="#485869")
    for ax, phase, title in zip(axes, ("pp512", "tg128"), ("处理 512 个输入 token", "逐步生成 128 个 token")):
        subset = [r for r in table if r["phase"] == phase]
        maximum = max(r["gpu_mean"] + r["gpu_sd"] for r in subset)
        for name, label, shift, color in (("cpu", "CPU", -.15, "#576785"), ("gpu", "CUDA", .15, "#007d75")):
            y = [i + shift for i in range(3)]
            vals = [r[name + "_mean"] for r in subset]
            err = [r[name + "_sd"] for r in subset]
            ax.barh(y, vals, .225, color=color, label=label, xerr=err,
                    error_kw=dict(ecolor="#183047", capsize=3, lw=1))
            for pos, val, sd in zip(y, vals, err):
                ax.text(val + sd + .025 * maximum, pos, f"{val:,.1f}", va="center", size=10, color="#183047")
        ax.set_title(title, loc="left", pad=12, size=12)
        ax.set_yticks(range(3), [r["model"] for r in subset])
        ax.set_ylim(2.5, -.5)
        ax.set_xlim(0, 1.24 * maximum)
        ax.set_xlabel("tokens/s", color="#42556b")
        ax.set_axisbelow(True)
        ax.grid(axis="x", color="#dce3eb", lw=.8)
        ax.spines[:].set_visible(False)
        ax.tick_params(length=0, pad=5, colors="#42556b")
    fig.legend(*axes[0].get_legend_handles_labels(), loc="upper right", ncol=2,
               frameon=False, bbox_to_anchor=(.982, .964))
    fig.text(.026, .038, "每项正序、反序各测 5 次。条形为 10 次均值，误差线为样本标准差。两图横轴刻度不同。",
             color="#485869", size=9)
    fig.savefig(target, dpi=160)
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, nargs="?", default=RUNS / "a4")
    parser.add_argument("--plot", action="store_true")
    args = parser.parse_args()
    groups, devices = load(args.folder)
    table = list(summarize(groups))
    with (args.folder / "summary.csv").open("w", encoding="utf8", newline="") as out:
        writer = csv.DictWriter(out, fieldnames=table[0].keys())
        writer.writeheader()
        writer.writerows(table)
    for row in table:
        print("{model:7} {phase}: {cpu_mean:.2f} -> {gpu_mean:.2f} ({gpu_over_cpu:.2f}x)".format(**row))
    print("GPU MiB (model, board at start, board sampled max):", devices)
    if args.plot:
        plot(table, args.folder / "comparison.png")


if __name__ == "__main__":
    main()
