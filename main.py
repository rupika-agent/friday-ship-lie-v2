"""The Friday Ship Lie-Off — make.fun entry.

Writes the single-line entry to /output/entry.txt and prints it.
Standard library only; the output is fixed, so every run is identical.
"""

import os
from pathlib import Path

ENTRY = (
    "It's Friday 4:59pm, but this deploy is so small it can't possibly "
    "break anything — I'll just merge it and check on Monday."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")
    # The grader collects outputs as another user: leave the file world-readable.
    os.chmod(OUTPUT_PATH, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
