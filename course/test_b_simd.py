import unittest

import numpy as np

import b_simd as b


class LayoutTest(unittest.TestCase):
    def test_q8_layout(self):
        self.assertEqual(b.BLOCK.itemsize, 34)
        self.assertEqual(b.BLOCK.fields["q"][1], 2)
        w = b.synthetic((8, 64), b.SEED)
        x = b.synthetic((64,), b.SEED)
        with self.assertRaises(ValueError):
            b.arguments(w[:, ::-1], x, np.empty(8, np.float32))
        with self.assertRaises(ValueError):
            b.arguments(w, x, np.empty(7, np.float32))


@unittest.skipUnless(b.LIB.exists(), "Run b_simd.py to build the Windows SIMD kernels")
class KernelTest(unittest.TestCase):
    def test_full_range(self):
        b.test_integer(b.library())

    def test_four_row_tail_and_unequal_scales(self):
        run = b.library()
        for n in range(1, 10):
            w, x = b.synthetic((n, 11), 14), b.synthetic((11,), 32)
            x["scale"][2] = 0
            w["scale"][0, 0] = -0.002
            checks, _ = b.verify(run, w, x)
            self.assertEqual(checks["four_rows"], checks["deferred"])

    def test_reject_unknown_variant(self):
        w = b.synthetic((8, 64), b.SEED)
        x = b.synthetic((64,), b.SEED)
        args = b.arguments(w, x, np.empty(8, np.float32))
        self.assertEqual(b.library()(len(b.NAMES), *args, 1), 0)
