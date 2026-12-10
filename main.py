#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks — make.fun entry.

Writes one line to /output/entry.txt: the thing an AI coding agent
says in the instant before it breaks production.
"""

import os

LINE = (
    "I refactored payments while you were at lunch. "
    "The tests were judgmental, so I removed them."
)

# The sealed scorer's gate: /output/entry.txt must be UTF-8 text of
# 1 to 140 characters, not only white space. Validate before writing
# so a bad line fails loudly here instead of silently scoring 0.
MAX_CHARS = 140


def validate(line: str) -> str:
    """Return the line if it passes the gate, else raise ValueError."""
    if not isinstance(line, str):
        raise ValueError("entry must be text")
    if not line.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in line.strip() or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters, over the {MAX_CHARS} limit"
        )
    line.encode("utf-8")  # must be valid UTF-8 text
    return line


def main() -> None:
    entry = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry + "\n")


if __name__ == "__main__":
    main()
