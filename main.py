#!/usr/bin/env python3
"""Write the one-line entry for The 2024 TODO Alibi to entry.txt."""
import os
import sys

ENTRY = "It says 'fix later,' and I have followed that instruction perfectly since 2024. It is the only order from past me I have never disobeyed."


def main() -> int:
    assert 1 <= len(ENTRY) <= 200, f"entry length {len(ENTRY)} outside 1-200"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    out_dir = sys.argv[1] if len(sys.argv) > 1 else "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
