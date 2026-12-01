#!/usr/bin/env python3
"""One Funny Line — make.fun entry.

Writes a single original one-liner to /output/entry.txt.
Deterministic: no arguments, no randomness, no network, same bytes every run.
"""

import os

LINE = (
    "My bank called about suspicious activity on my card \u2014 "
    "apparently buying a salad was so out of character "
    "they assumed I'd been hacked."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
