#!/usr/bin/env python3
"""Entry for the make.fun bounty 'The Funniest Excuse for Missing a Meeting'.

Writes one funny one-sentence excuse, at most 20 words, to entry.txt
in the output directory.
"""
import os

LINE = "I set three alarms for this meeting and proudly defeated all three in my sleep."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
