#!/usr/bin/env python3
"""Gold or Bitcoin: One Line, One Year Out — v2 entry.

Writes a single line of plain text (max 140 characters) answering: a year
from today, will gold or Bitcoin be the better store of value, and why?
Stdlib only. Output goes to ENTRY_OUTPUT, or OUTPUT_DIR / MAKEFUN_OUTPUT_DIR
joined with entry.txt, or /output/entry.txt by default.
"""

import os

LINE = (
    "Bitcoin: only 450 new coins a day meet ETF demand that bought ten "
    "times that in 2025 \u2014 the supply shock is arithmetic, not hype."
)


def output_path():
    direct = os.environ.get("ENTRY_OUTPUT")
    if direct:
        return direct
    for var in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        directory = os.environ.get(var)
        if directory:
            return os.path.join(directory, "entry.txt")
    return "/output/entry.txt"


def main():
    if not 1 <= len(LINE) <= 140:
        raise ValueError("entry line must be 1-140 characters, got %d" % len(LINE))
    if LINE != LINE.strip():
        raise ValueError("entry line must not start or end with whitespace")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry line must be a single line")
    LINE.encode("utf-8")
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
