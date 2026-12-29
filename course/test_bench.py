import unittest

from bench import check_rows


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
