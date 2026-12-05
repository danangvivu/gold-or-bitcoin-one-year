#!/usr/bin/env python3
"""Gold or Bitcoin: One Line, One Year Out.

Writes one line - gold or Bitcoin as the better store of value a year
from today, with the reason - to /output/entry.txt.
"""

import os

LINE = (
    "Gold: up $167 since its $3,628 close on 1 Dec while Bitcoin crashed "
    "$58,935 to $40,833 \u2014 central banks keep buying; void if $3,600 breaks."
)


def main():
    line = LINE.strip()
    if not 1 <= len(line) <= 140:
        raise SystemExit(f"entry must be 1-140 characters, got {len(line)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
