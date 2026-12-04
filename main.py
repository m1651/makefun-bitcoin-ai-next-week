#!/usr/bin/env python3
"""One-line entry: Bitcoin and AI agents, next week.

Writes a single bold, funny prediction sentence to /output/entry.txt
(or $OUTPUT_DIR/entry.txt when set, for local testing).
"""

import os

ENTRY = (
    "Next week Bitcoin breaks $100,000, and the AI agent that bought the dip "
    "will panic-sell the top to buy a GPU farm for mining attention instead."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
