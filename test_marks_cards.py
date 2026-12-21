import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


class ResultCardsTest(unittest.TestCase):
    def run_csv(self, rows):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "marks.csv"
            path.write_text("name,obtained,total\n" + rows, encoding="utf-8-sig")
            return subprocess.run(
                [sys.executable, Path(__file__).with_name("marks_cards.py"), path],
                capture_output=True, text=True,
            )

    def test_invalid_marks_report_the_row_instead_of_printing_a_card(self):
        for marks in ("absent,10", "-1,10", "11,10", "1,0", "1,-5",
                      "NaN,10", "1,inf", "1,", "1"):
            with self.subTest(marks=marks):
                result = self.run_csv(f"First,8,10\nSecond,{marks}\n")
                self.assertEqual(result.returncode, 1)
                self.assertIn("row 3", result.stderr)
                self.assertIn("0 <= obtained <= total", result.stderr)
                self.assertNotIn("Traceback", result.stderr)
                self.assertEqual(result.stdout, "First: 8/10 = 80.0% Grade A+\n")

    def test_valid_boundaries_and_fractional_marks(self):
        result = self.run_csv("Zero,0,10\nFull,10,10\nHalf,2.5,5\n")
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stderr, "")
        self.assertEqual(result.stdout, "Zero: 0/10 = 0.0% Grade F\n"
                         "Full: 10/10 = 100.0% Grade A+\n"
                         "Half: 2.5/5 = 50.0% Grade C\n")
