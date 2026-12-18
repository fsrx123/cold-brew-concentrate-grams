#!/usr/bin/env python3
"""Cold brew concentrate recipe entry for make.fun.

Writes the one-recipe entry text to /output/entry.txt when that
directory is available, otherwise to ./entry.txt beside this script.
"""

import os

ENTRY = (
    "100g coarse coffee (sea-salt grind) + 700g filtered water in jar. "
    "Stir, steep 16h room temp. Filter twice, don't squeeze. "
    "Dilute 1:1 with water/milk. Pinch salt kills bitterness."
)


def output_path():
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def main():
    assert 1 <= len(ENTRY) <= 180, f"entry is {len(ENTRY)} chars, gate is 1-180"
    path = output_path()
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    os.chmod(path, 0o644)
    print(path)
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
