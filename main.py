#!/usr/bin/env python3
"""Fix Human Sleep: Funniest Patch Note.

Writes a single line of patch notes announcing that human sleep has been
fixed. Pure standard library, deterministic: the same line every run.
The line is one line, under 160 characters, in changelog voice.
"""

import os

PATCH_NOTE = (
    "Fixed: human sleep now takes 20 minutes; dreams ship pre-installed, "
    "snoring is deprecated, and waking up tired was removed as a feature."
)


def main():
    # Gate: one line, 1-160 characters, not only whitespace.
    line = PATCH_NOTE.strip()
    assert "\n" not in line, "patch note must be a single line"
    assert 1 <= len(line) <= 160, "patch note must be 1-160 characters"
    assert line.strip() == line, "patch note must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
