#!/usr/bin/env python3
"""Write a one-line sick-day excuse to the output file."""

import os
from pathlib import Path

LINE = "Can't come in — I strained my back hitting snooze, so my bed has adopted me as its emotional support human and won't sign my release."
MAX_LENGTH = 160
OUTPUT_MODE = 0o644


def validate(text):
    cleaned = text.strip()
    length = len(cleaned)
    if not 1 <= length <= MAX_LENGTH:
        raise ValueError(f"LINE must be 1-{MAX_LENGTH} characters, got {length}")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("LINE must be a single line")
    return cleaned


def render(text):
    return validate(text) + "\n"


def output_target():
    output_dir = Path("/output")
    return output_dir / "entry.txt" if output_dir.is_dir() else Path("./entry.txt")


def write_entry(target, payload):
    target.write_text(payload, encoding="utf-8", newline="\n")
    os.chmod(target, OUTPUT_MODE)


def main():
    write_entry(output_target(), render(LINE))


if __name__ == "__main__":
    main()
