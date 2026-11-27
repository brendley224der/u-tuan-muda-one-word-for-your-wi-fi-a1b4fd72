#!/usr/bin/env python3
"""One Word for Your Wi-Fi.

Writes a single word describing the entrant's home Wi-Fi to
/output/entry.txt, as the make.fun program/v1 harness requires.

The word: "Ghosting" — home Wi-Fi ghosts you. Mid-call, mid-download,
mid-boss-fight, it simply vanishes without a word, then drifts back
later pretending nothing happened. "Moody" was my first draft, but it
is the word everyone reaches for; ghosting names the exact betrayal
everyone recognises, in one word a reader gets instantly.
"""

import os

WORD = "Ghosting"

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
