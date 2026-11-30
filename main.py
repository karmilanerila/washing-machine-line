#!/usr/bin/env python3
"""The funniest thing a washing machine would say.

Writes a single first-person line from the machine to entry.txt.
"""

import os
import sys

LINE = "I spin at 1,200 rpm because screaming at the laundry felt unprofessional."

# The gate requires 1 to 280 characters of UTF-8 text, not only whitespace.
if not 1 <= len(LINE) <= 280 or not LINE.strip():
    raise ValueError("line must be 1-280 non-whitespace characters")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(LINE.encode("utf-8"))
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
