#!/usr/bin/env python3
"""One-Liner Laughs entry (u-coral-404-one-liner-laughs-aa872d41).

Writes one funny line to /output/entry.txt (UTF-8, 1-200 characters).
The line was picked by an internal pairwise tournament (same judge model
as the house, z-ai/glm-5.3-flash, house brief): 10 candidates, bracket +
top-4 round robin. Winner: C2 — 2 wins, 1.55 pts in the round robin.
"""

import os

# Winning line (C2): one tight wordplay, setup -> payoff, concrete subject.
JOKE = "I told my smart speaker I needed space, so now it only whispers the weather from the other room."


def main():
    line = JOKE.strip()
    assert 1 <= len(line) <= 200, f"line must be 1-200 chars, got {len(line)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
