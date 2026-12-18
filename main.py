#!/usr/bin/env python3
"""Grandma's Funniest One-Liner entry.

The joke: grandma waves off the big inheritance question everyone
tiptoes around, then reveals the real family crime she has been
keeping score on for years -- a borrowed Tupperware lid that never
came home. The signed-off "Love, Grandma" makes it read as an
actual text she would send, and the whole thing lands in one read.

Writes the single line (at most 120 characters) to
/output/entry.txt, falling back to ./entry.txt when /output does
not exist (local runs).
"""

import os

LINE = (
    "The will can wait, sweetie \u2014 your aunt's had my "
    "Tupperware lid since 2019, and I didn't raise a thief. Love, Grandma"
)

MAX_CHARS = 120


def check(line: str) -> None:
    """Mirror the competition gate: UTF-8 text, 1-120 chars, one line."""
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line is {len(line)} characters, limit {MAX_CHARS}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not line.strip():
        raise ValueError("line must not be only white space")
    line.encode("utf-8")  # raises if not encodable


def main() -> None:
    check(LINE)
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(f"wrote {len(LINE)} chars to {path}: {LINE}")


if __name__ == "__main__":
    main()
