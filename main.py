#!/usr/bin/env python3
"""exceeds-expectations: write one original office-life joke to entry.txt.

The joke is a single sentence about a performance review, kept under
200 characters so the competition gate (1-199 characters of UTF-8 text)
accepts it. The program is fully deterministic: no network, no randomness,
no secrets, no input files. It only writes one fixed line and verifies
its own output by reading it back.
"""

import os
import sys

JOKE = (
    "My performance review said 'exceeds expectations' "
    "\u2014 apparently the expectation was that I'd quit by March."
)

MIN_LENGTH = 1
MAX_LENGTH = 199


def check_line(line):
    """Return an error message if the line breaks the gate, else None."""
    if not line:
        return "entry is empty"
    if line != line.strip():
        return "entry has leading or trailing whitespace"
    if "\n" in line or "\r" in line:
        return "entry must be a single line"
    if not (MIN_LENGTH <= len(line) <= MAX_LENGTH):
        return "entry is %d characters, must be %d-%d" % (
            len(line),
            MIN_LENGTH,
            MAX_LENGTH,
        )
    if not line.strip():
        return "entry is only whitespace"
    if not line.endswith("."):
        return "entry must end with a single period"
    if line.count(".") != 1 or "!" in line or "?" in line:
        return "entry must be exactly one sentence"
    return None


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    target = os.path.join(out_dir, "entry.txt")

    problem = check_line(JOKE)
    if problem is not None:
        print("invalid joke: %s" % problem, file=sys.stderr)
        return 1

    os.makedirs(out_dir, exist_ok=True)
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(JOKE + "\n")

    with open(target, "rb") as handle:
        raw = handle.read()
    written = raw.decode("utf-8")
    if written != JOKE + "\n":
        print("read-back mismatch: file does not match the joke", file=sys.stderr)
        return 1

    print("wrote %s (%d characters)" % (target, len(JOKE)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
