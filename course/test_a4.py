import unittest

from a2_fetch import BASE
from a4_chat import EXE, answer
from a4_report import summarize
from a4_run import KINDS, ORDER, command, placement


def example(device):
    gpu = device == "CUDA0"
    lines = [f"layer {i:3} assigned to device {device}" for i in range(29)]
    lines.append(f"offloaded {29 if gpu else 0}/29 layers to GPU")
    if gpu:
        lines.append("CUDA0 model buffer size =  1050.43 MiB")
    for _ in range(2):
        lines.append(f"{device} KV buffer size =   28.00 MiB")
        lines.append(f"{device} compute buffer size =   75.22 MiB")
    return "\n".join(lines)


class A4Test(unittest.TestCase):
    @unittest.skipUnless(EXE.exists() and (BASE / "Qwen3-1.7B-Q4_K_M.gguf").exists(),
                         "Requires A2 weights and A4 runtime with CUDA0")
    def test_cuda_turn(self):
        text, log = answer("一个字节有几位？请用一句话回答。", "Q4_K_M", 32)
        self.assertTrue(text)
        self.assertNotIn("[end of text]", text)
        self.assertIn("CUDA0 model buffer", log)

    def test_matched_commands(self):
        self.assertEqual(set(ORDER), {(k, d) for k in KINDS for d in ("CPU", "CUDA0")})
        cpu = command("m.gguf", "CPU")
        gpu = command("m.gguf", "CUDA0")
        self.assertEqual(cpu[3:7], ["-dev", "none", "-ngl", "0"])
        self.assertEqual(gpu[3:7], ["-dev", "CUDA0", "-ngl", "99"])
        self.assertEqual(cpu[7:], gpu[7:])

    def test_actual_placement(self):
        for device in ("CPU", "CUDA0"):
            placement(example(device), device)
        with self.assertRaises(ValueError):
            placement(example("CPU"), "CUDA0")
        with self.assertRaises(ValueError):
            placement(example("CUDA0"), "CPU")

    def test_mixed_or_missing_allocation(self):
        log = example("CUDA0")
        for before, after in [("29/29", "28/29"), ("CUDA0 KV", "CPU KV"),
                              ("device CUDA0", "device CPU"), ("CUDA0 model", "CPU model"),
                              ("CUDA0 compute", "CUDA0 other"), ("layer  27", "layer  28")]:
            with self.subTest(before=before), self.assertRaises(ValueError):
                placement(log.replace(before, after, 1), "CUDA0")

    def test_ratio_uses_both_rounds(self):
        groups = {(kind, phase, device): [[2] * 5, [4 if device == "CPU" else 10] * 5]
                  for kind, device in ORDER for phase in ("pp512", "tg128")}
        rows = list(summarize(groups))
        self.assertEqual(len(rows), 6)
        for row in rows:
            self.assertEqual(row["gpu_over_cpu"], 2)
            self.assertAlmostEqual(row["cpu_sd"], (10 / 9) ** .5, places=6)
