#!/usr/bin/env python3
"""Write one sentence on whether AI agents or humans ship better
everyday apps by the end of 2027, and why."""

import os

SENTENCE = (
    "By the end of 2027 agents ship the better everyday apps, "
    "because the winner is rebuilt a hundred times before lunch, "
    "and only the side that never sleeps rebuilds that fast."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
