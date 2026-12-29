"""Run one local CPU configuration. Keep original measurements outside Git."""

import argparse
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
import subprocess


ROOT = Path(__file__).resolve().parents[1]
BENCH = ROOT / "build-course-cpu/bin/Release/llama-bench.exe"
RUNS = ROOT.parent / "local/runs"


def check_rows(rows, repeats):
    if len(rows) != 2 or {(r["n_prompt"], r["n_gen"]) for r in rows} != {(512, 0), (0, 128)}:
        raise ValueError("Expected separate pp512 and tg128 measurements")
    for row in rows:
        if len(row["samples_ts"]) != repeats or not all(t > 0 for t in row["samples_ts"]):
            raise ValueError("Missing or invalid throughput samples")


def command(model, threads, repeats):
    cmd = [str(BENCH), "-m", model.name, "-ngl", "0"]
    if threads is not None:
        cmd.extend(["-t", str(threads)])
    return [*cmd, "-p", "512", "-n", "128", "-r", str(repeats), "-o", "json"]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("model", type=Path, help="Local GGUF file")
    parser.add_argument("--threads", type=int, help="Omit to measure llama-bench's own default")
    parser.add_argument("--repeats", type=int, default=5)
    parser.add_argument("--dry-run", action="store_true", help="Print the command without reading files")
    args = parser.parse_args()
    if args.repeats < 1 or (args.threads is not None and args.threads < 1):
        parser.error("Threads and repeats must be positive")
    model = args.model.resolve()
    cmd = command(model, args.threads, args.repeats)
    print("Working directory:", model.parent)
    print(subprocess.list2cmdline(cmd))
    if args.dry_run:
        return
    if not BENCH.is_file():
        parser.error("Run course/build-cpu.ps1 first")
    if not model.is_file() or model.suffix.lower() != ".gguf":
        parser.error("Provide a local GGUF file")

    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    folder = RUNS / stamp
    folder.mkdir(parents=True)
    with model.open("rb") as stream:
        digest = hashlib.file_digest(stream, "sha256").hexdigest()
    metadata = {
        "command": ["llama-bench", *cmd[1:]],
        "model_sha256": digest,
        "git_head": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip(),
        "git_dirty": bool(subprocess.check_output(["git", "status", "--porcelain"], cwd=ROOT)),
    }
    (folder / "run.json").write_text(json.dumps(metadata, indent=2), encoding="utf-8")
    raw = folder / "bench.json"
    print("Output:", folder, flush=True)
    with raw.open("wb") as out, (folder / "stderr.log").open("wb") as err:
        subprocess.run(cmd, cwd=model.parent, stdout=out, stderr=err, check=True)
    rows = json.loads(raw.read_bytes())
    check_rows(rows, args.repeats)
    for row in rows:
        label = "pp512" if row["n_prompt"] else "tg128"
        print(f"{label}: {row['avg_ts']:.2f} tokens/s ({row['n_threads']} threads)")


if __name__ == "__main__":
    main()
