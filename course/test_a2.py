import struct
import unittest

import numpy as np

from a2_inspect import encode_q8, unpack_q4_first_pair


class QuantizationTest(unittest.TestCase):
    def test_q8_zero_block(self):
        step, codes = encode_q8([0] * 32)
        self.assertEqual(step, 0)
        np.testing.assert_array_equal(codes, np.zeros(32))

    def test_q8_halfway_away_from_zero(self):
        step, codes = encode_q8([127, -127, -0.5, 0.5, 0.49])
        self.assertEqual(step, 1)
        self.assertEqual(codes.tolist(), [127, -127, -1, 1, 0])

    def test_q4_nibbles_and_scale_bits(self):
        raw = bytearray(144)
        struct.pack_into("<ee", raw, 0, 0.125, 0.25)
        raw[4:6] = bytes([0xC2, 0x43])
        raw[8:10] = bytes([0x84, 0xC5])
        raw[16] = 0xA3
        lower, upper = unpack_q4_first_pair(raw)
        self.assertEqual(lower[:2], (0.25, 1.0))
        self.assertEqual(upper[:2], (0.375, 1.25))
        self.assertEqual(lower[2][0], 3)
        self.assertEqual(upper[2][0], 10)
