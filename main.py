#!/usr/bin/env python3
"""Write the pillow midnight text entry to the output file."""
import os
from pathlib import Path

ENTRY = (
    "one more kick to the floor and i'm telling the rug "
    "every secret you've whispered into me."
)
MAX_CHARS = 140
ENCODING = "utf-8"


def validate(text: str) -> str:
    """Return the entry after checking the one line gate."""
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("entry must not be empty")
    if "\n" in cleaned:
        raise ValueError("entry must be exactly one line")
    if len(cleaned) > MAX_CHARS:
        raise ValueError("entry exceeds the character limit")
    return cleaned


def output_path() -> Path:
    """Resolve the entry file from the environment or the default."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(base) / "entry.txt"


def main() -> None:
    """Validate the entry and write it with a trailing newline."""
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(validate(ENTRY) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
