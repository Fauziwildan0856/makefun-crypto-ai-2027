#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

Writes the entry to $MAKEFUN_OUTPUT_DIR/entry.txt, reads it back, and
verifies the bounty gate from the kit's RULES.txt: UTF-8 text of 1 to
200 characters, exactly one line, not only whitespace, with no leading
or trailing whitespace. Stdlib only.
"""

import os
import sys

ENTRY = "31 Dec 2027: AI agents hold 12,4% of staked ETH, passing Lido's 9,8% on $1,9B gas via first agent-run validator pool clearing 32-ETH bond; if agent gas share is under 5% by June 2027, the call dies."


def check_gate(text: str) -> str | None:
    """Return an error message if text breaks the bounty gate, else None."""
    if not 1 <= len(text) <= 200:
        return "entry is %d chars, outside 1-200" % len(text)
    if text.strip() == "":
        return "entry is only whitespace"
    if "\n" in text or "\r" in text:
        return "entry is not a single line"
    if text != text.strip():
        return "entry has leading or trailing whitespace"
    return None


def main() -> int:
    problem = check_gate(ENTRY)
    if problem is not None:
        print("error: " + problem, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("error: MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open(path, "r", encoding="utf-8") as f:
        back = f.read()
    if back != ENTRY:
        print("error: read-back mismatch", file=sys.stderr)
        return 1
    problem = check_gate(back)
    if problem is not None:
        print("error: " + problem, file=sys.stderr)
        return 1
    print("wrote %s (%d chars)" % (path, len(back)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
