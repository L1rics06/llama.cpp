"""Run the fixed paired quality test through one loopback-only CUDA server at a time."""

import argparse
from contextlib import contextmanager
from datetime import datetime, timezone
import http.client
import json
from pathlib import Path
import re
import socket
import subprocess
import time

from a2_fetch import BASE, digest
from a3_report import read_json
from a4_setup import BIN, RELEASE, UPSTREAM
from a5_cases import dataset
from bench import RUNS


SERVER = BIN / "llama-server.exe"
KINDS = ("F16", "Q8_0", "Q4_K_M")
HOST = "127.0.0.1"
FLAGS = ["--offline", "--no-webui", "--no-slots", "--no-cache-prompt", "--fit", "off",
         "-np", "1", "-c", "2048", "-dev", "CUDA0", "-ngl", "99", "-t", "14", "--verbose"]
SETTINGS = dict(temperature=0, seed=42, n_predict=64, cache_prompt=False, stream=False,
                return_tokens=True, n_probs=5, post_sampling_probs=False,
                repeat_penalty=1.0, top_k=0, top_p=1.0, min_p=0.0)


def save(path, value):
    path.write_bytes((json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode())


def query(port, prompt=None):
    conn = http.client.HTTPConnection(HOST, port, timeout=60)
    try:
        if prompt is None:
            conn.request("GET", "/health")
        else:
            body = json.dumps(dict(SETTINGS, prompt=prompt), ensure_ascii=False).encode()
            conn.request("POST", "/completion", body, {"Content-Type": "application/json"})
        res = conn.getresponse()
        data = res.read()
        if res.status != 200:
            raise RuntimeError(f"{res.status} {data[:250]}")
        return json.loads(data)
    finally:
        conn.close()


@contextmanager
def server(name, log):
    with socket.socket() as s:
        s.bind((HOST, 0))
        port = s.getsockname()[1]
    cmd = [SERVER, "-m", name, "--host", HOST, "--port", str(port), *FLAGS]
    with log.open("wb") as out:
        proc = subprocess.Popen(cmd, cwd=BASE, stdin=subprocess.DEVNULL,
                                stdout=out, stderr=subprocess.STDOUT)
        try:
            for _ in range(200):
                if proc.poll() is not None:
                    raise RuntimeError(f"Server stopped. Inspect {log}")
                try:
                    if query(port).get("status") == "ok":
                        break
                except (OSError, RuntimeError):
                    pass
                time.sleep(.25)
            else:
                raise TimeoutError("Model initialization timed out")
            yield port
        finally:
            if proc.poll() is None:
                proc.terminate()
            proc.wait(timeout=15)


def evidence(log):
    lines = [s for s in log.splitlines() if any(k in s for k in (
        "using device CUDA0", "offloaded ", "CUDA0 model buffer size", "CUDA0 KV buffer size"))]
    text = "\n".join(lines)
    if ("offloaded 29/29 layers to GPU" not in text or "using device CUDA0" not in text
            or not all(re.search(rf"CUDA0 {k} buffer size = +[1-9][0-9.]* MiB", text)
                       for k in ("model", "KV"))):
        raise ValueError("Could not verify CUDA placement")
    return lines


def record(case, response):
    r = response
    if r["truncated"] or r["timings"]["cache_n"] or r["stop_type"] not in ("eos", "limit"):
        raise ValueError(f"Invalid context or termination, {case['id']}")
    config = r["generation_settings"]
    for key in SETTINGS.keys() - {"cache_prompt", "return_tokens"}:
        if config[key] != SETTINGS[key]:
            raise ValueError(f"Unexpected generation setting {key}={config[key]}")
    tokens = r["tokens"]
    probs = r["completion_probabilities"]
    # The server can buffer partial UTF-8 sequences. In that case there are
    # fewer probability entries than raw tokens. Keep the two streams separate.
    reported = [p["id"] for p in probs]
    remaining = iter(tokens)
    if not tokens or not reported or not all(t in remaining for t in reported):
        raise ValueError("Probability IDs are not a subsequence of generated tokens")
    return {"id": case["id"], "content": r["content"], "stop": r["stop_type"],
            "prompt_n": r["timings"]["prompt_n"], "tokens": tokens, "reported": reported,
            "candidates": [p["top_logprobs"] for p in probs]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, nargs="?", default=RUNS / "a5/quality")
    out = parser.parse_args().folder
    out.mkdir(exist_ok=True, parents=True)
    cases = dataset()
    models = read_json(BASE / "models.json")
    for kind in KINDS:
        model = models[kind]
        if digest(BASE / model["name"]) != model["sha256"]:
            raise ValueError(f"Wrong {kind} weights")
        if kind != "F16" and model["parent_sha256"] != models["F16"]["sha256"]:
            raise ValueError("Source weights differ")
    files = [SERVER, *sorted(BIN.glob("*.dll"))]
    plan = dict(release=RELEASE, upstream=UPSTREAM, flags=FLAGS, settings=SETTINGS,
                models=models, files={f.name: digest(f) for f in files},
                runner_sha256=digest(Path(__file__)), rounds=["forward", "reverse"])
    for name, obj in (("cases.json", cases), ("plan.json", plan)):
        path = out / name
        if path.exists() and read_json(path) != obj:
            raise ValueError("Use a new output directory for a changed experiment")
        save(path, obj)
    for kind in KINDS:
        target = out / (kind + ".jsonl")
        if target.exists():
            print("Already measured", kind, flush=True)
            continue
        log = out / (kind + ".log")
        tmp = target.with_suffix(".partial")
        start = datetime.now(timezone.utc).isoformat()
        with server(models[kind]["name"], log) as port, tmp.open("wb") as stream:
            for order in [cases, cases[::-1]]:
                for i, case in enumerate(order, 1):
                    row = record(case, query(port, case["prompt"]))
                    stream.write((json.dumps(row, ensure_ascii=False, separators=(",", ":")) + "\n").encode())
                    if i % 20 == 0:
                        print(kind, case["id"], i, flush=True)
        lines = evidence(log.read_text(encoding="utf8", errors="replace"))
        save(out / f"{kind}.device.json", dict(start=start, evidence=lines))
        tmp.rename(target)


if __name__ == "__main__":
    main()
