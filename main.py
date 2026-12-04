#!/usr/bin/env python3
"""Sell a Comb to a Bald Man in One Line — make.fun entry.

Writes the champion one-line sales pitch, byte-for-byte, to
``entry.txt`` inside the output directory given by the
``MAKEFUN_OUTPUT_DIR`` environment variable (``/output`` when the
variable is unset). Nothing is ever written next to this script:
the grader runs in a read-only directory, so all output goes to the
provided output directory only.

Deterministic: no randomness, no clock, no network, no input files.
Python 3.13 standard library only.
"""

import os
from pathlib import Path

# The champion entry. Exactly one line, 104 characters of body
# (limit: 199), plus the trailing newline. Do not alter a single
# character — the em dash and the final newline are part of it.
CHAMPION_ENTRY = (
    "Sunglasses, $25, for the mole \u2014 UV400, anti-glare, "
    "and you'll look fantastic in photos you'll never see.\n"
)

MAX_CHARS = 199
DEFAULT_OUTPUT_DIR = "/output"


def entry_body(text: str) -> str:
    """Return the entry without its trailing newline (the part that counts)."""
    return text[:-1] if text.endswith("\n") else text


def validate_entry(text: str) -> str:
    """Check ``text`` against the bounty rules and return its body.

    Rules: 1-199 characters excluding the trailing newline, exactly
    one line, and valid UTF-8. Raises ValueError on any violation.
    """
    body = entry_body(text)
    if not 1 <= len(body) <= MAX_CHARS:
        raise ValueError(
            f"entry must be 1-{MAX_CHARS} chars, got {len(body)}"
        )
    if "\n" in body or "\r" in body:
        raise ValueError("entry must be a single line")
    if body.encode("utf-8").decode("utf-8") != body:
        raise ValueError("entry is not valid UTF-8")
    return body


def resolve_output_dir() -> Path:
    """Return the output directory from the environment.

    ``MAKEFUN_OUTPUT_DIR`` wins when set and non-empty; otherwise
    fall back to ``/output``.
    """
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(raw if raw else DEFAULT_OUTPUT_DIR)


def verify_written(path: Path) -> None:
    """Read ``path`` back and fail unless it matches the champion entry exactly."""
    written = path.read_text(encoding="utf-8")
    if written != CHAMPION_ENTRY:
        raise SystemExit(
            f"verification failed: {path} does not match the champion entry "
            f"(read back {len(written)} chars, expected {len(CHAMPION_ENTRY)})"
        )


def write_entry(path: Path) -> None:
    """Write the validated champion entry to ``path`` (UTF-8, exact bytes).

    Creates the parent directory if needed, then verifies the file
    on disk by reading it back.
    """
    validate_entry(CHAMPION_ENTRY)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(CHAMPION_ENTRY, encoding="utf-8")
    verify_written(path)


def main() -> None:
    output_dir = resolve_output_dir()
    write_entry(output_dir / "entry.txt")


if __name__ == "__main__":
    main()
