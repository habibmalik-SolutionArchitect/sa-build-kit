#!/bin/bash
# P02-T02 re-run on the real GitHub repository, with branch protection on main (set by the owner in Settings).
# Writes c13_protect (rule, refused direct push, refused force push) and c14_pr (pull request, refused approval and merge).
# Usage: github_rerun.sh CLONE_DIR CAP_DIR OWNER/REPO
set -u
CLONE=$1; CAPDIR=$2; REPO=$3
cd "$CLONE"
OUT=/dev/null
cap() { OUT="$CAPDIR/$1.txt"; : > "$OUT"; }
run() { echo "asha \$ $*" >> "$OUT"; eval "$@" 2>&1 | grep -v -i 'push negotiation\|expected .acknowledgments' >> "$OUT"; echo >> "$OUT"; }

git fetch -q origin && git switch -q main && git reset -q --hard origin/main

cap c13_protect
run "gh api repos/$REPO/branches/main/protection --jq '{approvals: .required_pull_request_reviews.required_approving_review_count, dismiss_stale: .required_pull_request_reviews.dismiss_stale_reviews, admins_included: .enforce_admins.enabled, force_pushes: .allow_force_pushes.enabled}'"
echo 'DEBUG = True' >> rvw_tools/validate.py; git commit -qam "Quick fix straight to main"
run git log --oneline -n 2
run git push origin main
run git reset --hard origin/main
git commit -q --amend -m "Reword the last commit on main"
run git log --oneline -n 1
run git push --force origin main
run git reset --hard origin/main

cap c14_pr
run git switch -c docs/contributing
cat > CONTRIBUTING.md <<'EOF'
# Contributing

Work on a short-lived branch and open a pull request into main.
Say why in the description. Another developer must approve it before it merges.
EOF
git add CONTRIBUTING.md; git commit -qm "Add contribution guide"
run git push -u origin docs/contributing
cat > /tmp/pr_body.md <<'EOF'
Why: new joiners and suppliers ask how changes reach main. This writes down the
rule that branch protection already enforces.

What changed: CONTRIBUTING.md, four lines.

How to check: read it; try pushing to main directly, which is refused.

Risk: none. Documentation only.
EOF
run "gh api repos/$REPO/pulls -f title='Add contribution guide' -f head=docs/contributing -f base=main -F body=@/tmp/pr_body.md --jq '{number, state, url: .html_url}'"
PR=$(gh api "repos/$REPO/pulls?head=${REPO%%/*}:docs/contributing&state=open" --jq '.[0].number')
sleep 8
run "gh api repos/$REPO/pulls/$PR --jq '{commits, changed_files, additions, deletions, mergeable_state}'"
run "gh api repos/$REPO/pulls/$PR/reviews -f event=APPROVE -f body='Looks right to me.'"
run "gh api -X PUT repos/$REPO/pulls/$PR/merge -f merge_method=squash"
run "gh api repos/$REPO/pulls/1 --jq '{number, title, merged_at, merged_by: .merged_by.login, review_comments}'"
echo "PR=$PR"
