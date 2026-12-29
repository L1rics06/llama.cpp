"""Make two sibling quantizations of one FP16 GGUF. Inputs are never overwritten."""

import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

from a2_fetch import BASE, FILES, HERE, SOURCE, digest

ROOT = HERE.parent
LOGS = BASE.parents[1] / "a2"
QUANT = ROOT / "build-course-cpu/bin/Release/llama-quantize.exe"
MODELS = {kind: BASE / f"Qwen3-1.7B-{kind}.gguf" for kind in ("F16", "Q8_0", "Q4_K_M")}


def tensor_digest(file, name):
    with file.open("rb") as stream:
        header = json.loads(stream.read(int.from_bytes(stream.read(8), "little")))
        tensor = header[name]
        start, end = tensor["data_offsets"]
        stream.seek(start, 1)
        sha = hashlib.sha256()
        remaining = end - start
        while remaining:
            chunk = stream.read(min(remaining, 2**20))
            if not chunk:
                raise ValueError("Truncated tensor")
            sha.update(chunk)
            remaining -= len(chunk)
        return tensor["dtype"], tensor["shape"], sha.hexdigest()


def prepare_source(folder):
    # This exact release stores the same tied weights twice, once in each shard.
    config = json.loads((SOURCE / "config.json").read_bytes())
    index = json.loads((SOURCE / "model.safetensors.index.json").read_bytes())["weight_map"]
    first = SOURCE / index["model.embed_tokens.weight"]
    last = SOURCE / index["lm_head.weight"]
    if not config["tie_word_embeddings"] or [k for k in index if index[k] == last.name] != ["lm_head.weight"]:
        raise ValueError("Unexpected model layout")
    embedding = tensor_digest(first, "model.embed_tokens.weight")
    if embedding != tensor_digest(last, "lm_head.weight"):
        raise ValueError("Output and embedding weights differ")
    print("Verified shared input/output tensor:", embedding, flush=True)
    os.link(first, folder / "model.safetensors")
    for name in ("config.json", "generation_config.json", "tokenizer.json", "tokenizer_config.json"):
        os.link(SOURCE / name, folder / name)


def build(kind, command):
    target = MODELS[kind]
    part = target.with_suffix(".part.gguf")
    log = LOGS / f"{kind}.log"
    print(f"Building {kind}. Log: {log}", flush=True)
    with log.open("wb") as out:
        subprocess.run(command(part), stdout=out, stderr=subprocess.STDOUT, check=True)
    if not part.is_file() or part.stat().st_size < 100_000_000:
        raise ValueError(f"Unexpected model file: {part}")
    part.rename(target)
    record = {"name": target.name, "bytes": target.stat().st_size, "sha256": digest(target)}
    print(record, flush=True)
    return record


def main():
    LOGS.mkdir(exist_ok=True)
    os.environ["HF_HUB_OFFLINE"] = "1"
    os.environ["PYTHONPATH"] = os.pathsep.join([str(LOGS / "deps"), os.environ.get("PYTHONPATH", "")])
    if not QUANT.exists():
        raise SystemExit("Run course/build-cpu.ps1 first")
    for name, (_, size, sha) in FILES.items():
        src = SOURCE / name
        if not src.exists() or src.stat().st_size != size or digest(src) != sha:
            raise SystemExit(f"Verify {name} using course/a2_fetch.py")
    manifest = BASE / "models.json"
    records = json.loads(manifest.read_bytes()) if manifest.exists() else {}
    for kind, target in MODELS.items():
        if target.exists():
            if kind not in records or digest(target) != records[kind]["sha256"]:
                raise ValueError(f"Unverified existing output: {target}")
            continue
        if kind == "F16":
            with tempfile.TemporaryDirectory(dir=BASE) as tmp:
                prepare_source(Path(tmp))
                record = build(kind, lambda out: [sys.executable, "-X", "utf8", ROOT / "convert_hf_to_gguf.py",
                    tmp, "--outtype", "f16", "--model-name", "Qwen3 1.7B", "--outfile", out])
        else:
            record = build(kind, lambda out: [QUANT, MODELS["F16"], out, kind, "6"])
            record["parent_sha256"] = records["F16"]["sha256"]
        records[kind] = record
        manifest.write_text(json.dumps(records, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
