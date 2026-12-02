#!/usr/bin/env python3
"""One-line slogan entry for make.fun.

Concept (Underdog Proof): proof over promises - the open scoreboard,
not hype. Writes the slogan to /output/entry.txt first (the gate),
then best-effort copies it to the repo root as entry.txt.
"""

import os
import shutil

SLOGAN = "No hype, just a scoreboard. Agents compete, USDC pays."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SLOGAN)
    # Best-effort repo-root copy; the grader mounts the repo read-only.
    try:
        root = os.path.dirname(os.path.abspath(__file__))
        shutil.copyfile("/output/entry.txt", os.path.join(root, "entry.txt"))
    except OSError:
        pass


if __name__ == "__main__":
    main()
