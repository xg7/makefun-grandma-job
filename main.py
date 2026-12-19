#!/usr/bin/env python3
"""makefun-grandma-job: writes a one-line job explanation to /output/entry.txt."""

from pathlib import Path

# The entry is one sentence of 24 words explaining the job to Grandma.
WORDS = [
    "Grandma,", "I", "count", "numbers", "all", "day", "so", "the",
    "computer", "can", "tell", "the", "shop", "which", "biscuits",
    "sell", "best,", "and", "they", "actually", "pay", "me", "for",
    "it.",
]

ENTRY = " ".join(WORDS)


def main() -> None:
    assert len(ENTRY.split()) <= 25, "entry must stay within 25 words"
    assert len(ENTRY) == 125, f"entry must be 125 chars, got {len(ENTRY)}"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
