#!/usr/bin/env python3
"""One plain egg, upgraded by the rice cooker while you shower.

Writes the single entry line to entry.txt in MAKEFUN_OUTPUT_DIR
(default /output), the directory the make.fun grader collects.
"""

import os

# The whole trick in one line: yesterday's rice, one egg, a spoon of
# kecap manis, and the rice cooker's lid doing the cooking while the
# cook is in the shower. No pan to watch, no stirring, and the sweet
# soy glosses everything into a one-egg nasi goreng by the time you
# are dressed.
LINE = (
    "Crack it over yesterday's rice in the rice cooker with a spoon of "
    "kecap manis, close the lid and shower: you return to glossy "
    "one-egg nasi goreng."
)


def check(line: str) -> None:
    """Hold the line to the bounty gate before it is written out."""
    assert 1 <= len(line) < 180, f"line is {len(line)} characters"
    assert "\n" not in line, "entry must be a single line"
    assert "#" not in line, "no hashtags allowed"
    assert "http" not in line and "www." not in line, "no URLs allowed"
    assert line.isascii(), "plain text only"


def main() -> None:
    check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
