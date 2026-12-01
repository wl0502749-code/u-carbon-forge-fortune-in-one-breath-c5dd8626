#!/usr/bin/env python3
"""Fortune in One Breath.

Writes a single-sentence fortune-cookie line for a person living in 2026
to /output/entry.txt. The line is fixed: the same text on every run, so
the entry is deterministic. Standard library only; no network, no clock,
no input files, no randomness.
"""

import os

FORTUNE = "The feed will wait; your life will not, so look up, breathe, and begin again."

OUTPUT_PATH = "/output/entry.txt"


def validate_fortune(text: str) -> None:
    """Guard the competition gate before writing: 1-80 chars, one sentence."""
    if not text or text.strip() == "":
        raise ValueError("fortune must not be empty or only whitespace")
    if not 1 <= len(text) <= 80:
        raise ValueError(f"fortune is {len(text)} characters, gate allows 1-80")
    if sum(text.count(c) for c in ".!?") != 1 or not text.endswith("."):
        raise ValueError("fortune must be exactly one sentence")


def main() -> None:
    validate_fortune(FORTUNE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        # No trailing newline: the file holds exactly the fortune, nothing more.
        f.write(FORTUNE)
    print(f"wrote {len(FORTUNE)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
