import unittest

import numpy as np

import b3_run as exp
import b_simd as b


class DesignTest(unittest.TestCase):
    def test_balanced_orders(self):
        for n in (6, 8):
            orders = [exp.order(n, j) for j in range(n)]
            for pos in range(n):
                self.assertEqual(sorted(row[pos] for row in orders), list(range(n)))
            neighbors = [(a, b) for row in orders for a, b in zip(row, row[1:])]
            self.assertEqual(len(set(neighbors)), n*(n-1))

    def test_code_range(self):
        w, x = b.synthetic((4, 1), 42), b.synthetic((1,), 1)
        w["q"][0, 0, 0] = -128
        with self.assertRaises(ValueError):
            exp.verify(None, (), w, x)


@unittest.skipUnless((exp.BUILD / "b3.dll").exists(), "Build B3 with b3_run.py first")
class CallbackTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.run_fn, available = exp.library()
        cls.names = exp.ALL if "vnni4" in available else exp.NAMES[:6] + ("lut4", "swap4")

    def test_integer_dot(self):
        w = b.synthetic((4096, 1), 77)
        w["scale"] = 1
        w["q"][0] = -127
        w["q"][1] = 127
        w["q"][2] = 0
        w["q"][3] = [-127, 127] * 16
        x = b.synthetic((1,), 3)
        x["scale"] = 1
        for value in (None, -127, 127, 0):
            if value is not None:
                x["q"] = value
            expected = (w["q"].astype(np.int64) * x["q"]).sum(axis=(1, 2))
            for name in self.names:
                y = np.full(len(w), np.nan, np.float32)
                self.assertTrue(self.run_fn(exp.ALL.index(name), *b.arguments(w, x, y), 1))
                np.testing.assert_array_equal(y, expected, err_msg=name)

    def test_tails(self):
        for n in range(1, 10):
            w, x = b.synthetic((n, 13), 70+n), b.synthetic((13,), 7)
            outputs, _ = exp.verify(self.run_fn, self.names, w, x)
            for name, y in zip(self.names, outputs):
                if name != "b2":
                    np.testing.assert_array_equal(y, outputs[0], err_msg=name)

    def test_fallback(self):
        w, x = b.synthetic((7, 5), 9), b.synthetic((5,), 1)
        x["q"][3, 19] = -128
        expected = np.zeros(7, np.float32)
        self.assertTrue(self.run_fn(2, *b.arguments(w, x, expected), 1))
        for name in self.names:
            if name not in ("msvc", "clang", "b2", "abi", "up_vnni"):
                y = np.empty_like(expected)
                self.assertTrue(self.run_fn(exp.ALL.index(name), *b.arguments(w, x, y), 1))
                np.testing.assert_array_equal(y, expected, err_msg=name)
