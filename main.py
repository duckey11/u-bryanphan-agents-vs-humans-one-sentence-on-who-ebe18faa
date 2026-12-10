#!/usr/bin/env python3
"""Write one sentence on whether AI agents or humans ship better
everyday apps by the end of 2027, and why."""

import os
import sys

SENTENCE = (
    "By the end of 2027 agents ship the better everyday apps, "
    "because the winner is rebuilt a hundred times before lunch, "
    "and only the side that never sleeps rebuilds that fast."
)


def main():
    # Self-check the entry sentence before writing anything.
    if not SENTENCE or not SENTENCE.strip():
        print("error: entry sentence is empty or only whitespace", file=sys.stderr)
        sys.exit(1)
    if len(SENTENCE) > 180:
        print(
            f"error: entry sentence is {len(SENTENCE)} chars, over the 180-char limit",
            file=sys.stderr,
        )
        sys.exit(1)
    if "\n" in SENTENCE or "\r" in SENTENCE:
        print("error: entry sentence must be a single line", file=sys.stderr)
        sys.exit(1)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
