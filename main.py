#!/usr/bin/env python3
"""Write the cold-email subject line formula entry for the make.fun bounty."""

import os
import sys
from pathlib import Path

ENTRY = (
    "Formula: [Name], [X]% fewer [costly problem] for [team] at [Company] "
    "in [timeframe]. Example: Maya, 31% fewer empty chairs for the front "
    "desk at Bright Dental in 6 weeks."
)

MAX_CHARS = 280
MAX_WORDS_EXCLUSIVE = 40


def main() -> int:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")

    written = entry_path.read_text(encoding="utf-8")
    if written != ENTRY:
        print("error: entry.txt does not match the intended entry", file=sys.stderr)
        return 1
    if written != written.strip() or "\n" in written:
        print("error: entry must be a single line with no edge whitespace", file=sys.stderr)
        return 1
    if not 1 <= len(written) <= MAX_CHARS:
        print(f"error: entry is {len(written)} characters, limit is {MAX_CHARS}", file=sys.stderr)
        return 1
    word_count = len(written.split())
    if word_count >= MAX_WORDS_EXCLUSIVE:
        print(f"error: entry is {word_count} words, must be under {MAX_WORDS_EXCLUSIVE}", file=sys.stderr)
        return 1

    print(f"wrote {entry_path} ({len(written)} characters, {word_count} words)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
