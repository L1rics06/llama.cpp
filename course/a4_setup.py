"""Install the pinned Windows x64 CUDA runtime and llama.cpp under ../local."""

import subprocess
import zipfile

from a2_fetch import digest
from bench import ROOT


RELEASE = "b13792"
UPSTREAM = "4ce0974e706b419540b3b3e94d08210963761654"
URL = f"https://github.com/ggml-org/llama.cpp/releases/download/{RELEASE}"
HOME = ROOT.parent / "local/cuda" / RELEASE
BIN = HOME / "bin"
BENCH = BIN / "llama-bench.exe"
PACKAGES = {
    "llama-b13792-bin-win-cuda-13.5-x64.zip":
        "661023c6f6c5c148b462c961d97730256be3cc2d25e673701ce02aad33fe634e",
    "cudart-llama-bin-win-cuda-13.5-x64.zip":
        "c2bf4cc202bfbaaa7a0b75f5082457c3811326947bb216059b72839d844e9cba",
}


def install():
    HOME.mkdir(exist_ok=True, parents=True)
    for name, sha in PACKAGES.items():
        path = HOME / name
        if not path.exists():
            part = path.with_suffix(".zip.part")
            subprocess.run(["curl.exe", "-fL", "--retry", "3", "--connect-timeout", "20",
                            "-C", "-", "-o", part, f"{URL}/{name}"], check=True)
            if digest(part) != sha:
                raise ValueError(f"Invalid download: {part}")
            part.rename(path)
        elif digest(path) != sha:
            raise ValueError(f"Invalid cached file: {path}")
        print(f"Verified {name}", flush=True)
        with zipfile.ZipFile(path) as archive:
            archive.extractall(BIN)
    result = subprocess.run([BENCH, "--list-devices"], cwd=BIN, capture_output=True, check=True)
    devices = (result.stdout + result.stderr).decode(errors="replace")
    print(devices)
    if "CUDA0:" not in devices:
        raise RuntimeError("CUDA0 unavailable. Check nvidia-smi and the Windows x64 driver.")


if __name__ == "__main__":
    install()
