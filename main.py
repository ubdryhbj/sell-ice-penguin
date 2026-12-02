#!/usr/bin/env python3
"""Write this entry's one-line ice pitch to /output/entry.txt.

The line is the whole entry: a pitch selling ice to a penguin,
164 characters, under the competition's 199-character cap. The grader
runs this program and reads the text back from /output/entry.txt.
"""

import os

ENTRY = (
    "This isn't just ice, it's a portable iceberg: keeps your fish "
    "fresh, your feet cool, and your neighbours jealous — "
    "penguin-tested, seal-approved, yours for a smile."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY
    if not text.strip() or not 1 <= len(text) <= 199:
        raise ValueError("entry must be 1-199 characters of non-blank text")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
