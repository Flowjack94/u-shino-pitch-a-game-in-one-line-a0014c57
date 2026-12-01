#!/usr/bin/env python3
"""Pitch a Game in One Line — make.fun entry.

Writes a single one-line game pitch (138 characters) to /output/entry.txt.
Deterministic, standard library only.
"""

import os

PITCH = (
    "PITCH OR PERISH: 8 strangers pitch games to a publisher who pays "
    "$50 to one winner only \u2014 watch your rival's pitch card feed "
    "the shredder."
)


def main() -> None:
    # Entry gate: one line, 1-140 chars, no leading/trailing whitespace.
    assert PITCH == PITCH.strip() and 1 <= len(PITCH) <= 140 and "\n" not in PITCH
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
