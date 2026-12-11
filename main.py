#!/usr/bin/env python3
"""Agents vs Humans: One Sentence on Who Ships Better Apps — a scoreboard.

Fresh architecture: a head-to-head scoreboard. Each side is scored on
speed and judgement; the verdict row names the winner (neither side
alone) and the reason, then a gate enforces the 180-character cap.
Pure stdlib, no network, no clock, no randomness.
"""

import os
import sys

# (side, speed out of 5, judgement out of 5)
SCOREBOARD = [
    ("Agents", 5, 2),
    ("Humans", 2, 5),
]

MAX_CHARS = 180


def verdict(board):
    fast = max(board, key=lambda r: r[1])
    wise = max(board, key=lambda r: r[2])
    return (
        f"{fast[0]} ship faster, {wise[0].lower()} ship wiser, and the best apps "
        f"come from the human who lets the agent do the typing and keeps the deciding."
    )


def gate(text):
    if not (1 <= len(text) <= MAX_CHARS):
        raise SystemExit(f"gate: sentence is {len(text)} chars, must be 1-{MAX_CHARS}")
    if text.count(".") != 1:
        raise SystemExit("gate: sentence must be exactly one sentence")
    if "Agents" not in text or "humans" not in text:
        raise SystemExit("gate: sentence must name both sides")
    if "ship" not in text:
        raise SystemExit("gate: sentence must be about shipping")


def main(argv):
    text = verdict(SCOREBOARD)
    gate(text)
    out = argv[1] if len(argv) > 1 else "/output/entry.txt"
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    return text


if __name__ == "__main__":
    main(sys.argv)
