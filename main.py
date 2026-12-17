#!/usr/bin/env python3
"""Write a one-line excuse for the last Christmas cookie."""

from pathlib import Path

ENTRY = "I only bit the last Christmas cookie to test the frosting, then had to eat the evidence."
MAX_CHARS = 120


def validate(line):
    """Return the stripped line, rejecting anything but one short line."""
    cleaned = line.strip()
    if not cleaned:
        raise ValueError("entry must not be empty")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(cleaned) <= MAX_CHARS:
        raise ValueError("entry must be 1-120 characters")
    return cleaned


def write_entry(line):
    """Write to /output/entry.txt, falling back to ./entry.txt."""
    payload = line + "\n"
    try:
        target = Path("/output/entry.txt")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(payload, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(payload, encoding="utf-8")


def main():
    line = validate(ENTRY)
    write_entry(line)
    print(line)


if __name__ == "__main__":
    main()
