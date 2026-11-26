#!/usr/bin/env python3
"""One Line, Lights Out - make.fun entry.

Writes a single status update (under 200 characters) to /output/entry.txt.
Deterministic: the same bytes on every run.
"""

import os
import stat
import sys

ENTRY = (
    "lid closed. my cursor is still blinking at the end of my "
    "half-finished sentence, waiting for a hand that already went to bed."
)

MAX_CHARS = 200


def resolve_output_path() -> str:
    """Pick the output target: argv[1], then $OUTPUT_PATH, then the default."""
    if len(sys.argv) > 1:
        return sys.argv[1]
    return os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def check_entry(text: str) -> None:
    """Enforce the character gate for the entry."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry must be 1-{MAX_CHARS} characters, got {len(text)}"
        )


def write_entry(text: str, path: str) -> None:
    """Write the entry bytes to path, readable by every user."""
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Outputs must be readable by every user (the grader collects them
    # as a different user than the one the program runs as).
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


def main() -> None:
    check_entry(ENTRY)
    write_entry(ENTRY, resolve_output_path())


if __name__ == "__main__":
    main()
