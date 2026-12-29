"""Trace one shared matrix in three GGUF files. Compare with the upstream decoder."""

from collections import Counter
import json
import struct
import sys

import numpy as np
from a2_build import BASE, LOGS, MODELS, ROOT
from a2_fetch import digest

sys.path.insert(0, str(ROOT / "gguf-py"))
import gguf

MATRIX = "blk.0.attn_q.weight"


def encode_q8(values):
    # Mirror C roundf (ties away from zero). Store the scale as FP16 only after fitting.
    values = np.asarray(values, dtype=np.float32)
    step = np.max(np.abs(values)) / np.float32(127)
    scaled = values * (np.float32(1) / step) if step else np.zeros_like(values)
    absolute = np.abs(scaled)
    base = np.floor(absolute)
    codes = np.sign(scaled) * (base + (absolute - base >= 0.5))
    return float(np.float16(step)), codes.astype(np.int8)


def unpack_q4_first_pair(raw):
    # Only groups 0 and 1 of one 256-weight Q4_K block. Groups 4-7 use a different layout.
    d, dmin = struct.unpack_from("<ee", raw)
    packed = np.frombuffer(raw, dtype=np.uint8, count=32, offset=16)
    for group, codes in enumerate((packed & 15, packed >> 4)):
        step = d * (raw[4 + group] & 63)
        offset = dmin * (raw[8 + group] & 63)
        yield step, offset, codes


def read_model(kind, path, manifest):
    if digest(path) != manifest[kind]["sha256"]:
        raise ValueError(f"Hash mismatch: {path.name}")
    reader = gguf.GGUFReader(path)
    # The writer may omit trailing singleton dimensions from a GGML tensor.
    table = {t.name: tuple(map(int, t.shape)) + (1,) * (4 - len(t.shape)) for t in reader.tensors}
    t = next(t for t in reader.tensors if t.name == MATRIX)
    stats = {
        "bytes": path.stat().st_size,
        "tensors": dict(Counter(e.tensor_type.name for e in reader.tensors)),
        "parameters": sum(int(e.n_elements) for e in reader.tensors),
        "matrix_type": t.tensor_type.name,
    }
    print(kind, stats, flush=True)
    raw = t.data.reshape(-1)[:144].tobytes()
    weights = gguf.dequantize(t.data, t.tensor_type).astype(np.float32).squeeze()
    if weights.ndim != 2:
        raise ValueError("Expected a matrix")
    return stats, raw, weights, table


def main():
    manifest = json.loads((BASE / "models.json").read_bytes())
    report = {"matrix": MATRIX, "models": {}}
    for kind, path in MODELS.items():
        stats, raw, weights, table = read_model(kind, path, manifest)
        report["models"][kind] = stats
        if kind == "F16":
            x, shapes = weights, table
            report["shape"] = list(x.shape)
            continue
        if table != shapes:
            raise ValueError(f"Different shapes: {list(table.items() - shapes.items())[:5]}")
        if manifest[kind]["parent_sha256"] != manifest["F16"]["sha256"]:
            raise ValueError("Mismatched F16 source")
        diff = weights.astype(np.float64) - x
        stats["matrix_mae"] = float(np.mean(np.abs(diff)))
        stats["matrix_rmse"] = float(np.sqrt(np.mean(diff ** 2)))
        if kind == "Q8_0":
            if stats["matrix_type"] != "Q8_0":
                raise ValueError("Expected Q8_0")
            step8, codes8 = encode_q8(x[0, :32])
            if struct.pack("<e", step8) + codes8.tobytes() != raw[:34]:
                raise ValueError("Q8_0 code or scale mismatch")
            np.testing.assert_array_equal(step8 * codes8.astype(np.float32), weights[0, :32])
            report["q8"] = {"absmax": float(np.max(np.abs(x[0, :32]))), "stored_step": step8}
        else:
            if stats["matrix_type"] != "Q4_K":
                raise ValueError("Expected Q4_K")
            groups = list(unpack_q4_first_pair(raw))
            for i, (step, offset, codes) in enumerate(groups):
                sl = slice(i * 32, i * 32 + 32)
                np.testing.assert_array_equal(codes.astype(np.float32) * step - offset, weights[0, sl])
                if step:
                    recomputed = np.clip(np.rint((x[0, sl] + offset) / step), 0, 15)
                    np.testing.assert_array_equal(recomputed, codes)
            step4, offset4, codes4 = groups[0]
            report["q4"] = {"step": step4, "offset": offset4, "packed_byte": hex(raw[16]),
                            "code_0": int(codes4[0]), "code_32": int(groups[1][2][0])}
    report["first_group"] = [
        {"index": i, "fp16": float(x[0, i]), "code8": int(codes8[i]),
         "decoded8": step8 * int(codes8[i]), "code4": int(codes4[i]),
         "decoded4": step4 * int(codes4[i]) - offset4} for i in range(32)
    ]
    (LOGS / "weights.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(report["q8"], report["q4"])
    for row in report["first_group"][:4]:
        print(row)


if __name__ == "__main__":
    main()
