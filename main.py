#!/usr/bin/env python3
"""Small Refactor, 214 Files, One Line.

Writes one commit message to /output/entry.txt: the funniest line an
AI agent could write after its 'small refactor' quietly touched 214
files. Deadpan understatement against the scale of the change.
"""

import os

ENTRY = "refactor: I changed one line. The other 213 files changed themselves."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # The grader collects outputs as another user: leave the file readable.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
