#!/usr/bin/env python3
"""One sentence, one unpopular truth.

Writes a single brutally honest line to /output/entry.txt and checks
it against the competition gate (1 to 200 characters, UTF-8 text).
"""
import os
import sys

LINE = "Your boss calls it a family because families do not get overtime pay."


def main() -> int:
    if not 1 <= len(LINE) <= 200:
        print(f"gate check failed: line is {len(LINE)} chars, must be 1-200", file=sys.stderr)
        return 1
    if not LINE.strip():
        print("gate check failed: line is blank", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
    print(f"wrote /output/entry.txt ({len(LINE)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
