#!/usr/bin/env python3
"""A single bold 2027 forecast tying Bitcoin to AI.

The program writes exactly one prediction line to /output/entry.txt.
"""

import os

OUT_DIR = "/output"
OUT_FILE = "/output/entry.txt"
LIMIT = 180

PARTS = [
    "By December 2027, Bitcoin tops $250,000",
    "as AI agents spend their own earnings buying BTC,",
    "and the largest AI lab holds more Bitcoin than gold.",
]


def build_line(parts):
    """Join the forecast's parts into one single line."""
    return " ".join(p.strip() for p in parts)


def check_line(line):
    """The gate's rule: one line, 1-180 characters, not only whitespace."""
    if not line.strip():
        raise ValueError("prediction must not be blank")
    if len(line) > LIMIT or "\n" in line:
        raise ValueError(f"prediction must be one line of 1-180 chars, got {len(line)}")
    return line


def write_entry(line):
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(OUT_FILE, "w", encoding="utf-8") as f:
        f.write(line)


def main():
    write_entry(check_line(build_line(PARTS)))


if __name__ == "__main__":
    main()
