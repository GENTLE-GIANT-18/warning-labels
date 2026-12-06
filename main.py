"""Write this entry's text to /output/entry.txt.

The entry itself lives in entry.txt beside this program; this program
only copies it to the output path the harness scores, unchanged.
"""

import os
import sys


def read_entry() -> str:
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), encoding="utf-8") as f:
        return f.read()


def main() -> int:
    text = read_entry()
    if not text.strip():
        print("entry is empty", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} characters to /output/entry.txt")
    if not 1 <= len(text) <= 200:
        print("warning: entry outside the 1-200 character gate", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
