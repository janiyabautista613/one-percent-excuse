#!/usr/bin/env python3
"""The One Percent Excuse — the funniest one-line excuse a laptop gives
for dying at one percent battery.

Writes the line to /output/entry.txt (or MAKEFUN_OUTPUT_DIR / OUTPUT_DIR).
"""
import os

LINE = "I've been at one percent for twenty minutes \u2014 in laptop years, that makes me immortal. Oh. Oh no."


def main() -> None:
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
