import csv
import subprocess
import sys
import unittest
from pathlib import Path


class SampleCards(unittest.TestCase):
    def test_one_card_per_student(self):
        root = Path(__file__).resolve().parent
        with (root / "sample.csv").open(encoding="utf-8", newline="") as source:
            names = [row["name"] for row in csv.DictReader(source)]
        result = subprocess.run(
            [sys.executable, "marks_cards.py", "sample.csv"],
            cwd=root, check=True, capture_output=True, text=True,
        )
        cards = result.stdout.splitlines()
        self.assertEqual([card.split(": ", 1)[0] for card in cards], names)
        self.assertEqual(cards, [
            "Ayesha: 84/100 = 84.0% Grade A+",
            "Khan, Bilal: 15/20 = 75.0% Grade A",
            "Sara: 17/50 = 34.0% Grade F",
        ])
