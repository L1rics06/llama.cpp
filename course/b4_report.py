"""Recalculate B4 results offline from llama-bench durations and check records."""
import argparse
import csv
import json
from pathlib import Path
import statistics as stats

from b4_run import MODES, validate


def read(file):
    return json.loads(file.read_bytes())


def summarize(folder):
    plan = read(folder / "plan.json")
    modes = tuple(plan["modes"])
    checks = read(folder / "checks.json")
    if modes not in (MODES, MODES[:2]) or [c["mode"] for c in checks] != list(modes):
        raise ValueError("Unknown modes")
    for c in checks:
        if (c["eligible"] <= 0 or c["checked"] + c["fallback"] != c["eligible"]
                or (c["checked"] > 0) != (c["mode"] != "off")
                or len(c["steps"]) < 2 or any(c[k] != checks[0][k] for k in
                ("eligible", "steps", "output_sha256"))):
            raise ValueError("Invalid generation check")
    results = []
    for threads, pp, tg in ((14, 512, 128), (1, 0, 32)):
        rates = {}
        config = None
        for i, mode in enumerate((*modes, *reversed(modes)), 1):
            data = read(folder / f"t{threads}-{i}-{mode}.json")
            validate(data, plan["model"], threads, pp, tg, 2)
            for item in data:
                settings = {k: v for k, v in item.items() if not k.startswith(("avg_", "stddev_", "samples_"))
                            and k not in ("n_prompt", "n_gen", "test_time")}
                if config is None:
                    config = settings
                if config != settings:
                    raise ValueError("Inconsistent configuration")
                stage = f"pp{pp}" if item["n_prompt"] else f"tg{tg}"
                n = item["n_prompt"] + item["n_gen"]
                rates.setdefault(stage, {}).setdefault(mode, []).extend(n*1e9/ns for ns in item["samples_ns"])
        for stage, samples in rates.items():
            add_control(results, stage, threads, samples)
    if (folder / "confirm-1-vnni.json").exists():
        from b4_confirm import report
        add_control(results, "repeat128", 14, report(folder, plan["model"]))
    if (folder / "affinity.json").exists():
        from b4_pin import pinned
        add_control(results, "pinned32", 1, pinned(folder, True))
    return results


def add_control(results, stage, threads, rates):
    for mode in ("off", "avx2", "vnni"):
        if mode not in rates:
            continue
        samples, baseline = rates[mode], rates["off"]
        gains = [100*(stats.mean(samples[j:j+2])/stats.mean(baseline[j:j+2])-1) for j in (0,2)]
        results.append(dict(threads=threads, stage=stage, mode=mode, samples=len(samples),
            mean_ts=stats.mean(samples), sd_ts=stats.stdev(samples),
            gain_pct=100*(stats.mean(samples)/stats.mean(baseline)-1),
            forward_pct=gains[0], reverse_pct=gains[1]))


def plot(folder, rows):
    import matplotlib.pyplot as plt
    plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "Noto Sans CJK SC", "DejaVu Sans"]
    fig, axes = plt.subplots(1, 3, figsize=(12.5, 4.4))
    fig.subplots_adjust(top=.72, bottom=.19, left=.06, right=.98, wspace=.24)
    fig.text(.04, .89, "Qwen3-1.7B  /  Q8_0    整模型 CPU 吞吐", weight="bold", fontsize=17)
    fig.text(.04, .80, "每组 4 次测量，柱高为均值，误差线为样本标准差。各图纵轴分别标度，单位为 token/s。", fontsize=11)
    stages = {r["stage"] for r in rows}
    panels = [("tg128", "14 线程生成 · tg128"),
              ("repeat128", "14 线程复测 · tg128") if "repeat128" in stages else ("pp512", "14 线程输入 · pp512"),
              ("pinned32", "固定单核生成 · tg32") if "pinned32" in stages else ("tg32", "未绑核生成 · tg32")]
    for ax, (stage, title) in zip(axes, panels):
        group = [r for r in rows if r["stage"] == stage]
        means = [r["mean_ts"] for r in group]
        errors = [r["sd_ts"] for r in group]
        labels = [dict(off="原版路径", avx2="四行 AVX2", vnni="四行 VNNI")[r["mode"]] for r in group]
        colors = [dict(off="#465a73", avx2="#207e86", vnni="#d88836")[r["mode"]] for r in group]
        ax.bar(labels, means, color=colors,
               yerr=errors, capsize=4, width=.64)
        top = max(m+s for m,s in zip(means, errors))
        ax.set_ylim(0, top*1.24)
        for i, (m, s) in enumerate(zip(means, errors)):
            ax.text(i, m+s+.03*top, f"{m:.2f}", ha="center", fontsize=11, weight="bold")
        ax.set_title(title, loc="left", fontsize=12)
        ax.spines[:].set_visible(False)
        ax.set_axisbelow(True)
        ax.grid(axis="y", color="#e0e6ec")
        ax.tick_params(length=0)
    fig.text(.04, .043, "基线和两种优化共用同一份 CPU 后端，测速关闭逐行校验。单线程和 14 线程的生成长度不同。", fontsize=10)
    fig.savefig(folder / "b4.png", dpi=135)
    plt.close(fig)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("folder", type=Path)
    p.add_argument("--plot", action="store_true")
    args = p.parse_args()
    rows = summarize(args.folder)
    with (args.folder / "summary.csv").open("w", encoding="utf8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0])
        writer.writeheader()
        writer.writerows(rows)
    if args.plot:
        plot(args.folder, rows)
    for r in rows:
        print(r["stage"], r["mode"], *(round(r[k], 3) for k in
              ("mean_ts", "sd_ts", "gain_pct", "forward_pct", "reverse_pct")))
