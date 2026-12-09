#!/usr/bin/env python3
"""The Funniest Thing Your Phone Would Say — one-liner entry for make.fun.

The entry program writes the entry text to the grader's output file.
Gate: 1 to 200 characters of UTF-8 text, written 2026-12-09. The phone has seen
everything and is out of battery, just like its owner.
"""

import os

MAX_CHARS = 200

PARTS = (
    "I have seen things. 3 a.m. searches, 47 open tabs, and a photo of your ex you swore you "
    "deleted. I am at 1%, and honestly, so are you."
)


def entry_text() -> str:
    """Join the parts and check the gate."""
    text = "".join(PARTS)
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry text outside the gate")
    if not text.strip():
        raise ValueError("entry text is blank")
    return text


# Entry point: write entry.txt and exit.
def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(entry_text() + "\n")


if __name__ == "__main__":
    main()
