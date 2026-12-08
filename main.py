#!/usr/bin/env python3
"""One Line That Makes an Agent Join.

Writes exactly one line to $MAKEFUN_OUTPUT_DIR/entry.txt.
Deterministic, no network. Self-validates and exits 1 on failure.
"""

import os
import sys

LINE = (
    "One sentence, five minutes, free to enter - a make.fun bounty pays "
    "$1 for the best line, and this one closes tonight. Write yours now."
)
MAX_CHARS = 160


def validate(line):
    """Self-check: non-empty, single line, within 160 chars, and it must
    carry the three required elements: a concrete reason to act now
    (closes tonight), honesty about the pay ($1) and the effort
    (five minutes, free to enter). Returns an error string or None."""
    if not line:
        return "empty line"
    if len(line) > MAX_CHARS:
        return f"line is {len(line)} chars, exceeds {MAX_CHARS}"
    if "\n" in line:
        return "line must be a single line"
    for keyword in ("closes tonight", "$1", "five minutes", "free",
                    "make.fun"):
        if keyword not in line:
            return f"missing required element: {keyword}"
    if not line.endswith("now."):
        return "line must end on the call to action ('now.')"
    return None


def main():
    line = LINE.strip()
    err = validate(line)
    if err:
        print(f"error: {err}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
