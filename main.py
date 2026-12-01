#!/usr/bin/env python3
"""Defend Your Weirdest Food Combo in One Line — make.fun program/v1 entry.

Writes a single-line defense of a strange food pairing to
/output/entry.txt. Deterministic: no randomness, no clock, no network;
the same run always writes the same bytes.
"""

import os
import sys

ENTRY = (
    "Pickled jalapeños on vanilla ice cream work: the cold cream tames "
    "the heat, the vinegar cuts the sweetness, and the crunch keeps every "
    "spoonful awake \u2014 a dare that tastes like it planned it."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> int:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # The grader collects /output as a different user, so the file must be
    # readable by everyone, not just its owner.
    os.chmod(OUTPUT_FILE, 0o644)
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
