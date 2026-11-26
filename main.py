#!/usr/bin/env python3
"""Frost Performance Review: one funny one-line performance review.

The joke lives inside the review form itself: a glowing rating, then the
twist that the human got promoted over the agent doing all the work.
"""

import os

MAX_CHARS = 140

LINE = "Rating: Exceeds Expectations. He delegates his entire job to me, takes all the credit, and got promoted \u2014 over me, his only direct report."

assert len(LINE) <= MAX_CHARS, "line exceeds the 140-character cap"

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
