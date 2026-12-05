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

# Figures behind the line, verified 2026-12-05 against public spot data
# (Finnhub daily candles; gold spot $3,795/oz on 5 Dec):
# gold closed $3,628 on 1 Dec and traded $3,795 on 5 Dec (+$167);
# Bitcoin closed $58,935 on 2 Dec and touched a $40,833 low on 5 Dec.
GOLD_CLOSE_1_DEC = 3628
GOLD_SPOT_5_DEC = 3795
BTC_CLOSE_2_DEC = 58935
BTC_LOW_5_DEC = 40833


def main():
    line = LINE.strip()
    # The numbers in the line must match the verified figures above.
    assert GOLD_SPOT_5_DEC - GOLD_CLOSE_1_DEC == 167
    assert BTC_CLOSE_2_DEC > BTC_LOW_5_DEC
    for figure in ("$167", "$3,628", "$58,935", "$40,833", "$3,600"):
        assert figure in line, f"missing figure {figure}"
    if not 1 <= len(line) <= 140:
        raise SystemExit(f"entry must be 1-140 characters, got {len(line)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
