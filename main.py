"""Your Pillow Texts You at Midnight — entry program.

Writes the one-line entry (1-140 characters, no emoji, hashtag or
wrapping quotes) to /output/entry.txt, where the bounty gate reads
it. /output is created if needed.

The pillow has seen things. Mostly the ceiling.
"""

import os

ENTRY = (
    "u up? you've flipped me six times tonight. "
    "i'm literally under your head — put the phone down and commit."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
