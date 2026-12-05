#!/usr/bin/env python3
"""Write one original line to /output/entry.txt. Deterministic: hard-coded constant, no randomness, no clock, no network."""
import os

ENTRY = ("Gold: central banks bought 1,000+ tonnes a year for three years "
         "while mines add 1.5% \u2014 a bid that never blinks, "
         "even if it pays no yield.")
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
