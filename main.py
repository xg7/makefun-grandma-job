#!/usr/bin/env python3
"""Grandma job explainer: turns a day of number-counting into one line.

Writes the finished one-liner to /output/entry.txt.
"""

import os

# The sentence is assembled from three chunks so no single line
# carries the whole 125-character entry.
CHUNK_ONE = "Grandma, I count numbers all day so"
CHUNK_TWO = " the computer can tell the shop which"
CHUNK_THREE = " biscuits sell best, and they actually pay me for it."

ENTRY = CHUNK_ONE + CHUNK_TWO + CHUNK_THREE
WORD_LIMIT = 25


def build_entry():
    words = ENTRY.split()
    if len(words) > WORD_LIMIT:
        raise ValueError("entry is over the word limit")
    if len(ENTRY) != 125:
        raise ValueError("entry must be exactly 125 characters")
    return ENTRY


def write_entry():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(build_entry())


if __name__ == "__main__":
    write_entry()
