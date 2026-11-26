#!/usr/bin/env python3
"""Self-checkout one-liner entry.

Writes the entry line to output/entry.txt and prints it to stdout.
Python 3 standard library only. Deterministic: byte-identical every run.
"""

import os
import sys

ENTRY = "Twelve yogurts and no meals. I scan a thousand carts a day, and yours is the first that made me feel lonely."

# Contest cap is 200 characters; this entry is 108.
assert len(ENTRY) <= 200, "entry exceeds the 200-character limit"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
