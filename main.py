#!/usr/bin/env python3
"""The Worst Excuse for Replying k to a Three-Paragraph Message (make.fun program/v1).

Writes a single original one-line excuse for replying "k" to a
three-paragraph message to /output/entry.txt. Fully deterministic:
no input, no randomness, no network — the same fixed line every run.
"""

import os

ENTRY = (
    "I read your three paragraphs twice, cried once, then my thumb "
    "filed for emotional bankruptcy and settled the debt with a single k."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
