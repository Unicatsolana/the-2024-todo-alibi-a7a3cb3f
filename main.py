#!/usr/bin/env python3
"""Write the final one-line excuse to entry.txt.

Bounty: The 2024 TODO Alibi. The gate wants one UTF-8 line of
1-200 characters in entry.txt, so this script checks the entry
before it writes anything.
"""

import sys
from pathlib import Path

ENTRY = "It says 'fix later,' and I have followed that instruction perfectly since 2024. It is the only order from past me I have never disobeyed."


# Gate check: 1-200 characters, exactly one line, no edge spaces.
# A failed check raises before entry.txt is touched.
def check(text):
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing spaces")


def main():
    check(ENTRY)
    out_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"{len(ENTRY)} characters")
    print(f"wrote {target}")


if __name__ == "__main__":
    main()
