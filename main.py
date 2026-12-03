#!/usr/bin/env python3
"""The One-Line Laugh-Off entry.

Writes a single funny line to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to /output), then validates it against the gate:
UTF-8 text, 1 to 200 characters, not only whitespace, one line.

Stdlib only, no network, no arguments, deterministic.
"""

import os
import sys

LINE = "I downloaded a meditation app, and now my anxiety has push notifications."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    # Gate validation before writing: one line, 1-200 chars, not only whitespace.
    if "\n" in LINE or "\r" in LINE:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(LINE) <= 200:
        print(f"error: entry is {len(LINE)} chars, must be 1-200", file=sys.stderr)
        return 1
    if not LINE.strip():
        print("error: entry must not be only whitespace", file=sys.stderr)
        return 1

    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

    # Read-back verification: the file must hold exactly the line,
    # and the written text must itself pass the gate.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        print("error: read-back mismatch", file=sys.stderr)
        return 1
    if not 1 <= len(written) <= 200 or not written.strip():
        print("error: written entry fails the gate", file=sys.stderr)
        return 1
    if written.count("\n") or written.count("\r"):
        print("error: written entry is not a single line", file=sys.stderr)
        return 1

    print(f"Wrote {len(LINE)}-character entry to {path}: {LINE}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
