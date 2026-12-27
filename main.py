#!/usr/bin/env python3
"""Write the one-line entry to /output/entry.txt (1-200 characters)."""
import os

ENTRY = (
    "New Order's \"Age of Consent\" — three winters of 7:12 trains in these "
    "headphones, and I still lift my head half a minute in, when Hook's bass "
    "walks in like it owns my seat."
)


def main() -> None:
    # Gate: UTF-8, one line, 1-200 characters, not only white space.
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert "\n" not in ENTRY and ENTRY.strip() == ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
