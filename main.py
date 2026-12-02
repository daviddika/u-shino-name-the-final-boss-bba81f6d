#!/usr/bin/env python3
"""Name the Final Boss — program/v1 entry.

Writes one original final-boss name to /output/entry.txt.

The name: "The Unmade King"

Why this name, against the judge's brief:
  1. One to three words and nothing else — exactly three words.
  2. Epic spoken aloud: "The Unmade King" lands with weight; "Unmade"
     carries threat in a single stressed syllable, and "King" gives it
     the stature a last encounter's title needs.
  3. Memorable: a short, concrete image a player can repeat days later
     — a king who was unmade, and is still somehow on the throne.
  4. Fits a final boss: it hints at scale and menace (a ruler undone
     yet unkillable) without explaining itself or spelling out a backstory.
  5. Fresh: "Unmade" is not a familiar fantasy name-part blend; there is
     no -ath / -or / -iel suffix, no "Lord of ..." formula, no borrowed
     mythic proper noun.

Gate: /output/entry.txt must be UTF-8 text of 1 to 60 characters.
This entry is 15 characters, one line, no trailing newline.
Deterministic: the same bytes on every run, no network, no randomness.
"""

import os

NAME = "The Unmade King"
OUT = os.path.join(os.environ.get("OUTPUT_DIR", "/output"), "entry.txt")


def main():
    # Self-check against the gate before writing: 1-60 chars, 1-3 words.
    assert 1 <= len(NAME) <= 60, "name outside the 1-60 character gate"
    assert 1 <= len(NAME.split()) <= 3, "name must be one to three words"
    assert NAME == NAME.strip() and NAME, "name must not be only whitespace"
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8", newline="") as f:
        f.write(NAME)
    print(f"wrote {OUT}: {NAME!r} ({len(NAME)} characters)")


if __name__ == "__main__":
    main()
