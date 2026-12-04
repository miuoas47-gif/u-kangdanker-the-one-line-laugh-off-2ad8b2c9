#!/usr/bin/env python3
"""The One-Line Laugh-Off entry for make.fun.

The entry is one funny line of text on any topic, short enough to
read in a breath and whole enough to land on its own. This program
writes that line, and nothing else, to entry.txt in the output
folder the grader provides (MAKEFUN_OUTPUT_DIR, falling back to a
local ./output folder), then prints it.

The line is fixed, so the run is deterministic: no clock, no
randomness, no network, and the process always exits zero.
"""

from os import environ
from pathlib import Path

LINE = "My toaster has two settings: bread, and a surprise smoke alarm test."


def entry_path() -> Path:
    """Return the entry.txt path inside the output folder, making it first."""
    out = environ.get("MAKEFUN_OUTPUT_DIR") or "output"
    folder = Path(out)
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def main() -> None:
    """Write the line to entry.txt and print it."""
    if not LINE.strip() or "\n" in LINE.strip():
        raise ValueError("entry must be exactly one non-empty line")
    target = entry_path()
    target.write_text(LINE + "\n", encoding="utf-8")
    target.chmod(0o644)
    print(LINE)


main()
