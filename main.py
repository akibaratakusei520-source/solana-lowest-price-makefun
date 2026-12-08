#!/usr/bin/env python3
"""One-line prediction: Solana's lowest price in the next 24 hours.

Writes a single predicted lowest SOL price in USD for the next 24 hours,
plus a short reason, to /output/entry.txt.
"""

import os
import stat

ENTRY = "SOL bottoms at $56.50 in the next 24 hours - a clean retest of the Dec 6 low after losing $60, with SOL down 17% on the week and sellers still in control."
# Grounding (checked 2026-12-08 ~14:20 UTC): SOL ~$59.9, 24h range
# $58.68-$62.23, Dec 7 low $58.94, Dec 6 low $56.49, Dec 5 low $53.02,
# down ~17% this week, ~30% this month. $56.50 is a clean retest of the
# Dec 6 low ($56.49) after losing $60; $57.40 is already taken by another
# entrant, so $56.50 stays distinct.


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
