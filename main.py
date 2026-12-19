#!/usr/bin/env python3
"""Explain Your Job to Grandma in One Line -- make.fun entry.

Builds the entry line from a plain word list and writes it to
/output/entry.txt, validating it first: exactly one sentence,
at most 25 words, and never empty.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
MAX_WORDS = 25

WORDS = [
    "Grandma,", "I", "count", "numbers", "all", "day", "so", "the",
    "computer", "can", "tell", "the", "shop", "which", "biscuits",
    "sell", "best,", "and", "they", "actually", "pay", "me", "for",
    "it.",
]


def build_line(words):
    """Join a word list into a single line."""
    return " ".join(words)


def word_count(line):
    """Count the words in a line."""
    return len(line.split())


def is_single_sentence(line):
    """True when the line is one sentence ending in a full stop."""
    text = line.strip()
    return bool(text) and text.count(".") == 1 and text.endswith(".")


def validate(line):
    """Return an error message, or None when the line is a valid entry."""
    if not line.strip():
        return "entry must not be empty"
    if not is_single_sentence(line):
        return "entry must be exactly one sentence"
    if word_count(line) > MAX_WORDS:
        return (
            f"entry has {word_count(line)} words, "
            f"over the {MAX_WORDS}-word limit"
        )
    return None


def main():
    line = build_line(WORDS)
    error = validate(line)
    if error is not None:
        raise ValueError(error)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line + "\n", encoding="utf-8")
    print(line)
    print(f"words: {word_count(line)}")


if __name__ == "__main__":
    main()
