#!/usr/bin/env python3
"""Alarm clock resignation letter entry for make.fun.

Writes a single-line resignation letter (at most 199 characters)
to /output/entry.txt. Standard library only.
"""

import os

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 199

LINE = (
    "After 2,143 snoozes, 317 slaps and one 4 a.m. flight across the "
    "bedroom, I resign effective today. My job was never waking you \u2014 "
    "it was warming up your snooze button. The rooster starts Monday."
)


def main():
    if not (1 <= len(LINE) <= MAX_CHARS):
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(LINE)}")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
