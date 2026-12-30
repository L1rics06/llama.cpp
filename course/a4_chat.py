"""One non-thinking Qwen3 turn on CUDA0 with the A1 template and A2 weights."""

import argparse
import re
import subprocess
import sys

from a1 import format_prompt
from a2_fetch import BASE
from a3_run import KINDS
from a4_setup import BIN


EXE = BIN / "llama-completion.exe"


def answer(question, kind, limit):
    prompt = format_prompt(question).decode()
    model = f"Qwen3-1.7B-{kind}.gguf"
    args = [EXE, "-m", model, "-dev", "CUDA0", "-ngl", "99", "-c", "2048", "-n", str(limit),
            "--no-conversation", "--no-display-prompt", "--no-escape", "--simple-io",
            "--temp", "0", "--fit", "off", "--verbose", "-p", prompt]
    result = subprocess.run(args, cwd=BASE, capture_output=True, timeout=120)
    log = result.stderr.decode(errors="replace")
    if result.returncode:
        raise RuntimeError(log[-1200:])
    if not ("offloaded 29/29 layers to GPU" in log and
            all(re.search(rf"CUDA0 {k} buffer size = +[1-9][0-9.]* MiB", log)
                for k in ("model", "KV"))):
        raise RuntimeError("Full CUDA offload could not be verified")
    text = result.stdout.decode(errors="replace").strip().removesuffix(" [end of text]").rstrip()
    return text, log


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("question", nargs="?")
    parser.add_argument("--model", choices=KINDS, default="Q4_K_M")
    parser.add_argument("-n", type=int, default=128)
    parser.add_argument("--stats", action="store_true")
    args = parser.parse_args()
    if not EXE.exists():
        parser.error("Run python course/a4_setup.py first")
    if not 1 <= args.n <= 256:
        parser.error("Choose a token limit between 1 and 256")
    question = args.question if args.question is not None else input("单轮提问 > ")
    try:
        text, log = answer(question, args.model, args.n)
    except (ValueError, RuntimeError) as error:
        parser.error(str(error))
    print(text)
    if args.stats:
        for line in log.splitlines():
            if any(k in line for k in ("offloaded ", "CUDA0 model buffer", "CUDA0 KV buffer",
                                       "load time =", "eval time =")):
                print(line, file=sys.stderr)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf8")
    main()
