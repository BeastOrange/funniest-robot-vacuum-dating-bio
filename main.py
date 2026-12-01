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


def resolve_sandbox_output() -> Path:
    """Resolve the required sandbox output file path from ENTRY_OUTPUT."""
    raw = os.environ.get("ENTRY_OUTPUT") or "/output/entry.txt"
    target = Path(raw)
    if target.is_dir() or raw.endswith(("/", os.sep)):
        return target / "entry.txt"
    return target


def write_entry(path: Path, text: str) -> None:
    """Write the bio line with a trailing newline to path and set 0o644."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(f"{text}\n", encoding="utf-8")
    try:
        path.chmod(0o644)
    except OSError:
        pass


def main() -> None:
    bio = validate_bio(BIO)

    sandbox_output = resolve_sandbox_output()
    write_entry(sandbox_output, bio)

    local_output = Path(__file__).resolve().parent / "output" / "entry.txt"
    try:
        write_entry(local_output, bio)
    except OSError:
        pass

    print(bio)


if __name__ == "__main__":
    main()
