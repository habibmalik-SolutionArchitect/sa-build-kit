#!/bin/bash
# Runs the P02-T02 pull-request flow on the real GitHub repository rvw-tools and writes captures c13-c14.
# Usage: github_run.sh CLONE_DIR CAP_DIR OWNER/REPO
set -u
CLONE=$1; CAPDIR=$2; REPO=$3
cd "$CLONE"
OUT=/dev/null
cap() { OUT="$CAPDIR/$1.txt"; : > "$OUT"; }
run() { echo "asha \$ $*" >> "$OUT"; eval "$@" >> "$OUT" 2>&1; echo >> "$OUT"; }
at() { export GIT_AUTHOR_DATE="2026-12-15T$1:00+00:00" GIT_COMMITTER_DATE="2026-12-15T$1:00+00:00"; }

git config user.name "Asha Patel"; git config user.email "asha.patel@rvw.example"; git config pull.rebase true

# The page's first commit, as start.sh makes it (hash eff7ba7)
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
git add . ; at 09:00; git commit -qm "Start rvw-tools with a reading validation rule"

# ------------------------------------------------ c13: protect main, then try to push to it directly
cap c13_protect
run git log --oneline
run git push -u origin main
cat > protect.json <<'JSON'
{"required_pull_request_reviews": {"required_approving_review_count": 1, "dismiss_stale_reviews": true},
 "enforce_admins": true, "allow_force_pushes": false, "allow_deletions": false,
 "required_status_checks": null, "restrictions": null}
JSON
run cat protect.json
run "gh api -X PUT repos/$REPO/branches/main/protection --input protect.json --jq '{approvals: .required_pull_request_reviews.required_approving_review_count, admins_included: .enforce_admins.enabled, force_pushes: .allow_force_pushes.enabled, deletions: .allow_deletions.enabled}'"
rm protect.json
echo 'DEBUG = True' >> rvw_tools/validate.py; at 09:10; git commit -qam "Quick fix straight to main"
run git log --oneline -n 2
run git push origin main
run git reset --hard origin/main

# ------------------------------------------------ c14: branch, pull request, review rules
cap c14_pr
run git switch -c feature/meter-replaced
cat >> rvw_tools/validate.py <<'EOF'


def allowed_to_fall(meter_replaced: bool) -> bool:
    """A reading may be lower than the last only after a meter replacement."""
    return meter_replaced
EOF
mkdir -p tests
cat > tests/test_validate.py <<'EOF'
from rvw_tools.validate import allowed_to_fall


def test_fall_allowed_after_replacement():
    assert allowed_to_fall(meter_replaced=True)


def test_fall_refused_otherwise():
    assert not allowed_to_fall(meter_replaced=False)
EOF
git add . ; at 09:20; git commit -qm "Allow a lower reading after a meter replacement"
run git log --oneline main..feature/meter-replaced
run git push -u origin feature/meter-replaced
cat > /tmp/pr_body.md <<'EOF'
Why: a replaced meter starts again from zero, so its first reading is lower than
the old meter's last. The current rule rejects it, and 37 replacements last month
went to manual review.

What changed:
- rvw_tools/validate.py: allowed_to_fall(meter_replaced) returns True only for a
  replacement.
- Tests for both cases.

Not in this change: how a replacement is recorded (RVW-212, data model).

How to check: run the tests; try readings 98,000 then 120 with and without
meter_replaced.

Risk: low. The rule only relaxes a check when meter_replaced is true.
EOF
run "gh api repos/$REPO/pulls -f title='Allow a lower reading after a meter replacement' -f head=feature/meter-replaced -f base=main -F body=@/tmp/pr_body.md --jq '{number, state, head: .head.ref, base: .base.ref, url: .html_url}'"
PR=$(gh api "repos/$REPO/pulls?head=${REPO%%/*}:feature/meter-replaced" --jq '.[0].number')
sleep 5
run "gh api repos/$REPO/pulls/$PR --jq '{commits, changed_files, additions, deletions, mergeable_state}'"
run "gh api repos/$REPO/pulls/$PR/files --jq '.[] | \"\\(.status)  +\\(.additions) -\\(.deletions)  \\(.filename)\"'"
run "gh api repos/$REPO/pulls/$PR/reviews -f event=APPROVE -f body='Looks right to me.'"
run "gh api -X PUT repos/$REPO/pulls/$PR/merge -f merge_method=squash"
echo "PR=$PR"
