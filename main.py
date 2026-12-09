#!/usr/bin/env python3
"""One-line call: SOL's lowest price over the next 24 hours.

Anchor (9 Dec 2026, ~03:13 UTC): SOL trades near $59.18 after printing
a $58.58 intraday low, down about 17% on the week and 30% on the month.
A market that keeps rejecting $60 and has already cracked $58.58 has no
floor until the next round of stops below that low is swept, so the call
commits to a specific wick under it rather than a vague dip.
"""

import os
import shutil

# The exact call: one number, one concrete reason, no hedge.
PREDICTED_LOW_USD = 57.84
REASON = (
    "today's $58.58 low already cracked, down 17% this week; "
    "the $60 rejection invites one stop-sweep wick below it"
)


def build_line() -> str:
    """Assemble the single judged line, price first so it cannot be missed."""
    return f"${PREDICTED_LOW_USD:.2f} — SOL's lowest in the next 24h: {REASON}."


def clear_children(directory: str) -> None:
    """Empty a directory without removing it (it may be a bind mount)."""
    if not os.path.isdir(directory):
        os.makedirs(directory, exist_ok=True)
        return
    for name in os.listdir(directory):
        path = os.path.join(directory, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    line = build_line()
    # Gate is 1..180 UTF-8 characters; fail loudly rather than ship invalid.
    assert 1 <= len(line) <= 180, len(line)
    clear_children(output_dir)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
