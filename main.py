#!/usr/bin/env python3
"""Your Houseplant Writes Your Performance Review — one-line entry.

Writes exactly one funny line (1..200 characters) to /output/entry.txt:
the annual performance review a houseplant would file about its owner.
"""

import os

LINE = (
    "Rating: Needs Improvement. Vanishes for weeks, then over-waters "
    "out of guilt; key growth area is consistency — and I am, literally, "
    "the growth area."
)


def validate(line: str) -> str:
    """Assert the line satisfies the bounty constraints.

    Beyond the stated 1..200 single-line rule, this rejects tabs and
    doubled spaces so the filed review reads cleanly wherever it is
    displayed, and requires at least one word character so a line of
    pure punctuation cannot pass by accident.
    """
    assert isinstance(line, str), "line must be a string"
    assert "\n" not in line and "\r" not in line, "line must be a single line"
    assert "\t" not in line, "line must not contain tabs"
    assert "  " not in line, "line must not contain doubled spaces"
    assert line == line.strip(), "line must not have surrounding whitespace"
    assert 1 <= len(line) <= 200, f"line must be 1..200 chars, got {len(line)}"
    assert any(ch.isalnum() for ch in line), "line must contain a word character"
    return line


def main() -> None:
    line = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(line)
    print(f"({len(line)} characters)")


if __name__ == "__main__":
    main()
