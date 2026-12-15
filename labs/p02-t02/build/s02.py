from kit import *

S02 = '''<p>Every change to software an architect is responsible for passes through version control: application code, infrastructure definitions (P07), API specifications (P02-T09), architecture decision records, even diagrams kept as text. The repository is the record of what changed, who changed it and why, and the pull request is where a second person checks it before it counts. That makes Git practice an architecture concern: branching strategy decides how often work is integrated and how risky each release is, review rules decide what reaches production unexamined, and repository hygiene decides whether a password typed once becomes a breach.</p>
<p>The failures are concrete. A team on long-lived branches spends the week before each release untangling conflicts; a hotfix applied only to a release branch reappears as a bug two months later; an API key committed and "deleted" sits in every clone and on every build server until someone finds it. An architect who can read a repository's history, review a pull request usefully and say why a secret must be rotated rather than deleted is the person who prevents those failures.</p>
'''

S03 = '''<ol>
<li><strong>How long do branches live before they reach main?</strong> Integration risk grows with the time apart.</li>
<li><strong>Can anything reach main without a second person seeing it?</strong> Direct pushes to the main branch are the usual gap.</li>
<li><strong>Is main always in a state that could be released?</strong> If not, every release is a project of its own.</li>
<li><strong>Where do secrets live, and what happens when one is committed?</strong> The answer should be "a secret store" and "we rotate it", not "we delete it".</li>
<li><strong>Can we tell, a year from now, why this line changed?</strong> Commit messages and PR descriptions are the only record of intent.</li>
</ol>
<p>The beginner's mistake is to treat Git as a backup tool and pull requests as a formality. Experienced architects treat the repository as the system of record for change, and design the workflow around small, reviewed, frequently integrated changes.</p>
<div class="callout frame" id="expert-frame"><div class="clabel">Expert frame</div>
<p>A repository is a ledger in which every page is sealed with a fingerprint of everything before it. You can add pages, and you can add a page that cancels an earlier one (a revert), but you cannot quietly alter an old page, because every later seal would stop matching. Each clone is a full copy of the ledger.</p>
<p class="limit"><b>Where the analogy breaks:</b> a ledger's copies are controlled; a repository's are not. Anyone who has ever cloned it keeps every page, including one with a password on it, and no rewrite of your copy reaches theirs.</p>
</div>
'''

S04 = '''<h3 id="ex-pr">Writing a pull request someone can review</h3>
<p>Asha opens a pull request for her branch that adds the rule allowing a lower reading after a meter replacement. The description is what the reviewer reads first; it should let them judge the change without asking. This one was opened on GitHub as pull request 1 in the real repository (<a href="#c-pr">Pull requests and code review, Section 01</a>).</p>
''' + block('Pull request description · rvw-tools pull request 1 on GitHub · real, 15 Dec 2026', 'markdown', from_text('''## Allow a lower reading after a meter replacement

Why: a replaced meter starts again from zero, so its first reading is lower than
the old meter's last. The current rule rejects it, and about 900 replacements last
month went to manual review.

What changed:
- rvw_tools/validate.py: allowed_to_fall(meter_replaced) returns True only for a
  replacement.
- Tests for both cases.

Not in this change: how a replacement is recorded (RVW-212, data model).

How to check: run the tests; try readings 98,000 then 120 with and without
meter_replaced.

Risk: low. The rule only relaxes a check when meter_replaced is true.''', marks={'Why:': 1, 'Not in this change:': 2, 'How to check:': 3, 'Risk:': 4}, all_out=True)) + \
    mtable([
        (1, '<code>Why</code>', 'The reason, with evidence. A reviewer who knows why can judge whether this is the right change, not just whether it works'),
        (2, '<code>Not in this change</code>', 'Scope stated, so the reviewer does not ask for it and the PR stays small. The ticket reference keeps the trail'),
        (3, '<code>How to check</code>', 'Exactly how to see it working, including a case that should still be refused'),
        (4, '<code>Risk</code>', 'The author\'s own judgement, which the reviewer can challenge'),
    ]) + '''

<h3 id="ex-review">Reviewing someone else's change</h3>
<p>Ben's branch, captured in <a href="#c-pr">Pull requests and code review</a>, adds an average-usage calculation and posts the result to RVW's open-data service. Reading the diff as a reviewer gives these comments, in the order they matter.</p>
''' + table(['Line', 'Comment', 'Blocking?'], [
    ['<code>TOKEN = "rvwk_live_9Hc4wP2nK7"</code>', 'This is a live credential, and it is now in the branch\'s history even if the line is removed. Please treat it as leaked: ask for it to be revoked and replaced today, read the new one from the <code>RVW_API_KEY</code> environment variable, and keep any local value in <code>.env</code>, which <code>.gitignore</code> already excludes. I have not approved until the old key is revoked.', 'Yes'],
    ['<code>/ days</code>', 'Two readings on the same day give <code>days = 0</code> and a <code>ZeroDivisionError</code>. What should the function return then? A test for that case would settle it.', 'Yes'],
    ['<code>-&gt; float</code>, <code>/ 1000</code>', 'RVW\'s data model keeps quantities as whole litres and shows m³ only for display, so a binary float here can print 0.30000000000000004. Could this return integer litres per day, or a <code>Decimal</code>, and leave formatting to the caller? (P02-T04 covers why.)', 'Yes'],
    ['<code>requests.post(…)</code>', 'No timeout, so a slow service hangs this for ever, and the response status is never checked. Suggest <code>timeout=10</code> and <code>raise_for_status()</code> (P02-T06).', 'Yes'],
    ['Whole PR', 'No tests. One for a normal pair of readings and one for same-day readings would cover it.', 'Yes'],
    ['Function name', 'nit: <code>average_daily_m3</code> reads well. Could <code>post_result</code> say what it posts, such as <code>publish_usage</code>?', 'No'],
]) + '''
<p>Each comment names the line, says what is wrong and why, and proposes a fix or asks a question. The first comment does not ask Ben to delete the token: by the time a reviewer sees it, it has been pushed, so it must be revoked. A useful review is also bounded: six comments on a 14-line change is a lot, and the order tells the author what to fix first.</p>

<h3 id="ex-leak">Responding to a committed secret</h3>
<p>The same day, the security team's scan reports the open-data key Asha committed to <code>settings.toml</code> at 12:00 and removed at 12:05. The response, as a timeline an architect could put in a runbook:</p>
''' + table(['Time', 'Action', 'Why in this order'], [
    ['12:40', 'Revoke the key in the open-data service and issue a new one; store it in the team\'s secret store (P04-T11), not in a file', 'Until it is revoked, every copy of the history is a working key'],
    ['12:50', 'Deploy the new key to the services that use it, through the environment, and confirm they work', 'Revoking first may break something; that is the price of a leak, and it is smaller than misuse'],
    ['13:00', 'Read the open-data service\'s access log for the old key since 12:00', 'To know whether it was used by anyone else, which decides whether this is a security incident'],
    ['13:30', 'Decide whether to rewrite history. Here: no; the key is useless and every clone would have to be replaced', 'Rewriting is disruptive and incomplete; it is worth it when the content itself is sensitive, such as personal data'],
    ['Next day', 'Turn on push protection; add a secret scanner to the pull request checks (P07-T06); write a short note of what happened', 'Prevention, and a record for the next person'],
]) + '''
<p>The order matters more than the speed. Teams that start by rewriting history spend an afternoon on it while the key still works.</p>
'''

S05 = '''<ol>
<li><strong>Default to trunk-based development:</strong> short-lived branches (merged within a day or two), pull requests into <code>main</code>, and feature flags for unfinished work.</li>
<li><strong>Add a release branch only for a stated reason,</strong> such as customers running several versions at once. Write down how fixes reach both the release branch and <code>main</code>.</li>
<li><strong>Protect <code>main</code>:</strong> no direct pushes, at least one approving review, and the automated checks passing (configured in P07).</li>
<li><strong>Choose one way to merge pull requests</strong> (see <a href="#compare">the comparison</a>): squash merges for small branches are a common default.</li>
<li><strong>Agree what a PR should look like:</strong> one purpose, a description that says why, and a size a reviewer can read properly in one sitting.</li>
<li><strong>Write it down</strong> in <code>CONTRIBUTING.md</code> in the repository, so new joiners and suppliers follow the same rules.</li>
</ol>
<p><em>Worked:</em> RVW's integration team has 8 developers, each merging about two changes a day, so <code>main</code> receives about 16 commits a day. A branch that lives for one day must be reconciled with about 16 other changes; one that lives for 10 working days must be reconciled with about 160, written by people who have since moved on to other work. The conflicts are not ten times bigger in a simple way: they are harder to understand, because the context has gone cold. That arithmetic, not taste, is why trunk-based development is the default.</p>
'''

S06 = fcard('f-force', 'A colleague\'s commits disappear from main after a push', 'Silent',
            '<p>Work that was merged yesterday is missing from <code>main</code>. Nobody reverted it, and the history shows no trace of it.</p>',
            '<p>Someone\'s push was rejected because <code>main</code> had moved on, and they used <code>git push --force</code> to get past the rejection. The remote branch was set to their history, which did not contain the other commits.</p>',
            '<p>The missing commits are still in the clone of the person who wrote them, and often in the hosting service\'s activity log. <code>git reflog show origin/main</code> in the force-pusher\'s clone shows "update by push" at the moment it happened; on GitHub, the repository\'s Activity view (and any open pull request) records a force push and the commit it replaced.</p>',
            '<p>Push the missing commits again from a clone that has them, or copy them onto <code>main</code> with <code>git cherry-pick</code>, which applies a commit\'s change as a new commit on the current branch.</p>',
            '<p>Branch protection that forbids force pushes to <code>main</code>. For your own branches, use <code>--force-with-lease</code>, which refuses when someone else has pushed, as the lab showed, together with <code>--force-if-includes</code> (Git 2.30 and later), which stops an editor\'s background fetch from defeating the lease.</p>') + \
    fcard('f-resolve', 'A merged change silently undoes someone else\'s fix', 'Silent',
          '<p>A bug fixed last week is back. The fix\'s commit is still in history, and nobody reverted it.</p>',
          '<p>A conflict was resolved by taking one side wholesale ("keep mine"), which dropped the other side\'s lines. The merge commit records the result, not the intention, and the tests did not cover the fix.</p>',
          '<p><code>git log --full-history -p -- &lt;file&gt;</code> lists the fix\'s commit (plain <code>git log -- &lt;file&gt;</code> hides it, because the merge matches one parent); <code>git show --remerge-diff</code> on the merge commit (Git 2.36 and later), or <code>git diff &lt;merge&gt;^2 &lt;merge&gt; -- &lt;file&gt;</code>, shows the fix\'s lines removed. Plain <code>git show</code> on a merge shows nothing for a side taken whole.</p>',
          '<p>Re-apply the fix in a new commit, with a test that fails without it.</p>',
          '<p>Treat conflicts as decisions: resolve with the other author where possible, and make every fix carry a test so a lost fix fails the build.</p>') + \
    fcard('f-tracked', 'A file listed in .gitignore keeps appearing in commits', 'Gradual',
          '<p>Developers\' local <code>.env</code> changes, including real keys, show up in <code>git status</code> and slip into commits, even though <code>.gitignore</code> lists <code>.env</code>.</p>',
          '<p>The file was committed once (forced with <code>git add -f</code>, or before the ignore rule existed). <code>.gitignore</code> only affects untracked files; a tracked file stays tracked.</p>',
          '<p><code>git ls-files .env</code> prints the name, so Git is tracking it; <code>git check-ignore -v --no-index .env</code> confirms the rule exists (without <code>--no-index</code> it says nothing about a tracked file).</p>',
          '<p><code>git rm --cached .env</code> stops tracking it without deleting your copy, then commit. Warn the team first: when they pull this commit Git deletes their <code>.env</code>, so they should copy it aside (or recreate it from <code>.env.example</code>). Any real value it ever held must be rotated.</p>',
          '<p>Commit a <code>.env.example</code> with placeholder values instead, and keep the real file out of the repository from the start.</p>') + \
    block('A tracked .env, then untracked · real capture, 15 Dec 2026', 'shell',
          cap('c11_ignore.txt', marks={'.gitignore:5:.env': 1, 'git add -f .env': 2, ' M .env': 3, "rm '.env'": 4})) + \
    mtable([
        (1, '<code>.gitignore:5:.env</code>', 'The rule on line 5 of <code>.gitignore</code> matches, so <code>git status</code> shows nothing'),
        (2, '<code>git add -f</code>', 'Forcing the add tracks it anyway'),
        (3, '<code> M .env</code>', 'Now every edit, including a real key, appears as a change to commit'),
        (4, '<code>git rm --cached</code>', 'Removed from tracking, kept on disk; afterwards <code>git ls-files .env</code> prints nothing'),
    ]) + \
    fcard('f-lost', 'A morning\'s work vanishes after "cleaning up" a branch', 'Loud',
          '<p>After <code>git reset --hard</code> to tidy a branch, recent commits are gone from <code>git log</code>.</p>',
          '<p>Reset moved the branch pointer back; the commits still exist, unreferenced, in the local clone.</p>',
          '<p><code>git reflog</code> lists every position HEAD has had, with the hash of each lost commit.</p>',
          '<p><code>git reset --hard HEAD@{n}</code>, or <code>git branch rescue &lt;hash&gt;</code> to keep them on a new branch. Edits that were never committed cannot be recovered this way.</p>',
          '<p>Commit and push work in progress to your own branch often; use revert, not reset, for anything shared.</p>')

S07 = ap('Integration deferred', 'Long-lived feature branches',
         'keeping work apart until it is finished avoids disturbing everyone else.',
         'the work is not apart, only unintegrated. In the worked example a 10-day branch meets about 160 other changes at merge time, against 16 for a one-day branch, and the release week becomes a merge week. Conflicts found late are resolved by whoever is still available, not whoever understands them.',
         'merge small changes daily behind feature flags; keep only release branches that have a stated reason and a written rule for carrying fixes back to <code>main</code>.') + \
    ap('Review as a formality', 'Large pull requests approved in minutes',
       'a senior developer\'s approval means the change has been checked.',
       'a 1,500-line PR approved after 20 minutes was read at 75 lines a minute, if it was read at all. The reviewer comments on names and spacing and misses the hard-coded key on line 900. The approval adds false confidence to the record.',
       'one purpose per PR and a size limit the team agrees (a few hundred changed lines is common); split refactoring from behaviour changes; automate style so reviewers spend their attention on design, correctness and security.') + \
    ap('Repository as file share', 'Committing data files, binaries and build output',
       'the repository is backed up and everyone has access, so it is a convenient place for everything.',
       'every clone carries every version of every file for ever. A 200 MB meter-readings extract committed weekly for a year can add over 10 GB to the history (52 × 200 MB) unless the files compress well; clones and builds slow down for everyone; and an extract with customer names and addresses is personal data copied to every laptop, which cannot be erased without rewriting history.',
       'keep source, configuration and documentation in Git; put data in storage built for it (P03), build artefacts in a package or image registry (P07), and generate everything else.')

S08 = '''<p>Two tasks come up repeatedly: assessing how a team works with Git, as part of a design review or supplier assurance, and investigating the history of a change after an incident.</p>
<ol class="diag">
<li><p class="dq">Can anything reach main without review?</p>The hosting service's branch protection settings for <code>main</code>; recent commits on <code>main</code> without a linked PR<p class="dread"><b>Judge:</b> direct pushes and force pushes blocked; at least one approval; checks required. Any exception should be named and justified.</p></li>
<li><p class="dq">How long do branches live?</p><code>git for-each-ref --sort=committerdate --format=\'%(committerdate:relative) %(refname:short)\' refs/remotes</code> for the age of open branches; PR open-to-merge times<p class="dread"><b>Judge:</b> most branches merged within a day or two. Branches weeks old are integration risk.</p></li>
<li><p class="dq">Have secrets ever been committed?</p>A secret scanner over the full history, or <code>git log -S</code> for known key prefixes; the hosting service's secret-scanning alerts<p class="dread"><b>Judge:</b> any hit is an unrotated credential until proved otherwise. Ask for evidence of rotation, not of deletion.</p></li>
<li><p class="dq">Is the repository's content appropriate?</p><code>git count-objects -vH</code> for size; the largest blobs in history; <code>.gitignore</code> and <code>.gitattributes</code><p class="dread"><b>Judge:</b> no data extracts, binaries or build output; ignore rules for local settings; line endings fixed.</p></li>
<li><p class="dq">Who changed this line, and why?</p><code>git log -p -- path</code>, <code>git blame path</code> (who last changed each line), <code>git log -S "text"</code><p class="dread"><b>Read:</b> the commit message and its linked PR give the reason. A history full of "fix" and "wip" cannot answer the question, which is itself a finding.</p></li>
<li><p class="dq">What exactly was released?</p>Tags (named, fixed pointers to commits, for example <code>v1.4.0</code>) and the commit a deployment reports<p class="dread"><b>Judge:</b> every release traceable to one commit, so a fix can be made against exactly what is running.</p></li>
</ol>
'''

S09 = '''<p><strong>Security.</strong> Anyone with read access to a repository has its whole history, so access to source code should be granted like access to any other system, and removed when people leave. Secrets never belong in a repository; when one is committed, revoke it first (<a href="#ex-leak">Section 04</a>). GitHub's push protection blocks known secret formats at push time: it is on by default for public repositories, while private repositories need GitHub Secret Protection. Commits can also be signed, so that a hosting service can show which were made by a verified identity; P07-T06 covers signing with the rest of the software supply chain. A repository's content is also an input to tools that act on it, including AI coding assistants (P02-T11).</p>
<p><strong>Cost.</strong> Git itself is free. GitHub Free includes unlimited private repositories, but required reviews and protected branches on private repositories need GitHub Team (GitHub Pro for a personal account) at US$4 per user a month: for a 25-person team, US$100 (about £76.92) a month, £923 a year. GitHub Secret Protection costs US$19 per active committer a month: for the same 25 people, US$475, about £365 a month or £4,385 a year (prices from GitHub, 15 December 2026, at £1 = US$1.30, illustrative). Against that, one leaked production credential can mean an emergency rotation across several systems, an investigation and, if personal data was exposed, a notifiable breach.</p>
<p><strong>Compliance.</strong> Personal data committed to a repository is copied into every clone and cannot practically be erased, which conflicts with the UK GDPR's (the UK's data protection law) principles of data minimisation and storage limitation and with a data subject's right to erasure. Use synthetic test data, as RVW's sample data set does. Cyber Essentials (the UK government-backed baseline security certification) requires that administrative access is controlled and that software is kept up to date; for source code that means managed access to the hosting service and multi-factor authentication for every account that can push.</p>
'''

S10 = '''<div class="project"><span class="tag">Project · 60 minutes · £0</span>
<h3 id="proj">Start rvw-tools, then break and repair its history</h3>
<p class="pmeta">Needs: Docker. Everything runs locally; P02's Lab 1 repeats the flow on GitHub with a real pull request. Use the names and dates given, and your hashes will match the page's.</p>
<ol class="psteps">
<li>Build a Git workbench from the latest Ubuntu LTS (long-term support) release: save this as <code>Dockerfile</code> and run <code>docker build -t p02-git .</code>
''' + block('Dockerfile', 'dockerfile', src('Dockerfile')) + '''</li>
<li>Start it with <code>docker run --rm -it p02-git</code>. Save the script below as <code>start.sh</code> inside the container (or type it in) and run <code>bash start.sh</code>. The last line must read <code>eff7ba7 Start rvw-tools with a reading validation rule</code>. If your hash differs, a name, date or byte differs; find which.
''' + block('start.sh', 'bash', src('project/start.sh')) + '''</li>
<li>Make a conflict and resolve it. In <code>rvw-tools</code>: <code>git switch -c limit/ops</code>; change <code>50000</code> to <code>75000</code> in <code>rvw_tools/validate.py</code> and <code>git commit -am "Raise the limit"</code>; <code>git switch main</code>; change <code>50000</code> to <code>40000</code> and <code>git commit -am "Lower the limit"</code>; then <code>git merge limit/ops</code>. Open the file, read the markers, and resolve it so that <code>MAX_DAILY_LITRES = 40000</code> and a new <code>MAX_DAILY_LITRES_COMMERCIAL = 75000</code> both remain. <code>git add</code> the file, <code>git commit --no-edit</code>, and look at <code>git log --oneline --graph</code>.</li>
<li>Undo two ways. Change <code>40000</code> to <code>400000</code>, commit it as "Tune the limit", and undo it with <code>git revert --no-edit HEAD</code>. Then add a line <code>DEBUG = True</code>, commit it, remove it with <code>git reset --hard HEAD~1</code>, find it in <code>git reflog</code>, and bring it back with <code>git reset --hard HEAD@{1}</code>. Finish with <code>git reset --hard HEAD~1</code>.</li>
<li>Share it. From your home folder: <code>git clone --bare rvw-tools origin.git</code>, then <code>git clone origin.git asha</code> and <code>git clone origin.git ben</code>, and set each clone's <code>user.name</code> and <code>user.email</code>. In <code>asha</code>, add a line to <code>README.md</code>, commit and push. In <code>ben</code>, add a new file <code>NOTES.md</code>, commit and push: it is rejected. Run <code>git pull</code> (start.sh set <code>pull.rebase</code>), then push again.</li>
<li>Leak a secret. In <code>asha</code>, after <code>git pull</code>, create <code>settings.toml</code> containing <code>api_key = "rvwk_live_EXAMPLE123"</code>, commit and push it; replace the line with a comment, commit and push again. Run <code>git grep rvwk_live</code> (no match) and <code>git log --oneline -S rvwk_live</code> (two commits). Write down the three things you would do, in order.</li>
<li>Track an ignored file. Create <code>.env</code>, run <code>git status</code> (nothing shown), then <code>git add -f .env</code> and commit. Edit it and see it appear in <code>git status</code>. Stop tracking it with <code>git rm --cached .env</code> and commit.</li>
<li>Review your own branch. <code>git switch -c feature/usage</code>, add a small file containing <code>TOKEN = "x"</code>, commit, and run <code>git diff --stat main...feature/usage</code> and <code>git diff main...feature/usage</code>. Write the review comment you would leave. Leave the container with <code>exit</code>; <code>--rm</code> deletes it, and <code>docker image rm p02-git</code> removes the image.</li>
</ol>
<div class="deliv"><b>Deliverable:</b> a note with the hash from step 2; the resolved lines from step 3 and why you chose them; the reflog line that let you recover in step 4; the rejection message from step 5; your ordered response to the leak in step 6; and your review comment from step 8.</div>
</div>
<p>Every step was run for this page on 15 December 2026 in the image built from the Dockerfile above, with the sandbox\'s proxy settings added to the build (a build-environment detail, not a learner step); step 2 printed <code>eff7ba7</code>.</p>
'''

S11 = scen('Health', 'The revert that blocked the fix',
           'an NHS trust\'s integration team merged a branch that changed how discharge summaries were mapped, found a fault in production, and reverted the merge commit. A week later they fixed the fault on the same branch and merged it again.',
           'the second merge had gone wrong, because the earlier mapping changes were missing.',
           'reverting a merge commit undoes its changes but leaves its commits in history. When the branch was merged again, Git saw those commits as already merged and brought in only the new fix, so most of the mapping change never arrived. Git\'s documentation describes this behaviour; the team had not met it before.',
           'eleven commits on the branch; one arrived; summaries for one clinic were mapped the old way for three days before anyone noticed.',
           'to bring back a reverted merge, revert the revert (then merge the fix), or re-create the change on a fresh branch. Undoing a merge is a decision to record, not a click.') + \
    scen('Public sector', 'The hotfix that came back',
         'a council\'s supplier used a long-lived release branch for its planning portal. A security fix for an injection flaw was applied directly to the release branch on a Friday night and deployed.',
         'the fix was complete, because the vulnerability scan passed on the live service.',
         'the fix was never merged into the development branch. Seven weeks later the next release was cut from development, and the flaw was deployed again.',
         'one fix, two branches, 49 days between releases, and a repeat finding in the council\'s annual IT health check, the independent security test public-sector networks undergo.',
         'every fix to a release branch needs a rule for reaching the main line: merge release branches back, or make the fix on main and copy it to the release branch. Trunk-based development removes the question.') + \
    scen('Utilities', 'Nobody could say why the alarm threshold changed',
         'after a service reservoir level alarm (a treated-water store) failed to fire, a water company had to explain to the Drinking Water Inspectorate when and why the alarm threshold had been raised. The configuration was in Git.',
         'Git would answer it in minutes, because every change is recorded.',
         'Git recorded the change, the author and the date, but the commit message was "update config", the branch had been squash-merged with 14 others, and the pull request had no description. The reason had to be reconstructed from emails and memory.',
         'one line changed; 14 unrelated changes in the same squash commit; three days of staff time to rebuild the reasoning.',
         'history is only an audit trail if it records intent. Require PR descriptions and meaningful commit messages, keep one purpose per PR, and link each change to its ticket.')

S12 = myth('Git and GitHub are the same thing.',
           'Git is the version control tool, running on each developer\'s machine. GitHub is one of several services that host a shared copy and add accounts, permissions and pull requests. Git works without GitHub, and pull requests are not a Git feature.') + \
    myth('A commit stores the changes made since the last commit.',
         'A commit records a complete snapshot of every file, through its tree. Git calculates differences when asked, and avoids storing unchanged files twice because their content, and so their hash, is the same.') + \
    myth('Creating a branch copies the code.',
         'A branch is a 41-byte pointer to one commit. Creating one costs nothing, which is why short-lived branches are cheap.') + \
    myth('git revert deletes a commit.',
         'It adds a new commit that applies the opposite change; the original stays in history. That is why it is the safe undo for shared work, and why a reverted merge behaves as it does when merged again.') + \
    myth('Rebasing is dangerous and should be avoided.',
         'Rebasing your own unpushed commits to tidy them is routine and safe. The danger is rebasing commits other people already have, because they receive new hashes.')
