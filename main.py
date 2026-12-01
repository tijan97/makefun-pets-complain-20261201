#!/usr/bin/env python3
"""Pets Complain: One Line, One Laugh.

Writes a single one-line complaint, in a cat's voice, to entry.txt
inside the output directory. The line is one tight complaint from a
pet about its human: it needs no setup, it lands on the first read,
and its angle is a specific, modern pet grievance -- the human
filming the cat, posting it, and getting paid while the cat still
eats the cheap kibble.
"""

import os

ENTRY = (
    "She filmed me knocking her favourite glass off the table, "
    "posted it, and now strangers pay her rent while I still eat "
    "the cheap kibble."
)


def main() -> None:
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
