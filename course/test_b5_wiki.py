import struct
import tempfile
import unittest
from pathlib import Path

from b5_wiki import check_kld


class PredictionFileTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path = Path(tmp.name) / "predictions.kld"
        with self.path.open("wb") as stream:
            # Odd vocabulary is padded to a whole pair of uint16 values.
            stream.write(struct.pack("<8siii", b"_logits_", 1024, 3, 2))
            stream.truncate(20 + 2048 * 4 + 1022 * 16)

    def test_prediction_count(self):
        self.assertEqual(check_kld(self.path), (1022, 3))

    def test_incomplete_record(self):
        with self.path.open("r+b") as stream:
            stream.truncate(self.path.stat().st_size - 1)
        with self.assertRaisesRegex(ValueError, "Incomplete"):
            check_kld(self.path)

    def test_unexpected_format(self):
        with self.path.open("r+b") as stream:
            stream.write(b"invalid!")
        with self.assertRaisesRegex(ValueError, "header"):
            check_kld(self.path)
