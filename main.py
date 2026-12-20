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


def main():
    assert 1 <= len(LINE) <= 280, len(LINE)
    assert "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {path}: {len(LINE)} characters")
    print(LINE)


if __name__ == "__main__":
    main()
