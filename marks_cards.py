#!/usr/bin/env python3
"""Turn marks CSV into result cards with percentage and grade."""
import csv
import math
import sys


def grade(p): return 'A+' if p>=80 else 'A' if p>=70 else 'B' if p>=60 else 'C' if p>=50 else 'D' if p>=40 else 'F'


def main(inp):
    with open(inp, encoding="utf-8-sig", newline="") as source:
        for row, record in enumerate(csv.DictReader(source), start=2):
            try:
                obtained = float(record.get("obtained"))
                total = float(record.get("total"))
                if not (math.isfinite(total) and total > 0 and 0 <= obtained <= total):
                    raise ValueError
            except (TypeError, ValueError):
                sys.exit(f"Invalid marks at row {row}: expected finite numbers with "
                         "total > 0 and 0 <= obtained <= total")

            p = obtained / total * 100
            print(f"{record['name']}: {obtained:g}/{total:g} = {p:.1f}% Grade {grade(p)}")


if __name__=='__main__': main(sys.argv[1])
