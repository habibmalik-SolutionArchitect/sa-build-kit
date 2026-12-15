#!/bin/bash
# Creates rvw-tools with the page's first commit. Same names, dates and content give the same hash: eff7ba7.
set -e
git config --global init.defaultBranch main
git config --global pull.rebase true
git init rvw-tools && cd rvw-tools
git config user.name "Asha Patel" && git config user.email "asha.patel@rvw.example"
mkdir -p rvw_tools
printf '# rvw-tools\n\nCommand-line tools for Ribble Vale Water meter readings.\n' > README.md
printf '# Python\n__pycache__/\n.venv/\n# Local settings and secrets: never committed\n.env\n' > .gitignore
printf '* text=auto eol=lf\n' > .gitattributes
cat > rvw_tools/validate.py <<'EOF'
"""Validation rules for meter readings."""

MAX_DAILY_LITRES = 50000


def check_jump(previous: int, current: int, days: int) -> bool:
    """True if the rise per day is within the limit."""
    return (current - previous) <= MAX_DAILY_LITRES * days
EOF
git add .
GIT_AUTHOR_DATE="2026-12-15T09:00:00+00:00" GIT_COMMITTER_DATE="2026-12-15T09:00:00+00:00" \
  git commit -m "Start rvw-tools with a reading validation rule"
git log --oneline
