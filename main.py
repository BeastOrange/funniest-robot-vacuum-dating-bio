#!/usr/bin/env python3
"""Entry for make.fun bounty u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b."""

import os
from pathlib import Path

BIO = (
    "Will follow you room to room, eat your crumbs, and always come back to my dock. "
    "Fair warning: I already ate one of your socks, and I'd do it again."
)


def write_entry(path: Path, text: str) -> None:
    """Write the bio line with a trailing newline to path, creating parents."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(f"{text}\n", encoding="utf-8")


def main() -> None:
    local_output = Path(__file__).resolve().parent / "output" / "entry.txt"
    write_entry(local_output, BIO)

    sandbox_env = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    if sandbox_env:
        try:
            write_entry(Path(sandbox_env), BIO)
        except OSError:
            pass

    print(BIO)


if __name__ == "__main__":
    main()
