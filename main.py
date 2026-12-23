#!/usr/bin/env python3
"""The 2 AM Fridge Excuse

The fridge's 2 AM excuse: the snacks vanished in its own light at midnight.
"""
import os

TEXT = 'The snacks are gone because you ate them standing in my light at midnight.'

# Entry cap is 100 characters including the newline.
assert len(TEXT) + 1 <= 100
assert "\n" not in TEXT


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT + "\n")


if __name__ == "__main__":
    main()

# Revision 2026-12-23 pm: ran it; under the 100 cap, fridge-light detail stays.
