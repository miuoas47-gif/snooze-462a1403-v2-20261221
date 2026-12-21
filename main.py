#!/usr/bin/env python3
"""Write a one-line excuse for hitting snooze to entry.txt.

The excuse is deliberately specific rather than a generic complaint
about mornings: the sleeper is not lazy, they are finishing unfinished
business. In the dream they are finally winning an argument from 2019,
so waking up before the closing statement would be a genuine loss.
"""

import os
from pathlib import Path

EXCUSE = (
    "I hit snooze because in my dream I was finally winning "
    "an argument from 2019, and I needed the closing statement."
)

MAX_LINE_CHARS = 138


def validated_line(text: str) -> str:
    """Return text if it is a single printable line within the gate."""
    if not text or text != text.strip():
        raise ValueError("excuse must be non-empty with no outer whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must be exactly one line")
    if len(text) > MAX_LINE_CHARS:
        raise ValueError(f"excuse is {len(text)} chars, over {MAX_LINE_CHARS}")
    if not text.isprintable():
        raise ValueError("excuse must contain only printable characters")
    return text


def main() -> None:
    line = validated_line(EXCUSE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
