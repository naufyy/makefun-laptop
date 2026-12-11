#!/usr/bin/env python3
"""Write the funniest one-line thing a laptop says before dying.

Entry for make.fun: The Funniest One-Line Thing Your Laptop Said
Before Dying. The program writes one line (1-120 chars) to
/output/entry.txt: the laptop's last words at 1% battery, screen
flickering, fan screaming.
"""

import os

LINE = "My fan sounds like a hair dryer having a panic attack and honestly, same."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
