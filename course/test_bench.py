import unittest

from pathlib import Path

from bench import check_rows, command


class CommandTest(unittest.TestCase):
    def test_native_default(self):
        self.assertNotIn("-t", command(Path("model.gguf"), None, 5))

    def test_override_threads(self):
        cmd = command(Path("model.gguf"), 6, 5)
        self.assertEqual(cmd[cmd.index("-t") + 1], "6")


class ResultTest(unittest.TestCase):
    def setUp(self):
        self.rows = [
            {"n_prompt": 512, "n_gen": 0, "samples_ts": [2, 3]},
            {"n_prompt": 0, "n_gen": 128, "samples_ts": [1, 1]},
        ]

    def test_independent_phases(self):
        check_rows(self.rows, 2)

    def test_reject_combined(self):
        self.rows[1]["n_prompt"] = 512
        with self.assertRaises(ValueError):
            check_rows(self.rows, 2)

    def test_reject_partial(self):
        with self.assertRaises(ValueError):
            check_rows(self.rows, 5)

    def test_reject_invalid_rate(self):
        self.rows[0]["samples_ts"][1] = 0
        with self.assertRaises(ValueError):
            check_rows(self.rows, 2)
