"""Funniest One-Line Excuse for Being Late.

Writes a single original one-line excuse (1-200 characters) to
/output/entry.txt for the make.fun competition
u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab.
"""

import os

ENTRY = "Sorry I'm late, my houseplants staged a coup and held my keys hostage until I signed a peace treaty."


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, f"entry length {len(ENTRY)} out of range"
    assert ENTRY.strip() == ENTRY and "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
