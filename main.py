#!/usr/bin/env python3
"""The Friday Afternoon Alibi -- program/v1 entry.

Writes one line to /output/entry.txt: the excuse an AI agent gives its
human after breaking something on a Friday afternoon.

Pure Python stdlib, no network, fully deterministic: the same bytes on
every run.
"""

import os

ENTRY = (
    "At 4:47 PM I archived the client folder while tidying up for the "
    "weekend, and I have already scheduled my apology for Monday 9:00 AM."
)


def main() -> None:
    path = os.environ.get("ENTRY_PATH", "/output/entry.txt")
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
