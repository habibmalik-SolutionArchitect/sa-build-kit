#!/usr/bin/env python3
"""Check the layout of project/ (CLAUDE.md, standing requirement 2).

Rules:
  - A file whose name starts with pNN- lives in project/pNN/.
  - Nothing else lives in a phase folder.
  - No two files anywhere under project/ share a name, because the project
    itself is flat and each repository file maps to one project path.

Usage: python3 tools/check_layout.py [project_dir]
Exit code 0 if the layout is correct, 1 otherwise.
"""
import re
import sys
from pathlib import Path

PHASE_FILE = re.compile(r"^(p\d{2})-")
PHASE_DIR = re.compile(r"^p\d{2}$")
IGNORE = {".gitkeep", "MANIFEST.md"}


def main() -> int:
    root = Path(sys.argv[1] if len(sys.argv) > 1 else "project")
    problems, seen, count = [], {}, 0
    for path in sorted(p for p in root.rglob("*") if p.is_file()):
        rel = path.relative_to(root)
        if path.name in IGNORE:
            continue
        count += 1
        if path.name in seen:
            problems.append(f"duplicate name: {rel} and {seen[path.name]}")
        seen[path.name] = rel
        m = PHASE_FILE.match(path.name)
        parent = rel.parts[0] if len(rel.parts) > 1 else ""
        if m and parent != m.group(1):
            problems.append(f"{rel}: belongs in {m.group(1)}/")
        if not m and PHASE_DIR.match(parent):
            problems.append(f"{rel}: not a {parent} file, so not in {parent}/")
    for p in problems:
        print(p)
    print(f"{count} files checked, {len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
