#!/usr/bin/env python3
"""Last Cookie Excuse entry for make.fun.

Writes a single one-line excuse to entry.txt in the output directory
provided by the grader via MAKEFUN_OUTPUT_DIR (falling back to /output).
"""

import os
import sys

ENTRY_LINE = (
    "I ate the last Christmas cookie because it had my initial in icing; "
    "it was M for Mum, and she framed the empty plate."
)
MAX_LENGTH = 120


def validate(line: str) -> None:
    """Raise ValueError if the entry line breaks the one-line rules."""
    if not line:
        raise ValueError("entry line must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        raise ValueError("entry line must not contain control characters")
    if len(line) > MAX_LENGTH:
        raise ValueError(
            f"entry line is {len(line)} characters, limit is {MAX_LENGTH}"
        )


def main() -> int:
    validate(ENTRY_LINE)

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")

    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_LINE + "\n")

    # The grader may run as a different user; make sure the output file
    # is readable by everyone (a non-readable output is rejected).
    os.chmod(output_path, 0o644)

    return 0


if __name__ == "__main__":
    sys.exit(main())
