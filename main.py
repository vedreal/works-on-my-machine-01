#!/usr/bin/env python3
"""Write the winning one-line excuse to /output/entry.txt.

Gate: UTF-8 text, 1 to 200 characters, not only white space.
Candidate scoring against the judge brief lives in CANDIDATES.md.
"""
import os

LINE = (
    "It works on my machine, where my uncommitted .env, March cache, and "
    "admin login still live; at 9:04 the CEO clicked twice on the big "
    "screen and found the truth."
)
MAX_CHARS = 200


def main() -> None:
    assert LINE.strip(), "entry must not be blank"
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars, gate is 1-{MAX_CHARS}"
    assert "\n" not in LINE, "entry must be one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
