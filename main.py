"""Wallet Horoscopes for Next Week.

Writes a single-line horoscope for a crypto wallet to /output/entry.txt.
Deterministic, standard library only. The line stays inside the gate:
one line, at most 20 words, 1 to 140 characters.
"""

import os

ENTRY = (
    "Next week, Mercury retrogrades into your wallet: portfolio moons just "
    "enough to cover the gas fees of losing it all."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
