#!/usr/bin/env python3
"""Rank synthetic screening candidates; never make a final disposition."""

from __future__ import annotations

import csv
import re
import sys
import unicodedata
from difflib import SequenceMatcher
from pathlib import Path


def normalize_name(value: str) -> str:
    text = unicodedata.normalize("NFKD", value).encode("ascii", "ignore").decode()
    return " ".join(re.findall(r"[A-Z0-9]+", text.upper()))


def similarity(left: str, right: str) -> float:
    a = normalize_name(left)
    b = normalize_name(right)
    direct = SequenceMatcher(None, a, b).ratio()
    token_sorted = SequenceMatcher(None, " ".join(sorted(a.split())), " ".join(sorted(b.split()))).ratio()
    return round(max(direct, token_sorted), 3)


def main(path: str) -> int:
    with Path(path).open(newline="") as handle:
        rows = list(csv.DictReader(handle))

    writer = csv.writer(sys.stdout)
    writer.writerow(["screening_id", "similarity", "result_type"])
    for row in rows:
        writer.writerow(
            [
                row["screening_id"],
                f'{similarity(row["customer_name"], row["watchlist_name"]):.3f}',
                "candidate_only",
            ]
        )
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("usage: name_screening.py DATA.csv")
    raise SystemExit(main(sys.argv[1]))

