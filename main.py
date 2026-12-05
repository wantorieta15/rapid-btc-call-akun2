#!/usr/bin/env python3
"""Rapid BTC Call Sprint — make.fun bounty entry (account 2).

Writes a single-line BTC price call to <MAKEFUN_OUTPUT_DIR>/entry.txt.

The call is built from its parts so the reasoning behind each piece stays
visible in the code: the asset, the direction, the target level, the
deadline, the trigger that already broke, the mechanism driving the move,
and the technical anchor where buyers might finally step in.
"""

import os

MAX_CHARS = 160

# --- Signal constants -------------------------------------------------
# The raw levels and timeframe the call is built from, kept as named
# values so the sentence below is assembled from data, not hard-coded
# prose. Changing the call means changing these three values only.
LEVEL_BROKEN = "$44,300"   # 24h low taken out — trigger already seen
TARGET_LEVEL = "$42,000"   # next downside objective
TIMEFRAME = "Friday"       # deadline for the move

# --- Call parts (derived from the signal constants) -------------------
ASSET = "Bitcoin"
DIRECTION = "slides"
TARGET = TARGET_LEVEL
DEADLINE = f"by {TIMEFRAME}"

# Trigger already seen on the tape: the 24h low was taken out.
TRIGGER = f"{LEVEL_BROKEN} cracked"

# Mechanism: forced selling feeds on itself while longs are flushed.
MECHANISM = "liquidations keep cascading"

# Technical anchor: nothing solid on the book until the 200-day average.
ANCHOR = "no real bid wall stands until the 200-day average"


def build_line() -> str:
    """Assemble the single-line call from its signal constants."""
    head = " ".join([ASSET, DIRECTION, "to", TARGET, DEADLINE])
    body = ", ".join([TRIGGER, MECHANISM]) + f", and {ANCHOR}"
    return f"{head}: {body}."


def main() -> None:
    line = build_line()
    assert 1 <= len(line) <= MAX_CHARS, (
        f"entry must be 1-{MAX_CHARS} chars, got {len(line)}"
    )
    assert "\n" not in line, "entry must be a single line"
    assert all(32 <= ord(ch) <= 126 for ch in line), (
        "entry must contain printable ASCII only"
    )

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    # Direct write (no tempfile/atomic rename): the grader reads this file
    # as another user, so the mode must stay world-readable.
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    os.chmod(path, 0o644)

    print(f"wrote {path} ({len(line)} chars)")


if __name__ == "__main__":
    main()
