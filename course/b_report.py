"""Verify two six-kernel runs from CSV files and render the SIMD comparison."""

import argparse
import csv
import json
from pathlib import Path

from b_simd import NAMES, summarize


def read(folder):
    info = json.loads((folder / "manifest.json").read_bytes())
    with (folder / "raw.csv").open(encoding="utf8") as stream:
        raw = list(csv.DictReader(stream))
    expected = {(case, k, i) for case in info["checks"] for k in NAMES for i in range(1, 13)}
    if len(raw) != len(expected):
        raise ValueError("Missing or duplicate samples")
    for r in raw:
        trial = int(r["trial"])
        expected.remove((r["case"], r["kernel"], trial))
        pos = int(r["position"])
        order = (0, 1, 5, 2, 4, 3)
        if not 1 <= pos <= 6 or NAMES[(order[pos-1] + trial-1) % 6] != r["kernel"]:
            raise ValueError("Wrong sample order")
        n = int(r["rows"])
        repeat = int(r["repeats"])
        if n != int(r["case"].split("-")[1]) or int(r["blocks"]) != 64 or repeat < 1:
            raise ValueError("Wrong workload")
        ns = int(r["elapsed_ns"]) / (n * repeat)
        if ns <= 0 or ns != float(r["ns_per_row"]) or int(r["weight_bytes"]) != n * 64 * 34:
            raise ValueError("Incorrect time or weight size")
    with (folder / "summary.csv").open(encoding="utf8") as stream:
        if list(csv.DictReader(stream)) != [{k: str(v) for k, v in r.items()} for r in summarize(raw)]:
            raise ValueError("Summary does not match raw timings")
    return info, {(r["case"], r["kernel"]): r for r in summarize(raw)}


def plot(tables, path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib import font_manager
    for font in ("Microsoft YaHei", "Noto Sans CJK SC", "SimHei"):
        if font in font_manager.get_font_names():
            plt.rcParams["font.family"] = font
            break
    fig, (left, right) = plt.subplots(1, 2, figsize=(12.4, 5.5), gridspec_kw={"width_ratios": [1.15, 1]})
    fig.subplots_adjust(left=.117, right=.96, top=.73, bottom=.21, wspace=.30)
    fig.text(.027, .908, "Q8 点积  /  单核 SIMD 优化", size=18, weight="bold", color="#142b41")
    fig.text(.027, .839, "每行 2048 个权重，分为 64 个量化块。左图越短越快，右图越高越快。", color="#485869")
    labels = ["标量 C", "自动向量化", "手写 AVX2", "行末归约", "先广播缩放值", "四行复用输入"]
    colors = ["#8795ad", "#50668e", "#50668e", "#c25813", "#218b84", "#00695e"]
    left.set_title("真实查询矩阵  ·  每行耗时", loc="left", pad=12)
    right.set_title("合成矩阵  ·  四行版相对自动向量化", loc="left", pad=12)
    for ax in (left, right):
        ax.spines[:].set_visible(False)
        ax.set_axisbelow(True)
        ax.tick_params(length=0, pad=7, colors="#42556b")
    left.grid(axis="x", color="#dce3eb", lw=.8)
    for y, key in enumerate(NAMES):
        v, repeat = [t["qwen-2048", key]["median_ns"] for t in tables]
        left.barh(y, v, height=.5, color=colors[y])
        left.plot(repeat, y, "o", color="#182e42", ms=4)
        left.text(max(v, repeat) + 10, y, f"{v:.1f}", va="center", size=10, color="#183047")
    left.set_yticks(range(6), labels)
    left.set_xlim(0, max(t["qwen-2048", "scalar"]["median_ns"] for t in tables) * 1.2)
    left.invert_yaxis()
    left.set_xlabel("ns / 行")
    right.grid(axis="y", color="#dce3eb", lw=.8)
    right.axhline(1, color="#50668e", lw=1.4, ls="--")
    for j, table in enumerate(tables):
        ratios = [table[f"synthetic-{n}", "four_rows"]["vs_auto"] for n in (8, 128, 2048, 32768)]
        x = [i + (j - .5) * .32 for i in range(4)]
        right.bar(x, ratios, .29, color=("#007d75", "#8497af")[j], label=("第一轮", "复测")[j])
        for pos, val in zip(x, ratios):
            right.text(pos, val + .06, f"{val:.2f}", size=9, ha="center", color="#183047")
    right.set_ylim(0, right.get_ylim()[1] * 1.22)
    right.set_xticks(range(4), ["17 KiB", "272 KiB", "4.25 MiB", "68 MiB"])
    right.set_xlabel("权重大小")
    right.set_ylabel("加速比（倍）")
    right.legend(frameon=False, loc="upper right", ncol=2)
    fig.text(.027, .045, "每轮每项取 12 个计时样本的中位数。左图条形为第一轮，圆点为复测。两图均使用合成输入向量。",
             color="#485869", size=9)
    fig.savefig(path, dpi=155)
    plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("first", type=Path)
    parser.add_argument("second", type=Path)
    parser.add_argument("--plot", type=Path)
    args = parser.parse_args()
    a, first = read(args.first)
    b, second = read(args.second)
    if a != b:
        raise ValueError("Inputs, build, affinity or numerical results changed")
    for t in (first, second):
        print(t["qwen-2048", "four_rows"])
    if args.plot:
        plot((first, second), args.plot)
