"""Entry for 'Last Cookie Excuse: A One-Line Comedy Bout'.

Writes one excuse line to $MAKEFUN_OUTPUT_DIR/entry.txt, falling
back to /output/entry.txt, per the bounty rules. Standard library
only.
"""

import os
import sys

ENTRY = (
    "I ate the last Christmas cookie because it had my initial "
    "in icing; it was M for Mum, and she framed the empty plate."
)

MAX_CHARS = 120


def validate(text):
    if not text.strip():
        raise ValueError("entry must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("entry must not contain control characters")
    if len(text) > MAX_CHARS:
        raise ValueError("entry exceeds %d characters" % MAX_CHARS)
    return text


def main():
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
