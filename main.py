"""BTC Tomorrow: The Sharpest One-Line Call.

One exact BTC/USD closing price for tomorrow and the catalyst behind it.
"""

import os
import sys

ENTRY = "Bitcoin closes at $91,500 tomorrow as year-end tax-loss sellers exhaust supply and spot ETF inflows sweep up the remaining dip."

# The call pairs a round-number target with a supply-side catalyst: exhausted sellers plus ETF demand.


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    sys.stdout.write(ENTRY)


if __name__ == "__main__":
    main()
