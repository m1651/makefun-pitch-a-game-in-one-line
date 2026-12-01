#!/usr/bin/env python3
"""DEAD LETTER — one-line game pitch entry.

Writes a single original game-pitch line (max 140 characters) to
/output/entry.txt for the make.fun competition
"Pitch a Game in One Line".
"""

import os

PITCH = (
    "DEAD LETTER: you sort the dead's mail \u2014 slip a widow's last "
    "letter through the wrong door and watch a stranger's life rewrite itself."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PITCH)
    print(f"Wrote {len(PITCH)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
