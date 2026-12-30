"""Render a self-contained offline browser for the frozen first round."""

import json
import math
from pathlib import Path

from a5_run import KINDS
from a5_score import score


def compact(case, data):
    key = case["id"]
    rows = [data[k, key, 1] for k in KINDS]
    prefix = case["prompt"].split("user\n", 1)[1].split("<|im_end|>", 1)[0]
    gold = case["expected"]
    if not isinstance(gold, str):
        gold = json.dumps(gold, ensure_ascii=False, separators=(",", ":"))
    split = next((i for i, ids in enumerate(zip(*(r["tokens"] for r in rows)))
                  if len(set(ids)) > 1), None)
    same = all(r["tokens"] == rows[0]["tokens"] for r in rows)
    index = 0 if same else split
    aligned = index is not None and all(r["tokens"] == r["reported"] for r in rows)
    answers = []
    for kind, r in zip(KINDS, rows):
        s = score(case, r["content"])
        label = "通过" if s["correct"] else "格式不符" if not s["format"] else "答案有误"
        if key.startswith("T") and s["format"] and not s["correct"]:
            label = "参数有误" if s["tool"] else "工具有误"
        if r["stop"] == "limit":
            label = "达到长度上限"
        probs = []
        if aligned:
            probs = [[p["token"] or "〈结束〉", math.exp(p["logprob"])]
                     for p in r["candidates"][index][:3]]
        answers.append(dict(kind=kind, text=r["content"], label=label, probs=probs))
    return dict(key=key, question=prefix.split("用户要求：")[-1].split("\n")[-1], prompt=prefix,
                gold=gold, answers=answers, step=split + 1 if split is not None else 0, same=same)


def render(folder, cases, data):
    items = [compact(c, data) for c in cases]
    raw = json.dumps(items, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    template = Path(__file__).with_name("a5_view.html").read_text(encoding="utf8")
    (folder / "explore.html").write_bytes(template.replace("/*DATA*/[]", raw).encode())
