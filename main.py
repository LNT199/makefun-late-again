#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off.

Writes a single-line late excuse to the make.fun output directory.
"""

import os


def main():
    apology = "Sorry I'm late"
    culprit = "my calendar"
    mishap = "deleted the meeting"
    twist = "sent me a reminder for the meeting it deleted"

    excuse = f"{apology} \u2014 {culprit} {mishap}, then {twist}."
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(excuse)


if __name__ == "__main__":
    main()
