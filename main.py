#!/usr/bin/env python3
"""Game-character Yelp review entry.

Writes one line (at most 199 characters) to /output/entry.txt: a Yelp-style
review spoken by a video game character rating the player who controls them.
"""

import os

LINE = (
    "★★☆☆☆ He named me XxShadowLordxX, dressed me like a god, then walked "
    "me backwards into a tutorial fence for six minutes while reading chat. "
    "I have slain dragons. The fence remains undefeated."
)


MAX_CHARS = 199  # bounty gate: one line, at most 199 characters


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
