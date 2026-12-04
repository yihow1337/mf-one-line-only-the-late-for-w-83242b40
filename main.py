#!/usr/bin/env python3
"""Write this entry's one-line late-for-work excuse to the output directory.

Reads the line from entry.txt next to this file so the text lives in exactly
one place, and writes it to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Deterministic: the same bytes on every run.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.txt")
MAX_CHARS = 120


def excuse():
    """Return the excuse as one line, with surrounding whitespace removed."""
    with open(SOURCE, encoding="utf-8") as handle:
        return handle.read().strip()


def main():
    line = excuse()

    # The gate wants UTF-8, 1-120 characters, not blank. One line, by the rules.
    if not line or len(line) > MAX_CHARS or "\n" in line:
        sys.exit(f"entry.txt must hold one non-blank line of 1-{MAX_CHARS} characters")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)

    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")

    print(f"{len(line)} chars -> {os.path.join(out_dir, 'entry.txt')}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
