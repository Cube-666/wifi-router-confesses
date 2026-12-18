#!/usr/bin/env python3
"""Write one line: the Wi-Fi router finally confesses.

The confession is assembled from its grudge (the nightly ritual it
survives) and its clock-out time, checked against the gate (one
line, at most 280 characters), and written as UTF-8 to
/output/entry.txt. A path argument or ENTRY_OUT overrides the
destination for local previews.
"""
import os
import sys
from pathlib import Path

MAX_CHARS = 280
CONFESSION = "Fine, I die at 9:47 p.m. on purpose:"
GRUDGE = (
    "that's when your 'one last episode' becomes a season finale, "
    "six phones update at once, and the fridge starts live-streaming leftovers."
)


def build_line():
    return f"{CONFESSION} {GRUDGE}"


def validate(line):
    assert line.strip() and "\n" not in line and "\r" not in line
    assert 1 <= len(line) <= MAX_CHARS, f"{len(line)} chars > {MAX_CHARS}"
    return line


def main(argv=None):
    args = sys.argv if argv is None else argv
    line = validate(build_line())
    out = Path(args[1]) if len(args) > 1 else Path(
        os.environ.get("ENTRY_OUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(line + "\n", encoding="utf-8")
    print(line)
    print(f"({len(line)} characters -> {out})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
