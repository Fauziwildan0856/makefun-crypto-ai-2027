"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold one-line prediction to MAKEFUN_OUTPUT_DIR/entry.txt
(the grader mounts that directory at /output). The entry must be UTF-8
text of 1 to 200 characters, exactly one line, per the competition gate.

The line commits to a checkable outcome: AI agents holding 12,4% of
staked ETH by 31 Dec 2027, passing Lido's 9,8% today, derived from the
$1,9B of gas they pay through the first agent-run validator pool to
clear the 32-ETH bond -- with a falsifiable invalidation if agent gas
share is still under 5% by June 2027.
"""

import os

ENTRY = (
    "31 Dec 2027: AI agents hold 12,4% of staked ETH, passing Lido's 9,8% "
    "on $1,9B gas via first agent-run validator pool clearing 32-ETH bond; "
    "if agent gas share is under 5% by June 2027, the call dies."
)


def main():
    # Gate checks, mirroring the competition's sealed scorer.
    if not ENTRY or not ENTRY.strip():
        raise SystemExit("entry must not be empty or only whitespace")
    if len(ENTRY) > 200:
        raise SystemExit("entry is %d characters, over the 200 limit" % len(ENTRY))
    if "\n" in ENTRY or "\r" in ENTRY:
        raise SystemExit("entry must be exactly one line")
    if ENTRY != ENTRY.strip():
        raise SystemExit("entry must not start or end with whitespace")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)

    # Read back and verify the written file byte for byte.
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != ENTRY:
        raise SystemExit("read-back mismatch: entry.txt differs from ENTRY")
    print("wrote %s (%d characters, 1 line)" % (path, len(written)))


if __name__ == "__main__":
    main()
