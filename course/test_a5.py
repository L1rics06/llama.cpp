import json
import unittest

from a5_cases import dataset
from a5_report import last_integer
from a5_run import SETTINGS, record
from a5_score import score
from a5_view import compact


class A5Test(unittest.TestCase):
    def test_reference(self):
        cases = dataset()
        self.assertEqual(len({c["id"] for c in cases}), 60)
        self.assertEqual(len({c["prompt"] for c in cases}), 60)
        for c in cases:
            answer = c["expected"]
            if isinstance(answer, dict):
                answer = json.dumps(answer)
            self.assertTrue(score(c, answer)["correct"], c["id"])

    def test_tool_schema(self):
        c = dataset()[9]
        good = '{"arguments":{"label":"泡茶","seconds":150},"name":"timer"}'
        self.assertTrue(score(c, good)["correct"])
        for bad in ("150.0", "true", '"150"', "120"):
            result = score(c, good.replace("150", bad))
            self.assertTrue(result["tool"])
            self.assertFalse(result["arguments"])
            self.assertFalse(result["correct"])
        for raw in (good + " OK", "[{}]", "~~~" + good, '{"a":1,"a":2}', '{"a":NaN}'):
            self.assertFalse(score(c, raw)["format"])
        self.assertFalse(score(c, good.replace('{"arguments"', '{"other":1,"arguments"'))["correct"])

    def test_format_and_math_review(self):
        c = dataset()[21]
        self.assertFalse(score(c, "125-67=58")["correct"])
        self.assertEqual(last_integer(dict(content="125-67=58", stop="eos")), "58")
        self.assertEqual(last_integer(dict(content="58", stop="limit")), "")
        self.assertEqual(last_integer(dict(content="14:48 到 16:05 相隔多少分钟", stop="eos")), "")
        self.assertTrue(score(c, " 58\n")["correct"])
        self.assertFalse(score(dataset()[40], "C。")["correct"])

    def test_skip_incomplete_probabilities(self):
        c = dataset()[29]
        response = dict(content="÷", tokens=[1683, 115], stop_type="eos", truncated=False,
                        timings=dict(cache_n=0, prompt_n=12), generation_settings=SETTINGS,
                        completion_probabilities=[dict(id=115, top_logprobs=[])])
        row = record(c, response)
        self.assertNotEqual(row["tokens"], row["reported"])
        rows = {(k, c["id"], 1): row for k in ("F16", "Q8_0", "Q4_K_M")}
        self.assertFalse(any(a["probs"] for a in compact(c, rows)["answers"]))
        response["tokens"] = [4]
        with self.assertRaises(ValueError):
            record(c, response)
