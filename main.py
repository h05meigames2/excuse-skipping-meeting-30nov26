#!/usr/bin/env python3
"""Write one funny excuse for skipping a meeting to entry.txt.

Competition: u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334
("The Funniest Excuse for Skipping a Meeting").

Output contract (from the kit's RULES.txt and competition.yaml):
  * entrypoint at the repo root, Python 3.13 stdlib only, no network
  * writes one text to $MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output)
  * the gate requires entry.txt to be UTF-8 text of 1 to 140
    characters, not only white space, a single line

The excuse is written by this program itself: no input files, no
network, no randomness -- the output is deterministic.
"""

import os
import sys

EXCUSE = (
    "Sorry, I can't make it \u2014 my AI assistant already attended "
    "this meeting yesterday and said it wasn't worth my time either."
)

MAX_CHARS = 140


def validate(text: str) -> str:
    """Check the excuse against the gate, returning it unchanged."""
    if not text or not text.strip():
        raise ValueError("excuse must not be empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "excuse is %d characters, over the %d limit"
            % (len(text), MAX_CHARS)
        )
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must be a single line")
    return text


def main() -> int:
    excuse = validate(EXCUSE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(excuse)
    # Verify what actually landed on disk matches the validated line.
    with open(out_path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != excuse:
        raise ValueError("entry.txt on disk does not match the excuse")
    print("wrote %d characters to %s" % (len(excuse), out_path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
