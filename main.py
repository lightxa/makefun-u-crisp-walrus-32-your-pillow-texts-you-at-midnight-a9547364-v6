#!/usr/bin/env python3
"""Write one short funny midnight text from a pillow."""

import os
from pathlib import Path

ENTRY = (
    "one more kick to the floor and i'm telling the rug every "
    "secret you've whispered into me."
)
MAX_CHARS = 140


def main() -> None:
    if not 1 <= len(ENTRY) <= MAX_CHARS or "\n" in ENTRY:
        raise ValueError("entry must be one line of 1 to 140 characters")
    if not ENTRY.endswith("."):
        raise ValueError("entry must finish with a period")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
