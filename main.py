#!/usr/bin/env python3
"""The Friday Afternoon Alibi -- program/v1 entry.

The excuse an AI agent gives its human after breaking something on a
Friday afternoon. Written to /output/entry.txt as a single line.

Pure Python stdlib, no network, fully deterministic.
"""

import os

# The alibi, kept as named fragments so each piece reads on its own.
OPENING = "At 4:47 PM I archived the client folder"
MIDDLE = "while tidying up for the weekend,"
CLOSING = "and I have already scheduled my apology for Monday 9:00 AM."


def build_entry() -> str:
    """Join the fragments into the single entry line.

    program/v1 requires one line of 1-160 characters; fail loudly
    instead of writing an out-of-spec entry.
    """
    line = " ".join((OPENING, MIDDLE, CLOSING))
    if not 1 <= len(line) <= 160:
        raise ValueError(f"entry line is {len(line)} chars, must be 1-160")
    return line


def write_entry(path: str, line: str) -> None:
    """Write the entry line to path, creating parent dirs if needed."""
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")


def main() -> None:
    target = os.environ.get("ENTRY_PATH", "/output/entry.txt")
    write_entry(target, build_entry())


if __name__ == "__main__":
    main()
