import json
from pathlib import Path
import tempfile
import unittest

from b4_report import summarize
from b4_run import MODES


class ReportTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = Path(folder.name)
        self.write("plan.json", dict(model="q.gguf", modes=MODES))
        self.checks = [dict(mode=m, steps=[1, 2], output_sha256="same", eligible=5,
                            checked=4 if i else 0, fallback=1 if i else 5)
                       for i, m in enumerate(MODES)]
        self.write("checks.json", self.checks)
        for t, workloads in [(14, [(512, 0), (0, 128)]), (1, [(0, 32)])]:
            for i, mode in enumerate((*MODES, *reversed(MODES)), 1):
                rate = 10 if mode == "off" else 20
                self.write(f"t{t}-{i}-{mode}.json", [
                    dict(n_prompt=p, n_gen=n, n_threads=t, model_filename="q.gguf",
                         n_gpu_layers=0, backends="CPU", n_depth=0,
                         samples_ns=[(p+n)*1000000000//rate]*2, samples_ts=[rate]*2)
                    for p, n in workloads])

    def write(self, name, obj):
        (self.path / name).write_text(json.dumps(obj), encoding="utf8")

    def test_gain(self):
        rows = summarize(self.path)
        self.assertEqual(len(rows), 9)
        for item in rows:
            self.assertEqual(item["samples"], 4)
            self.assertEqual(item["gain_pct"], 0 if item["mode"] == "off" else 100)

    def test_no_hits(self):
        self.checks[1].update(checked=0, fallback=5)
        self.write("checks.json", self.checks)
        with self.assertRaises(ValueError):
            summarize(self.path)

    def test_token_mismatch(self):
        self.checks[2]["steps"][1] = 3
        self.write("checks.json", self.checks)
        with self.assertRaises(ValueError):
            summarize(self.path)

    def test_bad_duration(self):
        target = "t14-2-avx2.json"
        data = json.loads((self.path / target).read_bytes())
        data[0]["samples_ns"][0] *= 2
        self.write(target, data)
        with self.assertRaises(ValueError):
            summarize(self.path)
