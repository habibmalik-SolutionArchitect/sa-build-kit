from kit import *

S01 = []
A = S01.append

A('''<h3 id="c-lab">The lab used on this page</h3>
<p>Every capture on this page comes from one container: Ubuntu 26.04.1 with Git 2.53.0 from the Ubuntu archive, the version a learner gets with <code>apt-get install git</code>. The latest upstream release on 15 December 2026 is 2.56.1, and nothing shown here differs between the two. In the lab, Asha Patel and Ben Okafor, two developers at Ribble Vale Water (RVW, the fictional north-west water company this curriculum designs for), start <code>rvw-tools</code>, the small set of meter-reading tools this phase builds topic by topic.</p>
<p>The exception is the two GitHub captures in <a href="#c-pr">Pull requests and code review</a>. They were made against a real repository on GitHub, from the curriculum's build machine with Git 2.43.0. That machine signs every commit it makes, and a signature is stored inside the commit, so those identifiers will not match yours (P07-T06 covers signing).</p>
<p>Every commit in the lab was made with a fixed date and time. That makes every identifier on this page repeatable: if you follow the hands-on project with the same names, dates and file contents, you get exactly the same identifiers as the captures. That property is itself the first lesson about how Git works.</p>
''')

A('''<h3 id="c-what">What Git is, and what GitHub is</h3>
<p><dfn class="term">Version control</dfn> is a system that records every saved state of a set of files, who made each change and why, so that any earlier state can be looked at or brought back. <dfn class="term">Git</dfn> is the version control system almost every software team now uses. A <dfn class="term">repository</dfn> (or repo) is a project under Git: the files you see, plus a hidden <code>.git</code> folder holding the complete history. The files you see and edit are the <dfn class="term">working tree</dfn>.</p>
<p>Git is <dfn class="term">distributed</dfn>: every copy of a repository, called a <dfn class="term">clone</dfn>, holds the whole history, so a developer can commit, branch and look back through history without a network. Copies exchange changes with each other on request. In practice teams agree on one shared copy, the <dfn class="term">remote</dfn>, conventionally named <code>origin</code>, and that is usually hosted on a service such as <dfn class="term">GitHub</dfn>, GitLab, Bitbucket or Azure Repos. Those services add what Git itself does not have: user accounts and permissions, a web view of the code, and pull requests, the review step explained later on this page. Git is the tool; GitHub is one place to keep a shared copy and to review changes.</p>
<p>Saving a change takes two steps. <code>git add</code> copies the current content of chosen files into the <dfn class="term">staging area</dfn> (also called the index), a draft of the next snapshot; <code>git commit</code> then records that draft permanently as a <dfn class="term">commit</dfn>, with an author, a date and a message saying why. The two steps let you commit some of your edits and not others.</p>
''' + block('The first commit of rvw-tools · Git 2.53.0 in ubuntu:26.04 (26.04.1) · real capture, 15 Dec 2026', 'shell',
            cap('c01_init.txt', marks={'?? rvw_tools/': 1, 'A  rvw_tools/validate.py': 2, '(root-commit) eff7ba7': 3, 'AuthorDate:': 4},
                keep=lambda l, _s=[True]: (_s.__setitem__(0, False) if l.startswith('$ git cat-file -t') else None) or _s[0])) + \
  mtable([
      (1, '<code>?? rvw_tools/</code>', 'Untracked: in the working tree but not yet known to Git. <code>git status --short</code> shows two columns, the staging area on the left and the working tree on the right'),
      (2, '<code>A  rvw_tools/validate.py</code>', 'Added to the staging area, ready for the next commit. <code>git add .</code> staged everything below the current folder that is not ignored'),
      (3, '<code>(root-commit) eff7ba7</code>', 'The first commit, which has no parent, and the start of its identifier. Seven characters are usually enough to name a commit uniquely in one repository'),
      (4, '<code>AuthorDate</code> and <code>CommitDate</code>', 'Who wrote the change and who recorded it, which differ when one person applies another\'s work. Both are part of what the identifier is calculated from'),
  ]))

A('''<h3 id="c-objects">The object model: snapshots named by their content</h3>
<p>Git stores everything as <dfn class="term">objects</dfn> of three main kinds, and names each one by a <dfn class="term">hash</dfn> of its content: a fixed-length fingerprint calculated from the bytes, so that the same content always gets the same name and any change gives a completely different one (P01-T13 explained hash functions). A <dfn class="term">blob</dfn> holds one file's content, with no name. A <dfn class="term">tree</dfn> is a folder listing: names, permissions and the hash of the blob or tree each name points to. A commit records one tree (the whole project as it was), the hash of its <dfn class="term">parent</dfn> commit or commits, the author, the committer, the dates and the message.</p>
<p>So a commit is a complete <em>snapshot</em>, not a list of changes; Git works out differences when you ask for them. Because every commit names its parent, history is a chain that cannot be altered quietly: change anything in an old commit and its hash changes, which changes the hash of every commit after it. A file that did not change between commits is not stored twice, because its blob has the same hash and is simply referred to again. <code>git cat-file</code> prints any object, which is how the capture below looks inside the commit just made. In its commands, <code>HEAD</code> means the commit you currently have checked out and <code>HEAD^{tree}</code> that commit's tree.</p>
<figure class="diagram" id="dg-objects">
<svg viewBox="0 0 960 300" role="img" aria-labelledby="dgo-t dgo-d"><title id="dgo-t">A commit, its tree and its blobs</title><desc id="dgo-d">The branch main points to commit eff7ba7. The commit points to a tree. The tree lists four entries: three blobs for .gitattributes, .gitignore and README.md, and a second tree for the rvw_tools folder, which lists one blob for validate.py. A later commit would point back to eff7ba7 as its parent.</desc>
<rect class="svg-alt" x="10" y="20" width="120" height="44" rx="10"/><text class="svg-tb" x="26" y="47">main</text><text class="svg-tm" x="72" y="47">branch</text>
<path class="svg-line" d="M70 64 V104"/><path class="svg-line" d="M64 96 L70 104 L76 96"/>
<rect class="svg-acc" x="10" y="106" width="200" height="74" rx="10"/><text class="svg-tb" x="24" y="130">commit eff7ba7</text><text class="svg-tm" x="24" y="150">author, date, message</text><text class="svg-tm" x="24" y="168">parent: none (first commit)</text>
<path class="svg-line" d="M210 143 H268"/><path class="svg-line" d="M260 137 L268 143 L260 149"/>
<rect class="svg-box" x="270" y="106" width="170" height="74" rx="10"/><text class="svg-tb" x="284" y="132">tree 86139ba</text><text class="svg-tm" x="284" y="152">the project folder</text><text class="svg-tm" x="284" y="168">names → hashes</text>
<path class="svg-line" d="M440 125 C 480 125, 480 40, 518 40"/><path class="svg-line" d="M440 135 C 480 135, 480 100, 518 100"/><path class="svg-line" d="M440 150 C 480 150, 480 160, 518 160"/><path class="svg-line" d="M440 165 C 480 165, 480 230, 518 230"/>
<rect class="svg-box" x="520" y="20" width="200" height="40" rx="10"/><text class="svg-t" x="534" y="45">blob 6313b56 .gitattributes</text>
<rect class="svg-box" x="520" y="80" width="200" height="40" rx="10"/><text class="svg-t" x="534" y="105">blob f1e535d .gitignore</text>
<rect class="svg-box" x="520" y="140" width="200" height="40" rx="10"/><text class="svg-t" x="534" y="165">blob 006e60a README.md</text>
<rect class="svg-box" x="520" y="210" width="200" height="40" rx="10"/><text class="svg-t" x="534" y="235">tree 32cd8a5 rvw_tools</text>
<path class="svg-line" d="M720 230 H758"/><path class="svg-line" d="M750 224 L758 230 L750 236"/>
<rect class="svg-box" x="760" y="210" width="190" height="40" rx="10"/><text class="svg-t" x="774" y="235">blob 68e697d validate.py</text>
</svg>
<figcaption>The first commit of rvw-tools as Git stores it: seven objects (one commit, two trees, four blobs), each named by the hash of its content. A branch is only a pointer to one commit.</figcaption>
</figure>
''' + block('Inside the first commit · real capture, 15 Dec 2026', 'shell',
            cap('c01_init.txt', marks={'tree 86139ba': 1, '1797325200 +0000': 2, '040000 tree': 3, '100644 blob 68e697d': 4,
                                      'ref: refs/heads/main': 5, 'count: 7': 6},
                keep=lambda l, _s=[False]: (_s.__setitem__(0, True) if l.startswith('$ git cat-file -t') else None) or _s[0])) + \
  mtable([
      (1, '<code>tree 86139ba…</code>', 'The commit names exactly one tree, the snapshot of the whole project. There is no <code>parent</code> line because this is the first commit'),
      (2, '<code>1797325200 +0000</code>', 'The date as seconds since 1 January 1970 (15 December 2026 09:00 UTC, Coordinated Universal Time) and the time-zone offset'),
      (3, '<code>040000 tree</code>', 'A folder is a tree inside a tree. <code>100644</code> marks an ordinary file; <code>100755</code> would mark one that can be run as a program'),
      (4, '<code>blob 68e697d…</code>', 'The content of <code>validate.py</code>. The name lives in the tree, not the blob, so renaming a file creates no new blob'),
      (5, '<code>ref: refs/heads/main</code>', '<code>HEAD</code> is Git\'s pointer to where you are: here, on the branch <code>main</code>. The file <code>refs/heads/main</code> holds only the hash of one commit'),
      (6, '<code>count: 7</code>', 'Seven objects: one commit, two trees, four blobs, stored compressed in <code>.git/objects</code>'),
  ]) + '''
<p>The hashes above are 40 hexadecimal characters: 160-bit SHA-1, the algorithm Git has used since 2005. SHA-1 is no longer considered safe against a determined attacker (Git already detects the known collision attack), so Git can already create repositories that use SHA-256 instead, and Git 3.0 makes SHA-256 the default for new repositories. Git's developers plan to release it in spring 2027, alongside a long-term-support 2.99, after a 2.98 release in December 2026; Git's own documentation still gives no date. The same commit in a SHA-256 repository gets a 64-character name. Hosting services must support the new format before teams can use it, so for now most repositories, and every example in this curriculum, still use SHA-1.</p>
''' + block('The same first commit in a SHA-256 repository · real capture, 15 Dec 2026', 'shell',
            cap('c02_sha256.txt', marks={'--object-format=sha256': 1, '71290de0': 2, 'eff7ba7d4373': 3})) + \
  mtable([
      (1, '<code>--object-format=sha256</code>', 'Chosen when a repository is created. A repository cannot mix the two formats'),
      (2, '<code>71290de0…0a18</code>', '64 hexadecimal characters: 256 bits'),
      (3, '<code>eff7ba7d…f0f8</code>', 'The SHA-1 repository\'s commit: 40 characters. Different names, because the hashes are calculated differently'),
  ]))

A('''<h3 id="c-branches">Branches and HEAD</h3>
<p>A <dfn class="term">branch</dfn> is a named, movable pointer to one commit. Creating a branch, with Git's current default storage, writes one small file (41 bytes: a 40-character hash and a line ending); Git 3.0's reftable stores refs differently, but a branch is still only a pointer. It does not copy any code. When you commit on a branch, the new commit's parent is the commit the branch pointed to, and the branch moves forward to the new commit. <dfn class="term">HEAD</dfn> says which branch you are on; <code>git switch</code> changes it and updates the working tree to match that branch's commit. Branches let several pieces of work go on at once from the same starting point, each kept apart until someone decides to combine them.</p>
<p>Combining branches is called <dfn class="term">merging</dfn>. The simplest case is a <dfn class="term">fast-forward</dfn>: if <code>main</code> has not moved since the branch was created, Git just moves <code>main</code> forward to the branch's last commit. No new commit is made, because the history is already a single line.</p>
''' + block('A branch and a fast-forward merge · real capture, 15 Dec 2026 (files were created or edited between the commands shown)', 'shell',
            cap('c03_ff.txt', marks={'git switch -c docs/usage': 1, '* docs/usage b3530bc': 2, 'Fast-forward': 3, 'Deleted branch docs/usage': 4})) + \
  mtable([
      (1, '<code>git switch -c docs/usage</code>', 'Creates a branch at the current commit and moves HEAD onto it. Branch names such as <code>docs/…</code> and <code>feature/…</code> are a team convention, not a Git rule'),
      (2, '<code>* docs/usage b3530bc</code>', 'The new commit moved <code>docs/usage</code> on; <code>main</code> still points at <code>eff7ba7</code>. The star marks the current branch'),
      (3, '<code>Fast-forward</code>', '<code>main</code> moved to <code>b3530bc</code>. The graph is one straight line'),
      (4, '<code>Deleted branch docs/usage</code>', 'Deleting a merged branch removes only the pointer; its commit stays, because <code>main</code> now points to it'),
  ]))

A('''<h3 id="c-merge">Three-way merges</h3>
<p>If both branches have moved on, Git makes a <dfn class="term">three-way merge</dfn>. It finds the <dfn class="term">merge base</dfn>, the most recent commit the two branches share, and compares each branch's snapshot with it. A change made on only one side is taken; changes on both sides to different parts of a file are both taken. The result is recorded as a <dfn class="term">merge commit</dfn>: a commit with two parents, one for each branch. Git's default merge strategy (since 2.34) is called <em>ort</em>, which the capture names.</p>
''' + block('A three-way merge and its two-parent commit · real capture, 15 Dec 2026 (files were created or edited between the commands shown)', 'shell',
            cap('c04_threeway.txt', marks={"Merge made by the 'ort' strategy.": 1, '|\\  ': 2, 'parent b1d5477': 3})) + \
  mtable([
      (1, '<code>Merge made by the \'ort\' strategy.</code>', '<code>main</code> had a new commit (the contribution guide) and the branch had another (the meter-replacement rule), so a fast-forward was impossible. They changed different files, so Git combined them without help'),
      (2, 'The graph\'s fork and join', 'Two lines of work leave <code>b3530bc</code> and meet again in merge commit <code>9644aa7</code>'),
      (3, 'Two <code>parent</code> lines', 'A merge commit records both histories. <code>git log</code> can follow either parent, which is why a merged branch\'s commits stay visible'),
  ]))

A('''<h3 id="c-conflict">Conflicts</h3>
<p>A <dfn class="term">merge conflict</dfn> happens when both branches changed the same lines differently since the merge base. Git cannot know which is right, so it stops, writes both versions into the file between <dfn class="term">conflict markers</dfn>, and waits for a person to decide. Resolving a conflict is a design decision, not a typing exercise: the person resolving it must understand both changes, and the right answer is often neither side as written. In the capture, Asha lowered RVW's daily consumption limit after a leakage review while Ben raised it for large commercial meters. The resolution keeps both intentions as two separate limits. (These hard limits are the early rule in the lab\'s starting code. RVW\'s agreed rule, in its data model, flags unusual use for review rather than rejecting it, and treats a replaced meter as a new serial; P02-T04\'s project implements that.)</p>
''' + block('A real conflict and its resolution · real capture, 15 Dec 2026 (the file was edited between the two head commands)', 'shell',
            cap('c05_conflict.txt', marks={'CONFLICT (content)': 1, 'both modified:': 2, '<<<<<<< HEAD': 3, '=======': 4, '>>>>>>> limit/ops': 5,
                                          'MAX_DAILY_LITRES_COMMERCIAL = 75000': 6, '[main aa7636b]': 7})) + \
  mtable([
      (1, '<code>CONFLICT (content)</code>', 'Both sides changed line 3 of <code>validate.py</code> since the merge base. Git merged everything else and stopped'),
      (2, '<code>both modified:</code>', 'The file is unmerged (<code>git status --short</code> shows the same as <code>UU validate.py</code>: unmerged, changed on both sides). <code>git merge --abort</code> would put everything back as it was before the merge'),
      (3, '<code>&lt;&lt;&lt;&lt;&lt;&lt;&lt; HEAD</code>', 'Start of the current branch\'s version (<code>main</code>: 40,000 litres a day)'),
      (4, '<code>=======</code>', 'The divider between the two versions'),
      (5, '<code>&gt;&gt;&gt;&gt;&gt;&gt;&gt; limit/ops</code>', 'End of the incoming branch\'s version (75,000)'),
      (6, 'The resolved lines', 'Neither side alone: the lower domestic limit stays, and the commercial limit gets its own name. The markers are gone'),
      (7, '<code>[main aa7636b]</code>', '<code>git add</code> marked the file resolved and <code>git commit</code> finished the merge commit'),
  ]))

A('''<h3 id="c-rebase">Rebase: another way to combine work</h3>
<p><dfn class="term">Rebasing</dfn> takes the commits on a branch and replays them, one by one, on top of another commit, as if the work had started there. The history becomes a straight line with no merge commit. Because each replayed commit has a different parent, it is a new commit with a new hash: in the capture, the commit adding a CSV (comma-separated values, P01-T02) reader was <code>d649cca</code> before the rebase and <code>95eb15d</code> after. Its content is the same; its identity is not.</p>
<p>That is why teams follow one rule: <strong>do not rebase commits that someone else already has</strong>. Rebasing your own unshared work to tidy it is normal. Rebasing a shared branch gives everyone else's copy a history that no longer matches, and their next push either fails or reintroduces the old commits. A <dfn class="term">squash merge</dfn>, offered by hosting services, is a third option: all of a branch's commits become one new commit on <code>main</code>.</p>
''' + block('The same commit before and after a rebase · real capture, 15 Dec 2026 (files were created or edited between the commands shown)', 'shell',
            cap('c06_rebase.txt', marks={'* d649cca Add a CSV reader': 1, 'Successfully rebased': 2, '* 95eb15d Add a CSV reader': 3, 'Updating aa7636b..95eb15d': 4})) + \
  mtable([
      (1, '<code>d649cca</code> beside <code>main</code>', 'The branch was started from the commit before the conflict merge, so the two lines diverge'),
      (2, '<code>Successfully rebased</code>', 'The one commit was replayed on top of <code>main</code>'),
      (3, '<code>95eb15d</code>', 'Same message and change, new parent, so a new hash. Anyone who had <code>d649cca</code> now has a commit that is not on the branch'),
      (4, '<code>Fast-forward</code> after rebasing', 'With the branch now ahead of <code>main</code> in a straight line, merging it needs no merge commit; <code>--ff-only</code> refuses anything else'),
  ]))

A('''<h3 id="c-undo">Undoing: revert, reset and the reflog</h3>
<p>Git has two very different ways to undo a commit. <code>git revert</code> makes a <em>new</em> commit that applies the opposite change, so history keeps both the mistake and its correction. It is the safe undo for anything already shared, because nobody's copy is contradicted. <code>git reset</code> moves the current branch pointer back to an earlier commit, so later commits drop off the branch; with <code>--hard</code> it also throws away uncommitted edits in the working tree. Reset is for your own unshared work only.</p>
<p>Commits that drop off a branch are not deleted at once. The <dfn class="term">reflog</dfn> is a local, private record of every position HEAD has had, kept by default for 90 days, but only 30 days for entries whose commits are no longer on any branch, which is the case for a commit "lost" to a reset; within that time it can be found and restored. The reflog is never pushed: it cannot rescue work that was never committed, and it exists only in the clone where the change happened.</p>
''' + block('Revert, reset and recovery from the reflog · real capture, 15 Dec 2026 (files were edited between the commands shown)', 'shell',
            cap('c07_revert_reset.txt', marks={'[main 01705ec] Tune': 1, 'This reverts commit 01705ec': 2, 'HEAD is now at 71cfc05': 3,
                                              '5496edf HEAD@{1}': 4, 'HEAD is now at 5496edf': 5})) + \
  mtable([
      (1, '<code>Tune the daily limit</code>', 'A mistake: 40,000 typed as 400,000, which would let almost any reading through. Assume it was already pushed'),
      (2, '<code>This reverts commit 01705ec…</code>', 'The revert is a new commit, <code>71cfc05</code>, that changes the line back. Both commits stay in history, which is what an audit wants to see'),
      (3, '<code>reset --hard HEAD~1</code>', 'A local debugging commit is removed from the branch. <code>HEAD~1</code> means "one commit before HEAD"'),
      (4, '<code>HEAD@{1}</code>', 'The reflog still lists the dropped commit, with its hash'),
      (5, '<code>reset --hard HEAD@{1}</code>', 'The commit is back. This works only in the clone that made it, and only for committed work'),
  ]))

A('''<h3 id="c-remote">Working with a shared remote</h3>
<p>Four commands move work between a clone and the remote. <code>git clone</code> copies a repository, history included. <code>git fetch</code> downloads new commits from the remote and updates <dfn class="term">remote-tracking branches</dfn> such as <code>origin/main</code>, which record where the remote's branches were last seen, without touching your own branches. <code>git pull</code> fetches and then combines the remote's work into your current branch, by rebasing your unpushed commits on top (<code>pull.rebase true</code>, as in this lab) or by merging (<code>pull.rebase false</code>). If your branch and the remote\'s have both moved and neither is set, Git stops and asks you to choose, so set it once with <code>git config --global pull.rebase true</code>. <code>git push</code> uploads your commits and moves the remote's branch to match.</p>
<p>The remote accepts a push only if it is a fast-forward of what it already has, so nobody can overwrite someone else's commits by accident. If a colleague pushed first, your push is <em>rejected</em> and you must pull first. <code>git push --force</code> overrides that check and makes the remote branch match yours, discarding anything that is only on the remote. <code>--force-with-lease</code> forces only if the remote branch is still where your last fetch saw it, so it refuses when someone has pushed since. In the lab the remote is a <dfn class="term">bare repository</dfn>, one with history but no working tree, standing in for GitHub; the commands are the same.</p>
''' + block('Two developers sharing one remote · real capture, 15 Dec 2026 (the prompt shows whose clone each command ran in)', 'shell',
            cap('c08_remote.txt', marks={'git clone --bare': 1, '(fetch first)': 2, 'bob $ git pull': 3, '(stale info)': 4, '151cfbd..b640180': 5})) + \
  mtable([
      (1, '<code>git clone --bare</code>', 'The shared copy, then one clone each for Asha (<code>alice</code>) and Ben (<code>bob</code>)'),
      (2, '<code>! [rejected] … (fetch first)</code>', 'Asha pushed first, so Ben\'s push would have discarded her commit. Git refused to send it, because <code>main</code> on the remote held a commit Ben did not have (compare <code>[remote rejected]</code> in the GitHub capture below, where the server itself refuses), and Git\'s hint says what to do'),
      (3, '<code>bob $ git pull</code>', 'Ben fetched Asha\'s commit and rebased his one commit on top; then his push was a fast-forward and succeeded'),
      (4, '<code>(stale info)</code>', 'Asha tried to force her push. Ben had pushed since her last fetch, so <code>--force-with-lease</code> refused rather than delete his commit. A plain <code>--force</code> would have succeeded and lost it'),
      (5, '<code>151cfbd..b640180</code>', 'After pulling, Asha\'s push is an ordinary fast-forward'),
  ]))

A('''<h3 id="c-commits">Commits worth reading later</h3>
<p>A repository's history is read far more often than it is written: by a reviewer today, by whoever investigates an incident next year, by an auditor. Three habits make it readable. First, <strong>one purpose per commit</strong>: a commit that renames a function and changes a validation rule makes both harder to review and impossible to revert separately. Second, <strong>a message that explains why</strong>. The usual form is a short summary line of about 50 characters, written as an instruction ("Lower the daily limit after the leakage review"), then a blank line, then a few sentences on the reason, the alternatives rejected and anything a reader would not guess from the code. The diff already says what changed; only the message can say why. Third, <strong>a link to the work item</strong>, such as a ticket number, so the commit can be traced to the request that caused it.</p>
<p>Releases are marked with <dfn class="term">tags</dfn>: named pointers, like branches, except that they are not meant to move. A tag such as <code>v1.4.0</code> on the commit that was deployed lets anyone rebuild, inspect or fix exactly what is running, even after <code>main</code> has moved on. Annotated tags (<code>git tag -a</code>) also record who made the tag, when and why, and are the kind to use for releases. Together, small commits, clear messages and release tags are what turn a repository from a store of files into the record that the assessment steps in Section 08 rely on.</p>
''')

A('''<h3 id="c-pr">Pull requests and code review</h3>
<p>A <dfn class="term">pull request</dfn> (PR; GitLab calls it a merge request) is a hosting-service feature, not part of Git: a request to merge one branch into another, shown as a web page with the combined change (the <dfn class="term">diff</dfn>), a description, comments on individual lines, automated check results and an approval step. The usual flow is: create a short-lived branch, commit, push the branch, open a PR against <code>main</code>, respond to review comments with further commits, then merge when approved and the checks pass. Hosting services can make that flow compulsory with <dfn class="term">branch protection</dfn> rules, or a ruleset, GitHub\'s newer form of the same controls (no direct pushes to <code>main</code>, at least one approval, checks must pass). The captures below show one such rule at work; P07 sets them up properly, and P02-T07 adds the first automated check.</p>
<p>A reviewer is the second person to understand the change, and the first who did not write it. What to look for, in order: does it do what the description says, and is that the right thing to do; is anything that should never be committed in it (secrets, personal data, large generated files); are there tests, and would they fail if the code were wrong; are errors handled; will someone else understand it in a year. Style that a formatter can fix is not worth a human comment.</p>
<p>How to comment matters as much. Comment on the code, never the person; say why, and suggest an alternative where you can; label each comment as blocking or not (many teams prefix optional points with "nit:"); ask a question when you are not sure rather than asserting. As the author, keep PRs small, explain the <em>why</em> in the description, and answer every comment, even with "done". A reviewer reads the change the way the capture below shows it: the commits on the branch that are not on <code>main</code>, and the diff from where the branch started.</p>
''' + block('What a reviewer sees · real capture, 15 Dec 2026', 'shell',
            cap('c12_review.txt', marks={'git log --oneline main..feature/average-usage': 1, '14 ++++++++++++++': 2, '+TOKEN = ': 3,
                 '+    return (current - previous) / 1000 / days': 4, '+    requests.post(': 5})) + \
  mtable([
      (1, '<code>main..feature/average-usage</code>', 'Two dots: commits reachable from the branch but not from <code>main</code>, which is what the PR adds'),
      (2, '<code>--stat</code> with three dots', '<code>main...branch</code> diffs from the merge base, so changes others made to <code>main</code> meanwhile are not mixed in. Hosting services show PRs this way'),
      (3, '<code>+TOKEN = "rvwk_live_…"</code>', 'A live credential in code. Blocking: <a href="#ex-review">Section 04</a> reviews this change in full'),
      (4, 'Division by <code>days</code>', 'Fails with an error if two readings share a date, and returns a binary float for a meter reading (P02-T04 explains why that matters)'),
      (5, '<code>requests.post(…)</code>', 'No timeout and no check of the response (P02-T06)'),
  ]) + '''
<p>On GitHub, these rules are switched on per branch. In the real <code>rvw-tools</code> repository, <code>main</code> was protected in the repository's settings: one approval required, approvals dismissed when new commits are pushed, force pushes refused, and no exception for administrators. The captures use <code>gh</code>, GitHub's command-line tool. <code>gh api</code> sends a request to GitHub's web API and prints the JSON reply (P01-T12), and <code>--jq</code> picks out the fields shown. First, the rule in force and what it does to a push straight to <code>main</code>.</p>
<p>The rule was meant to be in place before anything was pushed. From the build machine the API call that sets it was refused, so on the first run a test commit adding <code>DEBUG = True</code> went straight to <code>main</code> and pull request 1 merged without review; <code>main</code> was repaired through pull request 2 (<code>8549f2c</code>, seen below) rather than by rewriting history, and the owner then set the rule in Settings. Those slips are themselves the lesson of marker 5 in the second capture. In the capture, two commits were made between the commands shown: <code>a145ec2</code> adds <code>DEBUG = True</code>, and <code>4658e48</code> is <code>8549f2c</code> reworded with <code>git commit --amend</code>, to try a forced push.</p>
''' + block('Branch protection refusing direct and forced pushes · real capture, GitHub, 15 Dec 2026 (a145ec2 and 4658e48 were committed between the commands shown)', 'shell',
            cap('c13_protect.txt', marks={'"approvals":1': 1, 'Changes must be made through a pull request': 2,
                                         '(protected branch hook declined)': 3, 'Cannot force-push': 4})) + \
  mtable([
      (1, 'The rule', 'One approval needed; <code>admins_included</code> means the repository owner gets no exception either'),
      (2, '<code>GH006</code>', 'GitHub\'s refusal: every change to <code>main</code> must arrive through a pull request'),
      (3, '<code>protected branch hook declined</code>', 'Git\'s own report: the push was refused on the server, so <code>main</code> on GitHub is unchanged. Locally, <code>git reset --hard origin/main</code> discards the refused commit; the next commit, <code>4658e48</code>, is the reworded one made for the forced push'),
      (4, '<code>Cannot force-push</code>', 'A forced push is refused too, which is what prevents the failure in <a href="#f-force">Section 06</a>'),
  ]) + '''
<p>Then the route that is allowed: a branch, a pull request, and a review by someone other than the author.</p>
''' + block('A pull request waiting for a reviewer · real capture, GitHub, 15 Dec 2026', 'shell',
            cap('c14_pr.txt', marks={'"number":3': 1, '"mergeable_state":"blocked"': 2, 'Can not approve your own pull request': 3,
                                    'At least 1 approving review is required': 4, '"review_comments":0': 5})) + \
  mtable([
      (1, 'Pull request 3', 'Opened from the pushed branch <code>docs/contributing</code> into <code>main</code>'),
      (2, '<code>blocked</code>', 'The change merges cleanly, but the protection rule is not yet satisfied'),
      (3, 'HTTP 422', 'The author cannot approve their own pull request: the review has to come from a second person with write access'),
      (4, 'HTTP 405', 'The merge is refused until that approval exists. The pull request stays open until a colleague reviews it'),
      (5, 'Pull request 1', 'Merged earlier the same morning, before the rule was in place (see above), with no review at all. Nothing stopped it: without the rule, review is only a habit'),
  ]))

A('''<h3 id="c-trunk">Trunk-based development and long-lived branches</h3>
<p>A <dfn class="term">branching strategy</dfn> is a team's agreement about which branches exist and how work flows between them. Two families matter. In <dfn class="term">trunk-based development</dfn>, everyone integrates into one main branch (the <em>trunk</em>) at least daily, through small, short-lived branches and pull requests. Unfinished features are hidden behind a <dfn class="term">feature flag</dfn>, a setting that switches the code path on only when ready, so <code>main</code> can always be released. In long-lived branch models, of which GitFlow is the best known, work stays on separate feature, develop and release branches for weeks, and is merged in larger batches.</p>
<p>The deciding fact is that the cost of merging grows with the time two lines of work spend apart: every day a branch lives, <code>main</code> moves further from it, conflicts become larger and less obvious, and reviewers face bigger changes. Trunk-based development pays a small cost often; long-lived branches pay a large one late. Long-lived branches still have a place: a release branch for a product shipped to customers who run several versions, or a supplier delivering into a client's repository on a fixed schedule. A <dfn class="term">hotfix</dfn>, an urgent fix to released code, must then be applied both to the release branch and to <code>main</code>, or it comes back in the next release.</p>
<figure class="diagram" id="dg-trunk">
<svg viewBox="0 0 960 250" role="img" aria-labelledby="dgt-t dgt-d"><title id="dgt-t">Trunk-based development compared with a long-lived branch</title><desc id="dgt-d">Top: main with many short branches each merged within a day. Bottom: main and a long-lived feature branch that runs for weeks and merges once with a large conflict.</desc>
<text class="svg-tb" x="10" y="24">Trunk-based: small branches merged within a day</text>
<path class="svg-line" d="M20 70 H940" stroke-width="2.5"/><text class="svg-tm" x="890" y="60">main</text>
<g class="svg-line"><path d="M80 70 C 100 40, 140 40, 160 70"/><path d="M200 70 C 220 40, 260 40, 280 70"/><path d="M320 70 C 340 40, 380 40, 400 70"/><path d="M440 70 C 460 40, 500 40, 520 70"/><path d="M560 70 C 580 40, 620 40, 640 70"/><path d="M680 70 C 700 40, 740 40, 760 70"/></g>
<text class="svg-tm" x="80" y="100">each merge is small; conflicts are rare and obvious</text>
<text class="svg-tb" x="10" y="140">Long-lived branch: weeks apart, one large merge</text>
<path class="svg-line" d="M20 190 H940" stroke-width="2.5"/><text class="svg-tm" x="890" y="180">main</text>
<path class="svg-line" d="M80 190 C 120 160, 160 160, 200 160 H700 C 740 160, 780 160, 820 190"/>
<text class="svg-tm" x="300" y="180">feature branch: weeks of work</text>
<rect class="svg-alt" x="760" y="200" width="160" height="40" rx="8"/><text class="svg-t" x="772" y="225">large merge, conflicts</text>
</svg>
<figcaption>The amount of change to reconcile grows with the time two branches spend apart. Trunk-based development keeps that time under a day.</figcaption>
</figure>
''')

A('''<h3 id="c-ignore">What should not be in a repository</h3>
<p>A <code>.gitignore</code> file lists patterns of files Git should not offer to track: build output, virtual environments, editor files, and local settings files such as <code>.env</code> that hold secrets. A <code>.gitattributes</code> file tells Git how to treat files, most often their line endings: P01-T02 showed why line endings must be fixed (<code>*.sh text eol=lf</code> there); rvw-tools carries the wider <code>* text=auto eol=lf</code>, which applies the same rule to every file Git detects as text, from its first commit. <code>.gitignore</code> only affects files Git is not already tracking: once a file has been committed, adding it to <code>.gitignore</code> changes nothing (<a href="#f-tracked">Section 06</a>).</p>
<p>Some things should never enter a repository at all: <dfn class="term">secrets</dfn> (passwords, API keys, tokens, private keys, connection strings), personal data, and large binary files such as datasets or build artefacts, which bloat every clone for ever. Secrets are the most serious, because of how history works.</p>
''')

A('''<h3 id="c-secrets">Why deleting a secret is not enough</h3>
<p>Every commit is a complete snapshot kept for ever, and every clone holds every commit. A secret committed once and removed in the next commit is therefore still in the repository: in the earlier commit, in every clone made since, on every developer laptop and build server that fetched it, and on the hosting service. Searching the current files finds nothing, which is what makes this failure so easy to miss. <code>git log -S</code>, the <em>pickaxe</em>, finds every commit that added or removed a given string anywhere in history.</p>
''' + block('A key "removed" from settings.toml, still in history · real capture, 15 Dec 2026', 'shell',
            cap('c09_secret.txt', marks={'Remove API key from settings"': 1, 'alice $ git grep -n rvwk_live': 2, '32892b4 Remove API key': 3,
                                        '+api_key = "rvwk_live': 4, 'bob $ git log --oneline -S rvwk_live': 5})) + \
  mtable([
      (1, 'The removal commit', 'The key line replaced by a comment and pushed. The current file is clean'),
      (2, '<code>git grep</code> finds nothing', 'A search of the current files: no match, so a casual check passes'),
      (3, '<code>git log -S rvwk_live</code>', 'Two commits touched the string: the one that added it and the one that removed it'),
      (4, '<code>+api_key = "rvwk_live_…"</code>', 'The full key, readable by anyone with a copy of the repository'),
      (5, 'Ben\'s clone', 'Every clone that pulled has its own full copy of the key'),
  ]) + '''
<p>History can be rewritten to remove the secret, with a tool such as <code>git filter-repo</code>, but that changes the hash of every commit from that point, so every collaborator must replace their clone, and it cannot reach copies already made. The capture shows both halves.</p>
''' + block('Rewriting history removes the key from one copy only · real capture, 15 Dec 2026 (filter-repo\'s progress line runs into the next message, as on a terminal)', 'shell',
            cap('c10_filter.txt', marks={'Removing \'origin\' remote': 1, 'HEAD is now at 8e86aea': 2, 'admin $ git log --oneline -S rvwk_live': 3,
                                        'bob $ git log --oneline -S rvwk_live': 4, '32892b4 Remove API key': 5})) + \
  mtable([
      (1, '<code>Removing \'origin\' remote</code>', 'filter-repo deliberately disconnects the rewritten copy, so it cannot be pushed over the shared history by accident'),
      (2, '<code>8e86aea</code>', 'The removal commit has a new hash (it was <code>32892b4</code>), and so does the commit before it'),
      (3, 'No match in the rewritten copy', 'The key is gone from this clone\'s history'),
      (4, 'Ben\'s clone', 'Unchanged: it still holds the old commits'),
      (5, '<code>32892b4</code>', 'The original commit, key included, in every copy made before the rewrite'),
  ]) + '''
<p>The order of response is therefore fixed: <strong>revoke and replace the secret first</strong>, so the leaked value is useless; then find out whether it was used; then decide whether rewriting history is worth the disruption; then stop it happening again. GitHub's <dfn class="term">push protection</dfn> scans pushes for known secret formats and blocks them. It is free and on by default for public repositories; private repositories need GitHub Secret Protection, a paid add-on (Section 09).</p>
''')

A('''<h3 id="key-terms">Key terms</h3>
<dl class="defs">
<dt>Commit</dt><dd>A complete snapshot of the project, with its parent commits, author, dates and message, named by a hash.</dd>
<dt>Branch</dt><dd>A movable pointer to one commit; creating one copies nothing.</dd>
<dt>Merge base</dt><dd>The most recent commit two branches share; a three-way merge compares both sides with it.</dd>
<dt>Conflict</dt><dd>Both sides changed the same lines differently; a person must decide the result.</dd>
<dt>Rebase</dt><dd>Replaying commits on a new starting point, which gives them new hashes.</dd>
<dt>Revert</dt><dd>A new commit that undoes an earlier one, keeping both in history.</dd>
<dt>Reset</dt><dd>Moving the current branch to another commit; for unshared work only.</dd>
<dt>Pull request</dt><dd>A hosting-service request to merge a branch, with review, comments and checks.</dd>
<dt>Trunk-based development</dt><dd>Everyone integrates into one main branch at least daily through small changes.</dd>
<dt>Pickaxe</dt><dd><code>git log -S</code>: finds commits that added or removed a string anywhere in history.</dd>
</dl>
<h3 id="build-up">From an edit to shared history: the layers</h3>
<ol class="chain">
<li><span class="c-name">Working tree</span><span class="c-desc">The files you edit; Git sees them as untracked, modified or unchanged.</span></li>
<li><span class="c-name">Staging area</span><span class="c-desc">The draft of the next snapshot, built with <code>git add</code>.</span></li>
<li><span class="c-name">Local commits</span><span class="c-desc">Permanent snapshots in your clone, on a branch; still private and safe to reshape.</span></li>
<li><span class="c-name">Pushed branch and pull request</span><span class="c-desc">Shared with the team and reviewed; from here, undo by revert, not reset.</span></li>
<li><span class="c-name">Main</span><span class="c-desc">Merged, shared history that releases are built from.</span></li>
</ol>
<h3 id="compare">Ways to merge a pull request compared</h3>
''' + table(['Method', 'What lands on main', 'History', 'Choose it when'], [
    ['Merge commit', 'The branch\'s commits plus a two-parent merge commit', 'Complete; shows where work branched and joined', 'Branches carry meaningful separate commits, or the team wants the full record'],
    ['Squash merge', 'One new commit holding the whole change', 'Linear; the branch\'s individual commits are not on main', 'Branches are small and their intermediate commits are noise'],
    ['Rebase and merge', 'The branch\'s commits replayed on main, new hashes', 'Linear, each commit kept', 'Every commit on the branch is clean and meaningful on its own'],
], cls='tw wide'))
