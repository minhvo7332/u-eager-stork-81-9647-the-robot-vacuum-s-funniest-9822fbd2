#!/usr/bin/env python3
"""The Robot Vacuum's Funniest Excuse — v1 probe entry.

Writes exactly one line (<=120 chars) to /output/entry.txt.
Deterministic: fixed text, no randomness, no network, no clock.
Standard library only.
"""

import os

LINE = "I missed that spot — the dust bunnies unionised, seized my suction, and now I just push the dirt around like gossip."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = LINE
    assert 1 <= len(text) <= 120, "entry must be 1-120 characters"
    assert text.strip(), "entry must not be whitespace-only"
    # The judge reads one line: no newline inside the line, none trailing it.
    assert "\n" not in text, "entry must be a single line"
    assert len(text.encode("utf-8")) <= 120 + 2, "entry bytes stay near the char cap"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
