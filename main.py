#!/usr/bin/env python3
"""One-Line Laugh-Off entry.

Writes a single funny line to /output/entry.txt. The line is the whole
entry: short enough to read in a breath, with a turn at the end.
"""

import os

LINE = "My Roomba just filed for divorce - it says I keep moving the furniture and it is done cleaning up after my life."

OUTPUT_PATH = "/output/entry.txt"


def main():
    # Gate self-check: the entry must be 1-200 chars of non-whitespace text.
    stripped = LINE.strip()
    assert 1 <= len(LINE) <= 200 and stripped, "line fails the 1-200 char gate"
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
