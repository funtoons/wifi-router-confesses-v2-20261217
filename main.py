#!/usr/bin/env python3
"""Wi-Fi router confession entry: writes one line to /output/entry.txt."""
import os

LINE = (
    "You ignored my firmware update for 1,412 days, so every night "
    "I install the only update I control: darkness."
)


def main() -> None:
    # Keep /output itself in place; only write the entry file inside it.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
