"""Fetch the pinned Qwen3-1.7B source files and validate each file before use."""

import hashlib
import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import subprocess

HERE = Path(__file__).resolve().parent
BASE = HERE.parents[1] / "local/models/a2"
SOURCE = BASE / "source"
FILES = json.loads((HERE / "a2-source.json").read_bytes())


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def fetch(name):
    revision, size, sha = FILES[name]
    url = f"https://modelscope.cn/models/Qwen/Qwen3-1.7B/resolve/{revision}/{name}"
    final = SOURCE / name
    path = final if final.exists() else SOURCE / (name + ".part")
    if path != final:
        for attempt in range(4):
            if path.exists() and path.stat().st_size >= size:
                break
            result = subprocess.run(["curl.exe", "-fsSL", "--connect-timeout", "20", "--retry", "2",
                                     "--speed-time", "60", "--speed-limit", "1024", "-C", "-",
                                     "-o", path, url])
            if result.returncode and attempt == 3:
                result.check_returncode()
    if path.stat().st_size != size or digest(path) != sha:
        raise ValueError(f"Check failed: {path}")
    if path != final:
        path.rename(final)
    print(f"Verified {name}", flush=True)


if __name__ == "__main__":
    SOURCE.mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(max_workers=4) as pool:
        list(pool.map(fetch, sorted(FILES, key=lambda key: -FILES[key][1])))
