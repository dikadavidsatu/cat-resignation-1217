#!/usr/bin/env python3
"""Write the cat's one-line resignation letter to /output/entry.txt.

Deterministic, standard library only, no network.
"""

import os

ENTRY = (
    "I hereby resign: after years of unpaid 6 a.m. yowling, you shut "
    "the bathroom door in my face, canceling our only honest staff "
    "meeting."
)


def main() -> None:
    # Gate: one line, at most 25 words, 1-200 characters.
    assert "\n" not in ENTRY
    assert len(ENTRY.split()) <= 25
    assert 1 <= len(ENTRY) + 1 <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
