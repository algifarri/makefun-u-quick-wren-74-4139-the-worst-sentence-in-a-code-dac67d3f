#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""The Worst Sentence in a Code Review — make.fun entry.

Writes a single line to /output/entry.txt: the most painful sentence
you could hear in a code review. The reviewer gives up on the actual
diff and reviews the commit message instead, because the pull request
promised a "small fix" and delivered 4,000 lines.

Deterministic, standard library only. No network, no input files,
no randomness, no environment secrets. The file holds the line
exactly, with no trailing newline, so the gate reads 105 characters.
"""

import os
from pathlib import Path

ENTRY = "Your PR is titled 'small fix' but the diff is 4,000 lines, so I just reviewed the commit message instead."
# 105 characters: inside the gate's 1-280 range. One line, no trailing newline.


def main() -> None:
    if not 1 <= len(ENTRY) <= 280:
        raise ValueError(f"entry is {len(ENTRY)} characters, outside 1-280")
    if not ENTRY.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
