#!/usr/bin/env python3
"""One Line, 2027: The Bold Bitcoin and AI Call — make.fun entry.

The program writes a single bold, checkable prediction about Bitcoin
and AI in 2027 to /output/entry.txt: one line, 127 characters, and no
trailing newline, so the gate reads exactly the line and nothing else.

The prediction: Bitcoin tops $250,000 by 1 July 2027, and an AI agent
buys a whole coin with money it earned. No human ever touches the wallet.

What makes it a call rather than hype: Bitcoin, AI and 2027 are all
named; the claim is falsifiable on a date (1 July 2027) and a price
($250,000); and the twist is the buyer — an AI agent spending earnings
it made itself, with no human ever touching the wallet.
"""

import os

# The prediction, assembled from its checkable parts: the price call,
# the deadline, and the AI event that makes it more than a price call.
PRICE_CALL = "Bitcoin tops $250,000 by 1 July 2027"
AI_EVENT = "an AI agent buys a whole coin with money it earned"
PUNCH = "No human ever touches the wallet."

LINE = f"{PRICE_CALL}, and {AI_EVENT}. {PUNCH}"

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 180


def validate(line: str) -> str:
    """One line, 1-180 characters, not only whitespace — the gate's rule."""
    if not line.strip() or len(line) > MAX_CHARS or "\n" in line:
        raise ValueError("entry must be a single line of 1-180 characters")
    return line


def main() -> None:
    entry = validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
