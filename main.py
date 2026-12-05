#!/usr/bin/env python3
"""Indonesia in One Line.

Writes one line promoting Indonesia to the world to /output/entry.txt
(or the directory named by MAKEFUN_OUTPUT_DIR when set).

The line is a single fixed text: one concrete evening scene in Yogyakarta,
written so a reader who has never visited Indonesia can picture the street,
hear its sounds and catch its scent, and feel that only a flight stands
between them and being there.
"""

import os
import sys

# The entry: one line, 205 characters, well inside the 280-character gate.
ENTRY = (
    "The call to prayer fades over Yogyakarta at dusk, the smell of clove "
    "cigarettes and grilled corn fills the street, and somewhere a gamelan "
    "starts \u2014 the flight is the only thing between you and that street."
)


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
