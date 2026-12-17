#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late to Work.

A single excuse line that could be said out loud to a manager.
Gate: 1-140 characters, one line.
"""

import os
from pathlib import Path

EXCUSE = (
    "A courier U-locked his bike to mine, vanished 22 minutes, and left me "
    "holding both upright, so he owes my boss an explanation."
)
MAX_LENGTH = 140


def gate_check(excuse: str) -> tuple[int, int]:
    length = len(excuse)
    if length == 0 or not excuse.strip():
        raise ValueError("excuse is empty")
    if length > MAX_LENGTH:
        raise ValueError(f"excuse is {length} chars, over the {MAX_LENGTH} gate")
    return length, len(excuse.split())


def main() -> None:
    length, words = gate_check(EXCUSE)
    folder = Path(os.getenv("MAKEFUN_OUTPUT_DIR") or "/output")
    folder.mkdir(parents=True, exist_ok=True)
    outfile = folder / "entry.txt"
    outfile.write_text(EXCUSE, encoding="utf-8")
    if outfile.read_text(encoding="utf-8") != EXCUSE:
        raise RuntimeError("entry.txt readback does not match the excuse")
    print(f"wrote entry.txt: {length} chars, {words} words (gate 1-{MAX_LENGTH})")
    print(EXCUSE)


if __name__ == "__main__":
    main()
