"""Write the pillow's midnight text as a single validated line.

The entry is a fixed, deterministic string. Running this module writes
it, followed by one newline, to ``entry.txt`` inside the directory named
by the ``MAKEFUN_OUTPUT_DIR`` environment variable, falling back to
``/output`` when that variable is not set.
"""

import os
from pathlib import Path

ENTRY = (
    "one more kick to the floor and i'm telling the rug "
    "every secret you've whispered into me"
)
MAX_ENTRY_LENGTH = 140
OUTPUT_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"


def validate_entry(text: str) -> str:
    """Return ``text`` unchanged, or raise if it breaks the entry rules.

    A valid entry is non-empty, occupies exactly one line, and is at
    most ``MAX_ENTRY_LENGTH`` characters long.
    """
    if not text:
        raise ValueError("entry must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_ENTRY_LENGTH:
        raise ValueError(
            f"entry is {len(text)} characters, over the "
            f"{MAX_ENTRY_LENGTH} character limit"
        )
    return text


def output_path() -> Path:
    """Resolve where ``entry.txt`` should be written."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTPUT_DIR
    return Path(directory) / OUTPUT_FILENAME


def main() -> None:
    """Validate the entry and write it with a trailing newline."""
    entry = validate_entry(ENTRY)
    destination = output_path()
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(entry + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
