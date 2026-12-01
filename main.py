#!/usr/bin/env python3
"""Placard from 3026: a single museum wall card for a 2026 household object.

Pure standard library. Writes one sentence (1-280 characters) to
/output/entry.txt, the location the make.fun program/v1 harness grades.
"""

import os

PLACARD = (
    "Remote control, c. 2026: a black plastic wand of numbered rubber buttons, "
    "powered by two cylindrical cells and aimed at the television from the sofa, "
    "which its owners lost between the cushions several times a week and blamed, "
    "in turn, on the dog, the children, and each other."
)


def main() -> None:
    text = PLACARD.strip()
    assert 1 <= len(text) <= 280, f"placard is {len(text)} characters"
    assert text.endswith(".") and "!" not in text and "?" not in text, "must be one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    # Post-write integrity check: the file on disk must be byte-identical
    # to the placard text; this only verifies, never changes the output.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    assert written == text, "entry.txt differs from the placard text"
    assert len(written.encode("utf-8")) == len(text.encode("utf-8"))


if __name__ == "__main__":
    main()
