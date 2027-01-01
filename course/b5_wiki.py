"""Run the same WikiText-2 slice through the verified B5 binaries."""
from concurrent.futures import ThreadPoolExecutor
import json
import re
import struct
import subprocess
import urllib.request
import zipfile

from b5_verify import DIRS, LOCAL, BASE, digest

REV = "927b3642933080f1b0e811e2f916e14c292992f9"
URL = f"https://huggingface.co/datasets/ggml-org/ci/resolve/{REV}/wikitext-2-raw-v1.zip"
SHA = "ef7edb566e3e2b2d31b29c1fdb0c89a4cc683597484c3dc2517919c615435a11"
OUT = LOCAL / "runs/b5-wiki"


def check_kld(path):
    # Read the little-endian header written by llama-perplexity on Windows x64.
    with path.open("rb") as stream:
        magic, ctx, vocab, chunks = struct.unpack("<8siii", stream.read(20))
    if (magic, ctx, chunks) != (b"_logits_", 1024, 2) or vocab <= 0:
        raise ValueError("Invalid logits header")
    scored = chunks * (ctx - ctx // 2 - 1)
    width = 2 * ((vocab + 1) // 2) + 4
    if path.stat().st_size != 20 + 4 * chunks * ctx + 2 * width * scored:
        raise ValueError("Incomplete logits file")
    return scored, vocab


def main():
    OUT.mkdir(exist_ok=True, parents=True)
    plan = json.loads((LOCAL / "runs/b5-final/plan.json").read_bytes())
    model = BASE / plan["model"]
    if plan["binaries"]["base"]["ggml-cpu.dll"] == plan["binaries"]["patch"]["ggml-cpu.dll"]:
        raise ValueError("Baseline and candidate CPU libraries must differ")
    if digest(model) != plan["sha256"]:
        raise ValueError("Unexpected model")
    archive = LOCAL / "wikitext-2-raw-v1.zip"
    if not archive.exists():
        urllib.request.urlretrieve(URL, archive)
    if digest(archive) != SHA:
        raise ValueError("Dataset SHA-256 mismatch")
    test = OUT / "wiki.test.raw"
    with zipfile.ZipFile(archive) as z:
        test.write_bytes(z.read("wikitext-2-raw/wiki.test.raw"))
    args = ["-m", model.name, "-ngl", "0", "-t", "1", "-tb", "1", "-c", "1024",
            "-b", "512", "-ub", "1", "--chunks", "2"]

    def run(key):
        folder = DIRS[key]
        for name, sha in plan["binaries"][key].items():
            if digest(folder / name) != sha:
                raise ValueError(f"Mismatch for {key} {name}")
        logits = OUT / f"{key}.kld"
        cmd = [folder / "llama-perplexity.exe", *args, "-f", test, "--kl-divergence-base", logits]
        log = OUT / f"{key}.log"
        with log.open("wb") as f:
            subprocess.run(cmd, cwd=BASE, stdout=f, stderr=subprocess.STDOUT, check=True)
        text = log.read_text(encoding="utf8").replace(str(OUT), "<run>")
        log.write_text("\n".join(s.rstrip() for s in text.splitlines()).rstrip()+"\n", encoding="utf8")
        ppl = re.search(r"Final estimate: PPL = ([.0-9]+) \+/- ([.0-9]+)", text)
        if not ppl or "2 chunks, n_ctx=1024" not in text or "AVX_VNNI = 1" not in text:
            raise RuntimeError(text[-800:])
        scored, vocab = check_kld(logits)
        return dict(ppl=float(ppl[1]), uncertainty=float(ppl[2]), scored=scored, vocab=vocab, kld_sha256=digest(logits),
                    kld_bytes=logits.stat().st_size, backend=plan["binaries"][key]["ggml-cpu.dll"])

    with ThreadPoolExecutor(2) as pool:
        results = dict(zip(DIRS, pool.map(run, DIRS)))
    report = dict(dataset=URL, zip_sha256=SHA, test_sha256=digest(test), model_sha256=plan["sha256"],
                  arguments=args, results=results)
    (OUT / "wiki.json").write_text(json.dumps(report, indent=2)+"\n", encoding="utf8")
    print(results)
    if results["base"]["ppl"] != results["patch"]["ppl"]:
        raise ValueError("Perplexity differs, inspect before reporting")
    if results["base"]["kld_sha256"] != results["patch"]["kld_sha256"]:
        raise ValueError("Compressed predictions differ, inspect before reporting")


if __name__ == "__main__":
    main()
