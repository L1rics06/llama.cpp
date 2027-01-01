"""Recompute the report's main tables offline from the materials checkout."""
import csv
import json
import math
from pathlib import Path
from statistics import mean, stdev
import sys

import a3_report
import a4_report
import a5_report


def rows(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def check(condition, label):
    if not condition:
        raise ValueError(label)


def compare(path, values):
    actual = [{k: str(v) for k, v in row.items()} for row in values]
    check(rows(path) == actual, f"Recomputed data do not match {path}")


def verify_cpu(folder):
    default, samples = a3_report.load_sweep(folder)
    table = list(a3_report.summarize(default, samples))
    compare(folder / "summary.csv", table)
    check(default == 14 and len(table) == 42, "Unexpected thread sweep")
    print("A3: 21 CPU configurations, two phases each")


def verify_model(folder):
    cases, data = a5_report.load(folder)
    _, totals, paired, _ = a5_report.analyze(cases, data)
    compare(folder / "scores.csv", totals)
    compare(folder / "paired.csv", paired)
    print("A5: 60 prompts x 3 formats x 2 orders, scores and paired comparisons")


def verify_patch(folder):
    final = [r for r in rows(folder / "summary.csv") if r["run"] in ("v2", "v2-control")]
    check([(r["run"], r["threads"]) for r in final] ==
          [("v2", "1"), ("v2", "14"), ("v2-control", "14")], "Missing B5 comparisons")
    for row in final:
        samples = {"base": [], "patch": []}
        order = ["base", "patch", "patch", "base"]
        if row["run"] == "v2-control":
            order = ["patch", "base", "base", "patch"]
        for i, variant in enumerate(order, 1):
            path = folder / row["run"] / f"t{row['threads']}-{i}-{variant}.json"
            record, = json.loads(path.read_bytes())
            check(str(record["n_gen"]) == row["tg"] and str(record["n_threads"]) == row["threads"]
                  and record["n_gpu_layers"] == 0, str(path))
            samples[variant].extend(record["n_gen"] * 1e9 / ns for ns in record["samples_ns"])
        for key, values in samples.items():
            check(len(values) == int(row["samples_each"]), "Unexpected B5 sample count")
            check(math.isclose(mean(values), float(row[key + "_ts"])) and
                  math.isclose(stdev(values), float(row["sd_" + key])), "Unexpected B5 rate")
        delta = 100 * (mean(samples["patch"]) / mean(samples["base"]) - 1)
        check(math.isclose(delta, float(row["change_pct"])), "Unexpected B5 gain")
        print(f"B5: {row['run']} t{row['threads']} {delta:+.2f}%")
    wiki = json.loads((folder / "wiki/wiki.json").read_bytes())
    plan = json.loads((folder / "v2/plan.json").read_bytes())
    check(wiki["model_sha256"] == plan["sha256"], "Different models")
    for key, entry in wiki["results"].items():
        log = (folder / "wiki" / (key + ".txt")).read_text(encoding="utf8")
        check(entry["backend"] == plan["binaries"][key]["ggml-cpu.dll"], "Different CPU DLL")
        check(f"Final estimate: PPL = {entry['ppl']:.4f}" in log and entry["scored"] == 1022,
              "Unexpected WikiText result")
    base, patch = (wiki["results"][key] for key in ("base", "patch"))
    check(base["backend"] != patch["backend"] and base["ppl"] == patch["ppl"] and
          base["kld_sha256"] == patch["kld_sha256"], "WikiText comparison failed")
    print(f"WikiText: both logs report {base['ppl']:.4f}, archived digests agree")


def main(root):
    verify_cpu(root / "2026-12-30-a3")
    a4 = root / "2026-12-30-a4"
    groups, _ = a4_report.load(a4)
    compare(a4 / "summary.csv", a4_report.summarize(groups))
    print("A4: all 120 timings, device placement and summary")
    verify_model(root / "2026-12-30-a5/quality")
    verify_patch(root / "2026-12-31-b5")


if __name__ == "__main__":
    default_root = Path(__file__).resolve().parents[2] / "materials/experiments"
    main(Path(sys.argv[1]) if len(sys.argv) > 1 else default_root)
