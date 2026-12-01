#!/usr/bin/env python3
"""Sincerely Not Sorry: A Housecat's One-Line Apology.

Writes one single sentence to /output/entry.txt: the housecat's
unapologetic apology for knocking a full cup of coffee onto a keyboard.
Standard library only.
"""

import os

ENTRY = (
    "I apologise for knocking your coffee onto the keyboard, "
    "but you parked my favourite warm napping spot beside a full cup "
    "and called it a workspace."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
