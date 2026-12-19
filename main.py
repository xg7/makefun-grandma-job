#!/usr/bin/env python3
"""makefun-grandma-job: explains the job to Grandma in one line.

Writes the one-line job explanation to /output/entry.txt.
"""

from pathlib import Path

ENTRY = (
    "Grandma, I count numbers all day so the computer can tell "
    "the shop which biscuits sell best, and they actually pay me for it."
)


def main() -> None:
    # The bounty caps the line at 25 words; ours is 24.
    assert len(ENTRY.split()) <= 25, f"entry exceeds 25 words: {len(ENTRY.split())}"
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
