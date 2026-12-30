"""Recompute A5 scores and paired token changes offline, without model files."""

import argparse
import csv
import json
import math
from pathlib import Path
import re

from a3_report import read_json
from a5_holdout import check as check_holdout
from a5_cases import dataset
from a5_run import FLAGS, KINDS, SETTINGS, UPSTREAM, evidence
from a5_score import score
from a5_view import render
from bench import RUNS


def load(folder):
    plan = read_json(folder / "plan.json")
    cases = read_json(folder / "cases.json")
    if (cases != dataset() or plan["settings"] != SETTINGS or plan["flags"] != FLAGS
            or plan["upstream"] != UPSTREAM or plan["rounds"] != ["forward", "reverse"]):
        raise ValueError("Unexpected test data or configuration")
    ids = [c["id"] for c in cases]
    data, counts = {}, {}
    for kind in KINDS:
        if kind != "F16" and (plan["models"][kind]["parent_sha256"]
                              != plan["models"]["F16"]["sha256"]):
            raise ValueError("Model source mismatch")
        evidence("\n".join(read_json(folder / f"{kind}.device.json")["evidence"]))
        rows = [json.loads(line) for line in (folder / f"{kind}.jsonl").read_bytes().splitlines()]
        if [r["id"] for r in rows] != ids + ids[::-1]:
            raise ValueError(f"Incomplete or reordered samples for {kind}")
        for i, row in enumerate(rows):
            key = row["id"]
            if counts.setdefault(key, row["prompt_n"]) != row["prompt_n"]:
                raise ValueError("Prompt token count changed")
            remaining = iter(row["tokens"])
            if (row["stop"] not in ("eos", "limit") or not row["reported"]
                    or not all(t in remaining for t in row["reported"])
                    or len(row["candidates"]) != len(row["reported"])):
                raise ValueError(f"Invalid record {kind}/{key}")
            for tid, top in zip(row["reported"], row["candidates"]):
                if (not top or len(top) > SETTINGS["n_probs"] or top[0]["id"] != tid
                        or not all(math.isfinite(p["logprob"]) and p["logprob"] <= 1e-6 for p in top)):
                    raise ValueError(f"Invalid greedy trace {kind}/{key}")
            data[kind, key, 1 + i // len(ids)] = row
    return cases, data


def write_csv(path, rows):
    with path.open("w", encoding="utf8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=rows[0].keys())
        writer.writeheader()
        for row in rows:
            # Remove Markdown line-end spaces only from the display exports.
            # Raw text and all scores come from the unchanged JSONL records.
            writer.writerow({key: re.sub(r"[ \t]+(?=\r?\n)", "", value)
                             if key in ("response", "content") else value
                             for key, value in row.items()})


def last_integer(row):
    """Exploratory only. A terminal integer may have a short unit after it."""
    if row["stop"] != "eos":
        return ""
    m = re.search(r"(?<![0-9.])(-?[0-9]+)\s*(?:辆车|车|分钟)?[。.]?$", row["content"].strip())
    return m[1] if m else ""


def diagnostics(cases, data):
    math_rows, logic = [], []
    for kind in KINDS:
        for c in cases:
            key = c["id"]
            row = data[kind, key, 1]
            if key.startswith("M"):
                answer = last_integer(row)
                math_rows.append(dict(model=kind, id=key, expected=c["expected"],
                                      terminal_integer=answer, match=answer == c["expected"],
                                      stop=row["stop"], content=row["content"]))
            if key.startswith("L"):
                top = row["candidates"][0] if row["tokens"] == row["reported"] else []
                p = next((p for p in top if p["token"] == c["expected"]), None)
                logic.append(dict(model=kind, id=key, expected=c["expected"],
                                  selected=top[0]["token"] if top else "",
                                  gold_prob=math.exp(p["logprob"]) if p else "",
                                  loss=-p["logprob"] if p else None))
    return math_rows, logic


def validate_holdout(path, plan):
    choice = read_json(path / "selection.json")
    for kind in KINDS[1:]:
        info = choice["models"][kind]
        model = plan["models"][kind]
        if info["sha256"] != model["sha256"]:
            raise ValueError("Holdout model mismatch")
        for n in {choice["default_threads"], info["threads"]}:
            records = read_json(path / f"{kind}-{n}.json")
            check_holdout(records, model["name"], n)
            if any(r["build_commit"] != choice["build"] or r["cpu_info"] != choice["cpu"]
                   for r in records):
                raise ValueError("A3 environment mismatch")


def analyze(cases, data):
    detail, totals, paired, changes = [], [], [], []
    for kind in KINDS:
        for c in cases:
            key = c["id"]
            r, repeat = (data[kind, key, i] for i in (1, 2))
            s = score(c, r["content"])
            detail.append(dict(model=kind, id=key, correct=s["correct"], format=s["format"],
                               tool=s.get("tool", ""), arguments=s.get("arguments", ""),
                               stop=r["stop"], same_tokens=r["tokens"] == repeat["tokens"],
                               same_score=s == score(c, repeat["content"]),
                               response=r["content"]))
        block = [r for r in detail if r["model"] == kind]
        def count(field, prefix=""):
            return sum(bool(r[field]) for r in block if r["id"].startswith(prefix))
        totals.append(dict(model=kind, json=count("format", "T"), tool=count("tool"),
                           arguments=count("arguments"), calls=count("correct", "T"),
                           math_format=count("format", "M"), math=count("correct", "M"),
                           logic_format=count("format", "L"), logic=count("correct", "L"),
                           correct=count("correct"), same_tokens=count("same_tokens"),
                           same_score=count("same_score"), limit=sum(r["stop"] == "limit" for r in block)))
    for a, b in [("F16", "Q8_0"), ("F16", "Q4_K_M"), ("Q8_0", "Q4_K_M")]:
        counts = [0] * 4
        for c in cases:
            key = c["id"]
            x, y = (data[k, key, 1] for k in (a, b))
            left, right = (score(c, r["content"])["correct"] for r in (x, y))
            counts[2 * int(left) + int(right)] += 1
            if x["tokens"] == y["tokens"]:
                continue
            index = next((j for j, (u, v) in enumerate(zip(x["tokens"], y["tokens"])) if u != v), None)
            item = dict(before=a, after=b, id=key, was_correct=left, now_correct=right,
                        step="" if index is None else index + 1, before_token="", after_token="",
                        before_log_margin="", after_log_margin="")
            if index is not None and all(r["reported"] == r["tokens"] for r in (x, y)):
                for label, r in [("before", x), ("after", y)]:
                    top = r["candidates"][index]
                    item[label + "_token"] = top[0]["token"]
                    if len(top) >= 2:
                        item[label + "_log_margin"] = round(top[0]["logprob"] - top[1]["logprob"], 6)
            changes.append(item)
        paired.append(dict(before=a, after=b, both_correct=counts[3], lost=counts[2],
                           gained=counts[1], both_wrong=counts[0]))
    return detail, totals, paired, changes


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", nargs="?", type=Path, default=RUNS / "a5/quality")
    folder = parser.parse_args().folder
    cases, data = load(folder)
    result = analyze(cases, data)
    render(folder, cases, data)
    math_rows, logic = diagnostics(cases, data)
    write_csv(folder / "math_review.csv", math_rows)
    write_csv(folder / "logic_probs.csv", logic)
    for kind in KINDS:
        losses = [r["loss"] for r in logic if r["model"] == kind]
        print(kind, "terminal integer:", sum(r["match"] for r in math_rows if r["model"] == kind),
              "logic NLL:", sum(losses) / len(losses) if None not in losses else "incomplete")
    if (folder.parent / "holdout").is_dir():
        validate_holdout(folder.parent / "holdout", read_json(folder / "plan.json"))
    for name, rows in zip(("answers", "scores", "paired", "changes"), result):
        if rows:
            write_csv(folder / f"{name}.csv", rows)
    for row in result[1] + result[2]:
        print(row)


if __name__ == "__main__":
    main()
