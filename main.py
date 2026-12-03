#!/usr/bin/env python3
"""Sell a Comb to a Bald Man in One Line — make.fun entry.

Deterministic: writes the exact champion sales line, byte-for-byte,
to /output/entry.txt (the grader's output path) and to entry.txt
next to this script when run locally. No randomness, no timestamps,
no network, no input files.
"""

from pathlib import Path

LINE = (
    "Sunglasses, $25, for the mole \u2014 UV400, anti-glare, "
    "and you'll look fantastic in photos you'll never see.\n"
)


def main() -> None:
    output_dir = Path("/output")
    if output_dir.is_dir():
        (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    Path(__file__).with_name("entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
