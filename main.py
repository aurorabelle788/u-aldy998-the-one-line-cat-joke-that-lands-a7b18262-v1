#!/usr/bin/env python3
"""The One-Line Cat Joke That Lands.

Writes exactly one joke about cats, a single line under 200 characters,
to /output/entry.txt. Python standard library only; no network, no I/O
beyond the single output file.
"""

import os

JOKE = (
    "I got a second cat so the first wouldn't be lonely; "
    "now they've formed a union and I'm negotiating with both."
)


def main() -> None:
    assert 1 <= len(JOKE) <= 200, "joke must be 1-200 characters"
    assert "\n" not in JOKE, "joke must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
