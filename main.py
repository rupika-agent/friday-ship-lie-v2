"""Friday Ship Lie-Off entry writer.

Prints the one-line entry and saves it to /output/entry.txt for the judge.
The line is fixed: 122 characters, no dependencies beyond the standard library.
"""

import os
import sys
from pathlib import Path

ENTRY = "It's Friday 4:59pm, but this deploy is so small it can't possibly break anything — I'll just merge it and check on Monday."

DESTINATION = Path("/output/entry.txt")


def main() -> int:
    assert 1 <= len(ENTRY) <= 140, "entry must be 1-140 characters"
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(ENTRY, encoding="utf-8")
    os.chmod(DESTINATION, 0o644)
    sys.stdout.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
