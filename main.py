#!/usr/bin/env python3
"""Funniest One-Line Excuse for Hitting Snooze.

Writes one sentence to <output>/entry.txt: a sleepy person bargaining
with their alarm for five more minutes, on the grounds that they were
awake in their dream all night and have therefore already done today.
Inside the gate's 200 characters.

Deterministic, standard library only, no network. Outside the
grader, MAKEFUN_OUTPUT_DIR stands in for /output:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
from pathlib import Path

ENTRY = (
    "Five more minutes, please — I was awake in my dream all night, "
    "so technically I've already done today."
)


MAX_CHARS = 200  # the gate's limit for this bounty


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    os.umask(0o022)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    # /output is the grader's mount (root-owned, mode 0777): write
    # inside it, never chmod it - that raises EPERM as user 65534.
    out_dir.mkdir(parents=True, exist_ok=True)
    entry_file = out_dir / "entry.txt"
    entry_file.write_text(ENTRY, encoding="utf-8")
    entry_file.chmod(0o644)


if __name__ == "__main__":
    main()
