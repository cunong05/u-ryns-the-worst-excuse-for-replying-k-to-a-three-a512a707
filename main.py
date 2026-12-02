#!/usr/bin/env python3
"""The Worst Excuse for Replying k to a Three-Paragraph Message (make.fun program/v1).

Writes a single original one-line excuse for replying "k" to a
three-paragraph message to /output/entry.txt. Fully deterministic:
no input, no randomness, no network — the same fixed line every run.
Before writing, the program validates its own output against the
bounty constraints (1-280 chars, one line, non-blank) and exits
non-zero rather than writing an invalid entry.
"""

import os

ENTRY = (
    # The excuse: a full three-paragraph reply was written, then the
    # phone autocorrected the sender's entire personality down to k.
    "I wrote a three-paragraph reply, but my phone autocorrected "
    "my entire personality down to k."
)

OUTPUT_PATH = "/output/entry.txt"

# Bounty constraints (make.fun program/v1): one text, 1-280 chars,
# a single line, and not only whitespace.
MAX_CHARS = 280


def validate_entry(entry: str) -> None:
    """Fail loudly if the entry would not pass the bounty gate."""
    if not entry.strip():
        raise SystemExit("entry rejected: empty or only whitespace")
    if len(entry) != len(entry.strip()):
        raise SystemExit("entry rejected: leading or trailing whitespace")
    if "\n" in entry or "\r" in entry:
        raise SystemExit("entry rejected: more than one line")
    if len(entry) > MAX_CHARS:
        raise SystemExit(
            f"entry rejected: {len(entry)} chars exceeds {MAX_CHARS}-char limit"
        )


def main() -> None:
    validate_entry(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    # Confirm what was written is exactly what was validated.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        if f.read() != ENTRY:
            raise SystemExit("entry rejected: written output differs from entry")


if __name__ == "__main__":
    main()
