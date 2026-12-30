"""Audit B3 timing records and plot the Qwen matrix results offline."""
import argparse
from collections import Counter, defaultdict
import csv
import json
from math import isclose
from pathlib import Path
from statistics import mean, median, stdev


def read_run(path):
    meta = json.loads((path / "manifest.json").read_bytes())
    names = meta["names"]
    n = len(names)
    cases = {f"synthetic-{i}": i for i in (8, 128, 2048, 32768)}
    cases["qwen-2048"] = 2048
    if set(meta["checks"]) != set(cases) or len(set(names)) != n or names[:2] != ["msvc", "clang"]:
        raise ValueError(f"{path}: incomplete manifest")
    slots, counts, data = set(), Counter(), defaultdict(list)
    with (path / "raw.csv").open(newline="", encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            case, k = r["case"], r["kernel"]
            t, pos, rows, blocks, reps, ns = (int(r[key]) for key in
                ("trial", "position", "rows", "blocks", "repeats", "elapsed_ns"))
            slot = case, t, pos
            if (slot in slots or not 1 <= t <= 2*n or not 1 <= pos <= n or
                    k not in names or rows != cases[case] or blocks != 64 or min(reps, ns) <= 0):
                raise ValueError(f"{path}: invalid record {r}")
            slots.add(slot)
            counts[case, k, t] += 1
            counts[case, pos, k] += 1
            value = ns / (rows * reps)
            if not isclose(value, float(r["ns_per_row"]), rel_tol=1e-12):
                raise ValueError(f"{path}: inconsistent timing {r}")
            data[case, k].append(value)
    result = []
    for case in cases:
        for k in names:
            if (k not in meta["checks"][case] or
                    any(counts[case, k, t] != 1 for t in range(1, 2*n+1)) or
                    any(counts[case, pos, k] != 2 for pos in range(1, n+1))):
                raise ValueError(f"{path}: unbalanced trials for {case}, {k}")
            values = data[case, k]
            m = median(values)
            result.append(dict(run=path.name, case=case, kernel=k, samples=len(values),
                               median_ns=m, mean_ns=mean(values), sd_ns=stdev(values),
                               vs_msvc=median(data[case, "msvc"])/m,
                               vs_clang=median(data[case, "clang"])/m,
                               vs_up_vnni=median(data[case, "up_vnni"])/m if "up_vnni" in names else ""))
    return meta, result


def plot(root, results):
    import matplotlib.pyplot as plt
    plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "Noto Sans CJK SC", "DejaVu Sans"]
    labels = dict(msvc="部署版 MSVC", clang="上游 AVX2", b2="B2 拓宽", abi="单行函数",
                  mixed1="单行内联", mixed4="四行 F16C", lut4="四行查表", swap4="四行共享绝对值",
                  up_vnni="上游 VNNI", vnni4="VNNI 四行 F16C", lut_v="VNNI 四行查表",
                  swap_v="VNNI 共享绝对值")
    times = {(r["run"], r["kernel"]): r["median_ns"] for r in results if r["case"] == "qwen-2048"}
    fig, axes = plt.subplots(1, 2, figsize=(13, 5.8))
    fig.subplots_adjust(left=.135, right=.98, top=.78, bottom=.13, wspace=.48)
    fig.text(.04, .915, "Qwen3-1.7B   /   Q8_0 单核矩阵向量乘法", fontsize=18, weight="bold")
    fig.text(.04, .85, "第 0 层注意力 Q 投影    ·    2048 × 2048 真实权重，合成输入    ·    每行耗时中位数，越短越好", fontsize=11)
    for ax, a, b, title in zip(axes, ["first", "focus"], ["repeat", "focus-repeat"],
                                ["①   原始对照", "②   缩放查表与输入复用"]):
        keys = [k for run, k in times if run == a]
        for shift, run, color, label in [(-.18, a, "#174b77", "正序"), (.18, b, "#149282", "反序")]:
            bars = ax.barh([i+shift for i in range(len(keys))], [times[run,k] for k in keys],
                           height=.32, color=color, label=label)
            ax.bar_label(bars, fmt="%.2f", padding=4, fontsize=9)
        ax.set_yticks(range(len(keys)), [labels[k] for k in keys])
        ax.invert_yaxis()
        ax.set_xlim(0, max(times.values())*1.16)
        ax.set_xlabel("纳秒 / 行")
        ax.set_title(title, loc="left", weight="bold")
        ax.legend(loc="lower right", bbox_to_anchor=(1.02, .978), ncol=2, frameon=False)
        ax.spines[:].set_visible(False)
        ax.tick_params(length=0)
        ax.set_axisbelow(True)
        ax.grid(axis="x", color="#e4eaef")
    fig.savefig(root / "simd.png", dpi=155)
    plt.close(fig)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("root", type=Path)
    p.add_argument("--plot", action="store_true")
    args = p.parse_args()
    results = []
    for pair in [("first", "repeat"), ("focus", "focus-repeat")]:
        first, a = read_run(args.root / pair[0])
        second, b = read_run(args.root / pair[1])
        if first.pop("reverse") or not second.pop("reverse") or first != second:
            raise ValueError(f"Inconsistent manifests for {pair}")
        results.extend(a + b)
    with (args.root / "summary.csv").open("w", encoding="utf8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=results[0])
        writer.writeheader()
        writer.writerows(results)
    print(sum(r["samples"] for r in results), "timings verified")
    if args.plot:
        plot(args.root, results)


if __name__ == "__main__":
    main()
