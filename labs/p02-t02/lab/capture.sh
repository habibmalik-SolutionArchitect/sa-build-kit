#!/bin/bash
# P02-T02 lab captures. Runs inside the p02t02lab image as the learner user.
# Usage: docker run --rm -v "$PWD/cap:/cap" -v "$PWD/lab:/lab:ro" p02t02lab bash /lab/capture.sh
# Fixed author and committer dates make every commit hash repeatable: a learner who uses the
# same names, dates and file contents gets the same hashes.
set -u
export GIT_CONFIG_NOSYSTEM=1 TZ=UTC
git config --global init.defaultBranch main
git config --global advice.detachedHead false
git config --global pull.rebase true
git config --global core.pager cat
cd "$HOME"

at() { export GIT_AUTHOR_DATE="2026-12-15T$1:00+00:00" GIT_COMMITTER_DATE="2026-12-15T$1:00+00:00"; }
who() { git config user.name "$1"; git config user.email "$2"; }
run() { echo "${PROMPT:-}\$ $*"; eval "$@" 2>&1; }
cap() { exec > "/cap/$1.txt"; }

# ---------------------------------------------------------------- 01 first commit and the object model
cap c01_init
run git init rvw-tools
cd rvw-tools
who "Asha Patel" "asha.patel@rvw.example"
mkdir -p rvw_tools
cat > README.md <<'EOF'
# rvw-tools

Command-line tools for Ribble Vale Water meter readings.
EOF
cat > .gitignore <<'EOF'
# Python
__pycache__/
.venv/
# Local settings and secrets: never committed
.env
EOF
cat > .gitattributes <<'EOF'
* text=auto eol=lf
EOF
cat > rvw_tools/validate.py <<'EOF'
"""Validation rules for meter readings."""

MAX_DAILY_LITRES = 50000


def check_jump(previous: int, current: int, days: int) -> bool:
    """True if the rise per day is within the limit."""
    return (current - previous) <= MAX_DAILY_LITRES * days
EOF
run git status --short
run git add .
run git status --short
at 09:00
run git commit -m '"Start rvw-tools with a reading validation rule"'
run git log --format=fuller
run git cat-file -t HEAD
run git cat-file -p HEAD
run git cat-file -p 'HEAD^{tree}'
run git cat-file -p 'HEAD:rvw_tools'
run git cat-file -p 'HEAD:README.md'
run cat .git/HEAD
run cat .git/refs/heads/main
run git count-objects -v

# ---------------------------------------------------------------- 02 SHA-256 repository (Git 3.0 default)
cap c02_sha256
cd "$HOME"
run git init --object-format=sha256 hash-demo
cd hash-demo
who "Asha Patel" "asha.patel@rvw.example"
cp ../rvw-tools/README.md .
git add README.md
at 09:00
git commit -qm "Start rvw-tools with a reading validation rule"
run git rev-parse HEAD
run git rev-parse --show-object-format
cd "$HOME/rvw-tools"
run git rev-parse HEAD

# ---------------------------------------------------------------- 03 branch, commit, fast-forward merge
cap c03_ff
run git switch -c docs/usage
cat >> README.md <<'EOF'

## Usage

    python -m rvw_tools.validate readings.csv
EOF
at 09:10
run git commit -am '"Document how to run the validator"'
run git branch -v
run git switch main
run git merge docs/usage
run git log --oneline --graph --all
run git branch -d docs/usage

# ---------------------------------------------------------------- 04 three-way merge
cap c04_threeway
run git switch -c feature/meter-replaced
cat >> rvw_tools/validate.py <<'EOF'


def allowed_to_fall(meter_replaced: bool) -> bool:
    """A reading may be lower than the last only after a meter replacement."""
    return meter_replaced
EOF
at 09:20
run git commit -am '"Allow a lower reading after a meter replacement"'
run git switch main
cat > CONTRIBUTING.md <<'EOF'
# Contributing

Work on a short-lived branch and open a pull request into main.
EOF
git add CONTRIBUTING.md
at 09:25
run git commit -m '"Add contribution guide"'
at 09:30
run git merge --no-edit feature/meter-replaced
run git log --oneline --graph --all
run git cat-file -p HEAD

# ---------------------------------------------------------------- 05 a conflict
cap c05_conflict
run git switch -c limit/ops
sed -i 's/MAX_DAILY_LITRES = 50000/MAX_DAILY_LITRES = 75000/' rvw_tools/validate.py
at 09:40
run git commit -am '"Raise the daily limit for large commercial meters"'
run git switch main
sed -i 's/MAX_DAILY_LITRES = 50000/MAX_DAILY_LITRES = 40000/' rvw_tools/validate.py
at 09:45
run git commit -am '"Lower the daily limit after the leakage review"'
at 09:50
run git merge limit/ops
run git status
run head -n 9 rvw_tools/validate.py
# resolve: keep the lower domestic limit and add a separate commercial one
python3 - <<'EOF'
import re
p = 'rvw_tools/validate.py'
s = open(p).read()
s = re.sub(r'<<<<<<< HEAD\n(.*?)=======\n(.*?)>>>>>>> limit/ops\n',
           'MAX_DAILY_LITRES = 40000\nMAX_DAILY_LITRES_COMMERCIAL = 75000\n', s, flags=re.S)
open(p, 'w').write(s)
EOF
run head -n 6 rvw_tools/validate.py
run git add rvw_tools/validate.py
run git commit --no-edit
run git log --oneline --graph -n 4

# ---------------------------------------------------------------- 06 rebase
cap c06_rebase
run git switch -c feature/csv-reader HEAD~1
cat > rvw_tools/reader.py <<'EOF'
"""Read meter readings from a CSV file."""
import csv


def read(path: str) -> list[dict]:
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))
EOF
git add rvw_tools/reader.py
at 10:00
run git commit -m '"Add a CSV reader"'
run git log --oneline --graph main feature/csv-reader -n 6
run git rebase main
run git log --oneline --graph main feature/csv-reader -n 6
run git switch main
run git merge --ff-only feature/csv-reader

# ---------------------------------------------------------------- 07 revert and reset
cap c07_revert_reset
sed -i 's/MAX_DAILY_LITRES = 40000/MAX_DAILY_LITRES = 400000/' rvw_tools/validate.py
at 10:10
run git commit -am '"Tune the daily limit"'
at 10:15
run git revert --no-edit HEAD
run git log --oneline -n 3
run git show --stat HEAD
echo 'DEBUG = True' >> rvw_tools/reader.py
at 10:20
run git commit -am '"Temporary debugging"'
run git reset --hard HEAD~1
run git log --oneline -n 2
run git reflog -n 4
run git reset --hard 'HEAD@{1}'
run git log --oneline -n 2
run git reset --hard HEAD~1

# ---------------------------------------------------------------- 08 a shared remote: push, rejected push, pull --rebase, force-with-lease
cap c08_remote
PROMPT=""; cd "$HOME"
run git clone --bare rvw-tools origin.git
run git clone -q origin.git alice
run git clone -q origin.git bob
cd "$HOME/alice"; who "Asha Patel" "asha.patel@rvw.example"; PROMPT="alice "
echo '- Readings older than 400 days are rejected.' >> README.md
at 11:00
run git commit -qam '"Document the 400-day rule"'
run git push origin main
cd "$HOME/bob"; who "Ben Okafor" "ben.okafor@rvw.example"; PROMPT="bob "
echo '- Estimated readings are marked with source=estimated.' >> CONTRIBUTING.md
at 11:05
run git commit -qam '"Explain estimated readings"'
run git push origin main
run git pull
run git log --oneline --graph -n 4
run git push origin main
PROMPT="alice "; cd "$HOME/alice"
run git fetch
echo 'Contact: integration@rvw.example' >> README.md
at 11:15
run git commit -qam '"Add a contact address"'
PROMPT="bob "; cd "$HOME/bob"
echo '- Smart-meter readings arrive every 30 minutes.' >> CONTRIBUTING.md
at 11:20
run git commit -qam '"Note smart-meter frequency"'
run git push origin main
PROMPT="alice "; cd "$HOME/alice"
run git push --force-with-lease origin main
run git pull
run git push origin main

# ---------------------------------------------------------------- 09 a secret in history
cap c09_secret
PROMPT="alice "; cd "$HOME/alice"
cat > settings.toml <<'EOF'
[open_data]
base_url = "https://opendata.rvw.example/v1"
api_key = "rvwk_live_7Qm2xR9vT4pL8sZ1"
EOF
git add settings.toml
at 12:00
run git commit -qm '"Add open-data settings"'
run git push -q origin main
sed -i 's/^api_key = .*/# api_key is read from the RVW_API_KEY environment variable/' settings.toml
at 12:05
run git commit -qam '"Remove API key from settings"'
run git push -q origin main
run git grep -n rvwk_live
run git log --oneline -S rvwk_live
run git show HEAD~1 -- settings.toml
PROMPT="bob "; cd "$HOME/bob"
run git pull -q
run git log --oneline -S rvwk_live

# ---------------------------------------------------------------- 10 rewrite history with git filter-repo; old clones keep the secret
cap c10_filter
PROMPT="admin "; cd "$HOME"
run git clone -q origin.git cleanup
cd cleanup
printf 'rvwk_live_7Qm2xR9vT4pL8sZ1==>***REMOVED***\n' > /tmp/replace.txt
run git filter-repo --replace-text /tmp/replace.txt --force
run git log --oneline -S rvwk_live
run git log --oneline -n 3
PROMPT="bob "; cd "$HOME/bob"
run git log --oneline -S rvwk_live
run git log --oneline -n 3

# ---------------------------------------------------------------- 11 .gitignore does not untrack a tracked file
cap c11_ignore
PROMPT="alice "; cd "$HOME/alice"
git switch -q -c chore/env
printf 'RVW_API_KEY=placeholder\n' > .env
run git check-ignore -v .env
run git status --short
run git add -f .env
at 12:30
run git commit -qm '"Add example environment file"'
printf 'RVW_API_KEY=rvwk_live_real_value_here\n' > .env
run git status --short
run git ls-files .env
run git rm --cached .env
at 12:35
run git commit -qm '"Stop tracking .env"'
run git status --short
run git ls-files .env

# ---------------------------------------------------------------- 12 what a reviewer sees
cap c12_review
PROMPT="bob "; cd "$HOME/bob"
git switch -q main
git pull -q
run git switch -c feature/average-usage
cat > rvw_tools/usage.py <<'EOF'
"""Average daily usage between two readings."""
import requests

TOKEN = "rvwk_live_9Hc4wP2nK7"


def average_daily_m3(previous: int, current: int, days: int) -> float:
    return (current - previous) / 1000 / days


def post_result(account: str, value: float) -> None:
    requests.post("https://opendata.rvw.example/v1/usage",
                  json={"account": account, "m3_per_day": value},
                  headers={"Authorization": f"Bearer {TOKEN}"})
EOF
git add rvw_tools/usage.py
at 13:00
git commit -qm "Add average daily usage"
run git log --oneline main..feature/average-usage
run git diff --stat main...feature/average-usage
run git diff main...feature/average-usage
