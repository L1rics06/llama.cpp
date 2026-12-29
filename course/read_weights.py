"""Read the first Q8_0 block of a token's embedding from the pinned A1 file."""

import argparse
from collections import Counter
import struct
import sys

from a1 import MODEL, ROOT

sys.path.insert(0, str(ROOT / "gguf-py"))
from gguf import GGUFReader


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("token", type=int, nargs="?", default=68990)
    args = parser.parse_args()
    reader = GGUFReader(MODEL)
    print("file bytes:", MODEL.stat().st_size)
    print("parameter count:", sum(int(t.n_elements) for t in reader.tensors))
    print("tensor bytes:", sum(int(t.n_bytes) for t in reader.tensors))
    print("tensor types:", dict(Counter(t.tensor_type.name for t in reader.tensors)))
    for key in ("GGUF.version", "general.architecture", "qwen3.block_count",
                "qwen3.embedding_length", "qwen3.attention.head_count"):
        print(key, reader.fields[key].contents())

    table = next(t for t in reader.tensors if t.name == "token_embd.weight")
    width, rows = map(int, table.shape)
    print(f"embedding: {rows} rows x {width} values")
    if table.tensor_type.name != "Q8_0" or width % 32:
        parser.error("Expected a Q8_0 embedding table")
    if not 0 <= args.token < rows:
        parser.error("Token ID out of range")

    block = struct.Struct("<e32b")  # one FP16 scale followed by 32 signed bytes
    row_bytes = (width // 32) * block.size
    with MODEL.open("rb") as stream:
        stream.seek(int(table.data_offset) + args.token * row_bytes)
        scale, *values = block.unpack(stream.read(block.size))
    print(f"ID {args.token}, first block: scale={scale}, row bytes={row_bytes}")
    print("first 8 integers:", values[:8])
    print("first 8 decoded weights:", [round(scale * v, 8) for v in values[:8]])


if __name__ == "__main__":
    main()
