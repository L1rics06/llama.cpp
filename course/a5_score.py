"""Strict one-answer scoring. No repair, extraction from prose or tool execution."""

import json
import re


def unique(items):
    obj = dict(items)
    if len(obj) != len(items):
        raise ValueError("Duplicate JSON key")
    return obj


def invalid(value):
    raise ValueError(value)


def score(case, text):
    expected = case["expected"]
    text = text.strip()
    if case["id"][0] != "T":
        pattern = r"-?(?:0|[1-9][0-9]*)" if case["id"][0] == "M" else "[ABCD]"
        return {"format": bool(re.fullmatch(pattern, text)), "correct": text == expected}
    try:
        obj = json.loads(text, object_pairs_hook=unique, parse_constant=invalid)
    except ValueError:
        obj = None
    parsed = type(obj) is dict
    name = parsed and obj.get("name") == expected["name"]
    args = obj.get("arguments") if parsed else None
    gold = expected["arguments"]
    match = (type(args) is dict and args.keys() == gold.keys()
             and all(type(args[k]) is type(v) and args[k] == v for k, v in gold.items()))
    return {"format": parsed, "tool": name, "arguments": match,
            "correct": name and match and obj.keys() == expected.keys()}
