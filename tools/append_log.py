#!/usr/bin/env python3
"""Append entries to build_log.md without touching anything already in it.

Usage: python3 tools/append_log.py ENTRIES.md [build_log.md]

ENTRIES.md holds one or more complete entries, each starting with "## YYYY-MM-DD · ".
The script appends them after exactly one blank line. Before writing, it checks that
the log ends in a newline and that every entry starts with a dated heading. After
writing, it checks that the old bytes are an exact prefix of the new file, and
prints the old and new SHA-256 and the entry counts.
"""
import hashlib
import re
import sys
from pathlib import Path

HEADING = re.compile(r"^## \d{4}-\d{2}-\d{2} · ", re.M)


def sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def main() -> int:
    if len(sys.argv) not in (2, 3):
        print(__doc__)
        return 2
    entries_path = Path(sys.argv[1])
    log_path = Path(sys.argv[2] if len(sys.argv) == 3 else "build_log.md")

    old = log_path.read_bytes()
    add = entries_path.read_text(encoding="utf-8").strip("\n") + "\n"

    if not old.endswith(b"\n"):
        print("refused: the log does not end with a newline")
        return 1
    if not add.startswith("## "):
        print("refused: the entries must start with a '## YYYY-MM-DD · ' heading")
        return 1
    for line in add.splitlines():
        if line.startswith("## ") and not HEADING.match(line):
            print(f"refused: bad heading: {line}")
            return 1

    sep = b"" if old.endswith(b"\n\n") else b"\n"
    new = old + sep + add.encode("utf-8")

    if not new.startswith(old):
        print("refused: existing text would change")
        return 1

    before = len(HEADING.findall(old.decode("utf-8")))
    log_path.write_bytes(new)
    after = len(HEADING.findall(new.decode("utf-8")))
    print(f"old  {len(old):>8} bytes  sha256 {sha(old)}")
    print(f"new  {len(new):>8} bytes  sha256 {sha(new)}")
    print(f"prefix unchanged: {new[:len(old)] == old}")
    print(f"dated entries: {before} -> {after} (+{after - before})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
