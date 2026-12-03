#!/usr/bin/env python3
"""The Router's Alibi - make.fun entry.

Writes one funny line, spoken in the voice of a WiFi router explaining
why it dropped the connection at the worst possible moment, to
/output/entry.txt. Pure Python 3 standard library, deterministic:
the same line is written on every run.
"""

import os

ENTRY = (
    "I cut out right before your boss's question because I'd been "
    "holding 14 devices, 3 smart fridges, and one grudge since Tuesday."
)


def main() -> None:
    # Gate: the entry must be 1-140 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 140, f"entry length {len(ENTRY)} out of range"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
