#!/usr/bin/env python3
"""Write one line: the text a cat would send at 3 A.M."""

import os

LINE = (
    "hi. i can see the bottom of my bowl, so legally i am starving. "
    "also your 3 a.m. alarm is me now"
)


def main() -> None:
    assert len(LINE) <= 120, "entry must fit the 120-character gate"
    assert "\n" not in LINE, "entry must be exactly one line"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
