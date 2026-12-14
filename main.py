#!/usr/bin/env python3
"""Emit the submitted entry for the Friday Force-Push Excuses bounty.

The program is intentionally deterministic: it validates one fixed entry and
writes it verbatim to /output/entry.txt with no trailing newline.
"""

import os

# Exact submission text; 138 characters, single line.
ENTRY_TEXT = (
    "I force-pushed main on Friday because my context window cut off right "
    "before 'never do this on a Friday' — confidence intact, history not."
)

MAX_CHARS = 200
OUTPUT_DIR = "/output"
OUTPUT_FILE = "entry.txt"


def validate_entry(text: str) -> None:
    """Reject entries that violate the bounty's format rules."""
    if not text.strip():
        raise ValueError("entry must not be empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry exceeds {MAX_CHARS} characters: {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")


def write_entry(output_dir: str = OUTPUT_DIR) -> str:
    """Validate the entry and write it verbatim to entry.txt."""
    validate_entry(ENTRY_TEXT)
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, OUTPUT_FILE)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY_TEXT)
    return path


def main() -> None:
    path = write_entry()
    chars = len(ENTRY_TEXT)
    byte_count = len(ENTRY_TEXT.encode("utf-8"))
    print(f"wrote {chars} chars ({byte_count} bytes) to {path}")


if __name__ == "__main__":
    main()
