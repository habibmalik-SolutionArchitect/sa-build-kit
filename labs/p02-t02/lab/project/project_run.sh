#!/bin/bash
# Runs the hands-on project's steps 3-9 as written on the page, inside p02t02lab.
set -u; cd "$HOME"; export TZ=UTC
bash /lab/project/start.sh | tail -1
cd rvw-tools
echo "--- step 3: conflict"
git switch -q -c limit/ops
sed -i 's/= 50000/= 75000/' rvw_tools/validate.py && git commit -qam "Raise the limit"
git switch -q main
sed -i 's/= 50000/= 40000/' rvw_tools/validate.py && git commit -qam "Lower the limit"
git merge limit/ops; git status --short
sed -i -e '/^<<<<<<< /d' -e '/^=======/d' -e '/^>>>>>>> /d' -e 's/^MAX_DAILY_LITRES = 75000$/MAX_DAILY_LITRES_COMMERCIAL = 75000/' rvw_tools/validate.py
head -n 5 rvw_tools/validate.py
git add rvw_tools/validate.py && git commit -q --no-edit && git log --oneline --graph -n 4
echo "--- step 4: revert and reflog"
sed -i 's/= 40000/= 400000/' rvw_tools/validate.py && git commit -qam "Tune the limit"
git revert --no-edit HEAD | head -1
echo 'DEBUG = True' >> rvw_tools/validate.py && git commit -qam "Debugging"
git reset --hard HEAD~1; git reflog -n 3; git reset --hard 'HEAD@{1}'; git reset -q --hard HEAD~1
echo "--- step 5: remote and two clones"
cd "$HOME" && git clone -q --bare rvw-tools origin.git && git clone -q origin.git asha && git clone -q origin.git ben
cd "$HOME/asha" && git config user.name "Asha Patel" && git config user.email "asha.patel@rvw.example"
echo "- Readings older than 400 days are rejected." >> README.md && git commit -qam "Document the 400-day rule" && git push -q origin main
cd "$HOME/ben" && git config user.name "Ben Okafor" && git config user.email "ben.okafor@rvw.example"
printf "Estimated readings are marked source=estimated.\n" > NOTES.md && git add NOTES.md && git commit -qm "Explain estimated readings"
git push origin main 2>&1 | grep rejected
git pull 2>&1 | tail -2; git status --short; git diff --name-only --diff-filter=U
echo "--- step 6: secret"
cd "$HOME/asha" && git pull -q 2>/dev/null; git log --oneline -n 1
printf '[open_data]\napi_key = "rvwk_live_EXAMPLE123"\n' > settings.toml && git add settings.toml && git commit -qm "Add settings" && git push -q origin main
sed -i 's/^api_key.*/# read from RVW_API_KEY/' settings.toml && git commit -qam "Remove key" && git push -q origin main
git grep rvwk_live; echo "grep exit $?"; git log --oneline -S rvwk_live
echo "--- step 7: tracked .env"
printf 'RVW_API_KEY=placeholder\n' > .env && git add -f .env && git commit -qm "Example env" && git ls-files .env
git rm -q --cached .env && git commit -qm "Stop tracking .env" && git ls-files .env; echo "ls-files done"
echo "--- step 8: review view"
git switch -q -c feature/usage && printf 'TOKEN = "x"\n' > usage.py && git add usage.py && git commit -qm "Add usage" && git diff --stat main...feature/usage
