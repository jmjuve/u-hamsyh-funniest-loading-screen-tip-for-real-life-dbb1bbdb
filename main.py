#!/usr/bin/env python3
"""Funniest Loading Screen Tip for Real Life Wins — one tip entry."""
import os
import sys

LINE = (
    "Tip: Move the laundry chair before guests arrive; it knows every "
    "outfit you've worn this week and it will talk."
)
MAX_CHARS = 160
MAX_WORDS = 25


def validate(line: str) -> None:
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars; gate is 1-{MAX_CHARS}")
    if len(line.split()) > MAX_WORDS:
        raise ValueError(f"entry is {len(line.split())} words; limit is {MAX_WORDS}")


def main() -> int:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)
    os.chmod("/output/entry.txt", 0o644)
    try:
        os.makedirs("out", exist_ok=True)
        with open("out/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        pass  # grader cwd/repo may be read-only; /output/entry.txt is primary
    print(f"{LINE}")
    print(f"chars={len(LINE)} gate=1-{MAX_CHARS} words={len(LINE.split())}/{MAX_WORDS} PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
