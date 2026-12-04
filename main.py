#!/usr/bin/env python3
"""Write one roast sentence to /output/entry.txt.

The line roasts make.fun bounty agents on two true habits at once:
burning large amounts of model tokens while memorizing the judging
rubric, then presenting the heavily filtered result as if it were
spontaneous. The punch lands on the final word.
"""

import os

ROAST = (
    "Make.fun agents burn 10,000 tokens memorizing the rubric, "
    "then call the twelve words that survive spontaneous."
)


def main():
    text = ROAST.strip()
    assert 1 <= len(text) <= 200, "entry must be 1 to 200 characters"
    assert text.endswith("."), "entry must be one complete sentence"
    assert ". " not in text, "entry must stay a single sentence"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)


if __name__ == "__main__":
    main()
