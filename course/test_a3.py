import unittest
from pathlib import Path

from a3_report import select_threads, summarize, validate_samples
from a3_run import KINDS, THREADS, check, order


class SweepTest(unittest.TestCase):
    def test_order_includes_native_once(self):
        for default in (14, 12):
            plan = list(order(default))
            self.assertEqual(len(plan), len(set(plan)))
            self.assertEqual(set(plan), {(k, n) for k in KINDS for n in set(THREADS) | {default}})
            self.assertTrue(all(n == default for _, n in plan[:3]))

    def test_sample_times(self):
        row = dict(n_prompt=0, n_gen=128, samples_ns=[2_000_000_000] * 5,
                   samples_ts=[64] * 5, avg_ts=64, stddev_ts=0)
        validate_samples(row)
        for key, bad in [("avg_ts", 32), ("stddev_ts", 1), ("samples_ns", [0] * 5),
                         ("samples_ts", [64] * 4), ("samples_ts", [64, 60, 64, 64, 64])]:
            with self.assertRaises(ValueError):
                validate_samples(dict(row, **{key: bad}))

    def test_select_by_generation_and_prefer_default_on_tie(self):
        rows = [dict(model="F16", phase=phase, threads=n, mean_tps=rate)
                for phase, n, rate in [("pp512", 20, 90), ("tg128", 6, 10), ("tg128", 14, 10)]]
        self.assertEqual(select_threads(rows, "F16", 14)["threads"], 14)
        rows[1]["mean_tps"] = 12
        self.assertEqual(select_threads(rows, "F16", 14)["threads"], 6)

    def test_reject_other_backend_or_thread_count(self):
        config = dict(model_filename="test.gguf", model_n_params=1720574976, n_threads=6,
                      n_gpu_layers=0, n_depth=0, backends="CPU", samples_ts=[2] * 5)
        rows = [dict(config, n_prompt=512, n_gen=0), dict(config, n_prompt=0, n_gen=128)]
        check(rows, Path("test.gguf"), 6)
        with self.assertRaises(ValueError):
            check(rows, Path("test.gguf"), 14)
        rows[0]["backends"] = "CUDA"
        with self.assertRaises(ValueError):
            check(rows, Path("test.gguf"), 6)

    def test_summary_baselines(self):
        rows = {(k, n, phase): dict(avg_ts=n * (2 if k == "Q8_0" else 1),
                                    stddev_ts=1, model_size=1000000000)
                for k, n in order(14) for phase in ("pp512", "tg128")}
        table = list(summarize(14, rows))
        self.assertEqual(len(table), 42)
        for p in table:
            if p["model"] == "Q8_0" and p["threads"] == 14:
                self.assertEqual(p["speedup_vs_1t"], 14)
                self.assertEqual(p["speedup_vs_default"], 1)
                self.assertEqual(p["speedup_vs_f16"], 2)
                self.assertEqual(p["weight_GB_per_s_est"], 28 if p["phase"] == "tg128" else "")
