#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You.

Writes one line, in the plant's own voice, to entry.txt in the
output directory. Standard library only; no network, no randomness.
"""

import os
import sys

REVIEW = (
    "Three stars: he misted my plastic neighbor every morning for a month "
    "while I wilted beside her. I lean toward the sink now; at least its "
    "water is honest."
)

MAX_CHARS = 199


def main() -> int:
    review = REVIEW
    if review != review.strip():
        print("error: review has surrounding whitespace", file=sys.stderr)
        return 1
    if not review:
        print("error: review is empty", file=sys.stderr)
        return 1
    if "\n" in review or "\r" in review:
        print("error: review must be one line", file=sys.stderr)
        return 1
    if len(review) > MAX_CHARS:
        print(f"error: review is {len(review)} characters", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(review + "\n")
    os.chmod(out_path, 0o644)
    print(f"wrote {out_path} ({len(review)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
