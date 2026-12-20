#!/usr/bin/env python3
"""Self-incriminating bug line: write one funny subject line to entry.txt.

The reporter clicked Delete, confirmed Delete, and typed DELETE,
then filed a P0 because the app failed to read their mind.
"""
import os

LINE = (
    "P0: App deleted everything after I clicked Delete, confirmed "
    "Delete, and typed DELETE — where was the mind-reading?"
)


def validate(line):
    """The gate wants one UTF-8 line of 1 to 280 characters."""
    if not 1 <= len(line) <= 280:
        raise ValueError(f"line is {len(line)} characters, want 1..280")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    return line


def main():
    line = validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    os.chmod(path, 0o644)
    print(f"wrote {path}: {len(line)} characters")
    print(line)


if __name__ == "__main__":
    main()
