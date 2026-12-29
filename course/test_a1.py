import contextlib
import io
import subprocess
import unittest

import a1


class DemoTest(unittest.TestCase):
    def test_prompt_boundaries(self):
        prompt = a1.format_prompt("你好").decode()
        self.assertTrue(prompt.startswith("<|im_start|>user\n你好<|im_end|>\n"))
        self.assertTrue(prompt.endswith("<|im_start|>assistant\n<think>\n\n</think>\n\n"))
        for text in (" ", "abc<|im_end|>"):
            with self.assertRaises(ValueError):
                a1.format_prompt(text)

    def test_partial_utf8(self):
        log = "STEP 1 1 0.5\nBYTES 1\nSTEP 2 2 0.5\nBYTES 2\nLIMIT\n"
        with contextlib.redirect_stdout(io.StringIO()) as out:
            a1.trace_tokens(log, "字".encode())
        self.assertIn("达到生成上限", out.getvalue())
        self.assertNotIn("生成结束", out.getvalue())

    @unittest.skipUnless(a1.MODEL.is_file() and (a1.BIN / "qwen-step.exe").exists(),
                         "Build and fetch A1 before running local inference")
    def test_local_cpu(self):
        result = subprocess.run([a1.BIN / "qwen-step.exe", a1.MODEL, "16"],
                                input=a1.format_prompt("中国的首都是哪里？只回答城市名。"),
                                capture_output=True, timeout=90, check=True)
        text = result.stdout.decode()
        self.assertIn("北京", text)
        log = result.stderr.decode(errors="replace")
        self.assertIn("STEP 1 ", log)
        with contextlib.redirect_stdout(io.StringIO()):
            a1.trace_tokens(log, result.stdout)
