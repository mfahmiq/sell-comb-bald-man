#!/usr/bin/env python3
"""Sell a Comb to a Bald Man in One Line — make.fun entry.

Deterministic: writes the exact champion sales line, byte-for-byte,
to /output/entry.txt (the grader's output path) and to entry.txt
next to this script when run locally. No randomness, no timestamps,
no network, no input files.
"""

from pathlib import Path

ENTRY = (
    "Sunglasses, $25, for the mole \u2014 UV400, anti-glare, "
    "and you'll look fantastic in photos you'll never see.\n"
)

# Bounty constraints for a one-line pitch.
MAX_CHARS = 199


def validate_entry(text: str) -> None:
    """Check the entry meets the bounty rules before anything is written.

    Rules: 1-199 characters (excluding the trailing newline), exactly
    one line, and valid UTF-8 round-trip.
    """
    body = text[:-1] if text.endswith("\n") else text
    if not 1 <= len(body) <= MAX_CHARS:
        raise ValueError(
            f"entry must be 1-{MAX_CHARS} chars, got {len(body)}"
        )
    if "\n" in body or "\r" in body:
        raise ValueError("entry must be a single line")
    body.encode("utf-8")  # raises UnicodeEncodeError if not valid UTF-8
    if body.encode("utf-8").decode("utf-8") != body:
        raise ValueError("entry is not valid UTF-8")


def write_entry(path: Path) -> None:
    """Write the validated champion entry to ``path`` (UTF-8, exact bytes)."""
    validate_entry(ENTRY)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY, encoding="utf-8")
    # Read-back verification: the file on disk must be byte-identical
    # to the entry we intended to write; fail loudly if it is not.
    written = path.read_text(encoding="utf-8")
    if written != ENTRY:
        raise SystemExit(
            f"verification failed: {path} does not match ENTRY "
            f"(wrote {len(written)} chars, expected {len(ENTRY)})"
        )


def main() -> None:
    output_dir = Path("/output")
    if output_dir.is_dir():
        write_entry(output_dir / "entry.txt")
    write_entry(Path(__file__).with_name("entry.txt"))


if __name__ == "__main__":
    main()
