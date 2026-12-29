"""Run the local Qwen3-1.7B classroom demo. No network access during inference."""

import argparse
import hashlib
from pathlib import Path
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[1]
BIN = ROOT / "build-course-cpu/bin/Release"
MODEL = ROOT.parent / "local/models/Qwen3-1.7B-Q8_0.gguf"
SHA256 = "061b54daade076b5d3362dac252678d17da8c68f07560be70818cace6590cb1a"
REVISION = "dc80e1956e7551cd4aa5309c914e767b69188639"
URL = f"https://modelscope.cn/models/Qwen/Qwen3-1.7B-GGUF/resolve/{REVISION}/{MODEL.name}"


def fetch():
    MODEL.parent.mkdir(parents=True, exist_ok=True)
    path = MODEL if MODEL.exists() else MODEL.with_suffix(".gguf.part")
    if path != MODEL:
        subprocess.run(["curl.exe", "-fL", "--retry", "3", "-C", "-", "-o", path, URL], check=True)
    with path.open("rb") as stream:
        digest = hashlib.file_digest(stream, "sha256").hexdigest()
    if digest != SHA256:
        raise SystemExit(f"SHA-256 mismatch: {path} ({digest})")
    if path != MODEL:
        path.rename(MODEL)
    print("SHA-256 OK", digest)


def format_prompt(question):
    # Single user turn, enable_thinking=false, as in the GGUF's Jinja template.
    if not question.strip() or "<|" in question:
        raise ValueError("请输入普通文本，不能包含特殊标记。")
    return (f"<|im_start|>user\n{question}<|im_end|>\n"
            "<|im_start|>assistant\n<think>\n\n</think>\n\n").encode()


def trace_tokens(log, answer):
    offset = 0
    for line in log.splitlines():
        if line.startswith("INPUT "):
            print("完整输入 ID（含模板）", line[6:])
        elif line.startswith("STEP "):
            _, step, token, probability = line.split()
            print(f"{int(step):3}  ID {int(token):6}  p={probability}", end="  ")
        elif line.startswith("BYTES "):
            size = int(line.split()[1])
            piece = answer[offset:offset + size]
            print(repr(piece.decode("utf-8", errors="backslashreplace")))
            offset += size
        elif line == "LIMIT":
            print("达到生成上限")
    if offset != len(answer):
        raise ValueError("Token byte count mismatch")
    if "LIMIT" in log.splitlines():
        return
    print("[生成结束]")


def run(question, limit, trace, model=MODEL):
    result = subprocess.run([BIN / "qwen-step.exe", model, str(limit)],
                            input=format_prompt(question), capture_output=True)
    log = result.stderr.decode("utf-8", errors="replace")
    if result.returncode:
        raise SystemExit(log[-1500:] or "本地推理失败，请检查模型与构建。")
    if trace:
        trace_tokens(log, result.stdout)
    print(result.stdout.decode("utf-8", errors="replace"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("question", nargs="?")
    parser.add_argument("--model", type=Path, default=MODEL, help="Local Qwen3 GGUF with the same chat template")
    parser.add_argument("--fetch", action="store_true", help="Download if missing and verify SHA-256")
    parser.add_argument("--trace", action="store_true", help="Show token IDs and softmax probabilities")
    parser.add_argument("-n", type=int, default=128, help="Max generated tokens (1-256)")
    args = parser.parse_args()
    if args.fetch:
        if args.model != MODEL:
            parser.error("--fetch only downloads the A1 model")
        fetch()
        if args.question is None:
            return
    if not args.model.is_file():
        parser.error(f"找不到模型 {args.model}")
    if not (BIN / "qwen-step.exe").is_file():
        parser.error("先运行 ./course/build-cpu.ps1")
    if not 1 <= args.n <= 256:
        parser.error("-n 应在 1 到 256 之间")
    question = args.question if args.question is not None else input("单轮提问 > ")
    try:
        run(question, args.n, args.trace, args.model.resolve())
    except ValueError as error:
        parser.error(str(error))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
