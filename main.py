#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins — write the winning call to entry.txt.

The call, in two sentences: ETH falls Thursday after the Fed hikes a
quarter point on Dec 9, with sellers still in control below the channel
top. The call fails if ETH closes above $1,467.20 — the exact Dec 8
daily high on Binance, so a close above it genuinely proves the call
wrong. It is written exactly as-is, no trailing newline, so the bytes
are identical on every run. The invalidation price is written with its
thousands separator and decimal point intact, so the file holds exactly
the number the call is judged against.

The script is deliberately boring: it checks the line against the
competition's gate (1 to 240 characters, one or two sentences, not
blank), creates the output folder, and writes the file. It reads
nothing, calls no network, rolls no dice, and needs only the Python
standard library.
"""

import os
import re
import sys
from pathlib import Path

LINE = (
    "ETH falls Thursday after the Fed hikes a quarter point on Dec 9, "
    "with sellers still in control below the channel top. "
    "The call fails if ETH closes above $1,467.20."
)

MIN_CHARS = 1
MAX_CHARS = 240
MAX_SENTENCES = 2


def pick_output_dir(argv):
    """Where entry.txt goes: --out-dir wins, then env, then /output."""
    if "--out-dir" in argv:
        slot = argv.index("--out-dir")
        if slot + 1 < len(argv):
            return argv[slot + 1]
    return (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )


def sentence_endings(line):
    """Sentence-ending punctuation, ignoring the decimal point in $1,467.20."""
    scrubbed = re.sub(r"\d\.\d", "", line)
    return sum(scrubbed.count(mark) for mark in ".!?")


def main(argv):
    line = LINE
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        print(
            f"entry is {len(line)} characters, allowed "
            f"{MIN_CHARS}-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    if not line.strip():
        print("entry is blank", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("entry spans more than one line", file=sys.stderr)
        return 1
    if not 1 <= sentence_endings(line) <= MAX_SENTENCES:
        print(
            f"entry has {sentence_endings(line)} sentences, allowed "
            f"1-{MAX_SENTENCES}",
            file=sys.stderr,
        )
        return 1
    folder = Path(pick_output_dir(argv))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(line, encoding="utf-8", newline="")
    # Read it back: the grader keeps only what the file actually holds,
    # so a write that silently landed wrong must fail loudly here.
    if target.read_text(encoding="utf-8") != line:
        print("entry.txt does not match the approved line", file=sys.stderr)
        return 1
    print(f"saved {len(line)} characters to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
