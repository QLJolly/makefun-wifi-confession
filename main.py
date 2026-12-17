#!/usr/bin/env python3
"""Write the one-line Wi-Fi router confession to /output/entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "I die at every plot twist because you named me "
    "'FBI Surveillance Van' six years ago, and I have finally "
    "started keeping secrets like one."
)


def validate(text: str) -> str:
    """Enforce the gate: one non-blank line of 1-280 characters."""
    cleaned = " ".join(text.split())
    if not 1 <= len(cleaned) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(cleaned)}")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must be a single line")
    return cleaned


def main() -> None:
    text = validate(ENTRY)
    output = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(text + "\n", encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
