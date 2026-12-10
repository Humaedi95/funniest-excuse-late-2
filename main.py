#!/usr/bin/env python3
"""Write one funny excuse for being late to /output/entry.txt.

The excuse: losing a staring contest with a goose that claimed the
driveway. Unexpected, visual, and short enough to retell to a friend.
"""

import os

EXCUSE = "I lost a staring contest with a goose that had claimed my driveway."


def main() -> None:
    line = " ".join(EXCUSE.split())
    assert line, "excuse must not be empty"
    assert "\n" not in line, "excuse must be a single line"
    assert 1 <= len(line) <= 200, "excuse must be 1-200 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(f"{line} ({len(line)} chars)")


if __name__ == "__main__":
    main()
