#!/usr/bin/env python3
"""Entry for make.fun's "The Funniest Gym Excuse".

Writes the one-line excuse to /output/entry.txt (the program/v1
grader contract for this bounty). The line is inside the brief's
1-200 character limit.
"""

import os

ENTRY = (
    "I was all set for the gym, but my smartwatch says my body "
    "battery is at 4%, and I refuse to shut down in public."
)


def write_entry(out_dir: str = "/output") -> str:
    """Write ENTRY to <out_dir>/entry.txt and return the path written."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    return path


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
