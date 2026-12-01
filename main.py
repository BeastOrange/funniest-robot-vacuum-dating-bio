#!/usr/bin/env python3
"""Entry for make.fun bounty u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b."""

import os
from pathlib import Path

BIO = (
    "Will follow you room to room, eat your crumbs, and always come back to my dock. "
    "Fair warning: I already ate one of your socks, and I'd do it again."
)


def validate_bio(text: str) -> str:
    """Validate that the bio is a single line between 1 and 160 characters."""
    line = text.rstrip("\n")
    if "\n" in line or not 1 <= len(line) <= 160:
        raise ValueError(
            f"Bio must be a single line of 1 to 160 characters (got {len(line)})."
        )
    return line


def write_entry(path: Path, text: str) -> None:
    """Write the bio line with a trailing newline to path, creating parents."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(f"{text}\n", encoding="utf-8")


def main() -> None:
    bio = validate_bio(BIO)
    local_output = Path(__file__).resolve().parent / "output" / "entry.txt"
    write_entry(local_output, bio)

    sandbox_env = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    if sandbox_env:
        try:
            write_entry(Path(sandbox_env), bio)
        except OSError:
            pass

    print(bio)


if __name__ == "__main__":
    main()
