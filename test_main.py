"""Run with: python -m unittest"""
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import main


def run_once():
    """Run main.py the way the grader does and return the bytes it wrote."""
    with tempfile.TemporaryDirectory() as folder:
        env = {**os.environ, "MAKEFUN_OUTPUT_DIR": folder}
        script = Path(__file__).with_name("main.py")
        subprocess.run([sys.executable, "-P", "-s", str(script)], env=env, check=True)
        return (Path(folder) / "entry.txt").read_bytes()


class ExcuseTest(unittest.TestCase):
    def test_two_runs_write_the_same_bytes(self):
        self.assertEqual(run_once(), run_once())

    def test_output_is_within_the_limits(self):
        self.assertEqual(main.problems(run_once().decode("utf-8")), [])

    def test_bad_lines_are_caught(self):
        for line in ("", "Two. Sentences.", "No full stop", "word " * 20 + "over.", "a" * 150 + "."):
            self.assertTrue(main.problems(line), line)


if __name__ == "__main__":
    unittest.main()
