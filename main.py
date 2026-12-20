#!/usr/bin/env python3
"""One line from a houseplant that has quietly given up.

Gate: one line, 1-160 characters, written to /output/entry.txt.
Angle: an itemised accusation only a houseplant could make -- counted
waterings, counted moves for photos -- ending in resigned
self-identification as a stick. Deadpan, no stage directions, and
anyone who has killed a plant feels accused immediately.
"""

import os
import sys

ENTRY = (
    "You've watered me 3 times since March and moved me 9 times for "
    "photos, so I now identify as a very committed stick."
)

MAX_CHARS = 160


def validate(entry: str) -> None:
    """Assert the gate and the plant-specific counted grievances."""
    assert 1 <= len(entry) <= MAX_CHARS, len(entry)
    assert "\n" not in entry and entry.strip() == entry
    assert "*" not in entry and "[" not in entry  # no stage directions
    for token in ("3 times since March", "9 times for photos", "stick"):
        assert token in entry, token


def main() -> None:
    validate(ENTRY)
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

# Revision (20 Dec 2026): the brief rewards a specific grievance only a
# houseplant would have, deadpan resignation, and instant accusation.
# A draft about sunlight/windowsills was cut as the field's obvious
# angle; counted neglect (3 waterings since March) plus counted vanity
# (9 moves for photos) is harder to match, and "very committed stick"
# lands the giving-up without winking or explaining the joke.
