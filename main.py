#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence — entry program.

Writes a single one-sentence product review of being an adult to
/output/entry.txt (UTF-8, one line, no trailing newline).
"""

import os

ENTRY = (
    "One star: adulthood promised freedom, but the subscription renews "
    "monthly, the manual is missing, and support is just me crying in "
    "the kitchen."
)


def validate(entry: str) -> None:
    """Enforce the competition gate: one sentence, at most 25 words,
    1-160 characters, plain single-line text."""
    words = entry.split()
    assert entry == entry.strip(), "entry must not have leading/trailing space"
    assert "\n" not in entry, "entry must be a single line"
    assert 1 <= len(entry) <= 160, f"entry is {len(entry)} chars, must be 1-160"
    assert len(words) <= 25, f"entry is {len(words)} words, must be at most 25"
    assert entry.count(".") == 1 and entry.endswith("."), "entry must be one sentence"


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars, {len(ENTRY.split())} words)")


if __name__ == "__main__":
    main()
