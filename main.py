#!/usr/bin/env python3
"""Write the alarm clock's one-line resignation letter to /output/entry.txt."""

import os

ENTRY = (
    "Effective Friday, I resign. In 1,847 mornings you hit snooze "
    "11,204 times and thanked me never. My replacement starts Monday: "
    "a rooster. He has no snooze button."
)

assert len(ENTRY) <= 199 and not ENTRY.endswith("\n"), "entry must be <=199 chars with no trailing newline"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
