import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
import s01, s02

REF = '/home/claude/sa-build-kit/project/p01/p01-t15-a-web-request-end-to-end.html'
ref = open(REF).read()
css = ref[ref.index('<style>'):ref.index('</style>') + 8]
scripts = ref[ref.index('<a class="iconbtn totop"'):]
scripts = scripts[scripts.index('<script>'):]

ID, FILE = 'P02-T02', 'p02-t02-git-and-collaborative-development.html'
TITLE = 'Git and collaborative development'
QB = 'p02-t02-git-and-collaborative-development-questions.html'
NEXT, NEXT_T = 'p02-t03-delivery-lifecycles-and-agile-working.html', 'P02-T03 Delivery lifecycles and agile working'
H = 262

secs = [('concept', '01', 'The concept'), ('why', '02', 'Why it matters'), ('experts', '03', 'How experts think'),
        ('examples', '04', 'Worked examples'), ('decision', '05', 'Making the decision'), ('fails', '06', 'How it fails'),
        ('antipatterns', '07', 'Anti-patterns'), ('assess', '08', 'Assess and investigate'),
        ('security-cost', '09', 'Security, cost, compliance'), ('project', '10', 'Hands-on project'),
        ('scenarios', '11', 'Real-world scenarios'), ('misconceptions', '12', 'Misconceptions')]
sub = {
 'concept': [['The lab', 'c-lab'], ['Git and GitHub', 'c-what'], ['Objects', 'c-objects'], ['Branches', 'c-branches'], ['Merges', 'c-merge'],
             ['Conflicts', 'c-conflict'], ['Rebase', 'c-rebase'], ['Undoing', 'c-undo'], ['Remotes', 'c-remote'], ['Commits', 'c-commits'], ['Pull requests', 'c-pr'],
             ['Trunk-based', 'c-trunk'], ['What not to commit', 'c-ignore'], ['Secrets', 'c-secrets'], ['Key terms', 'key-terms'],
             ['The layers', 'build-up'], ['Compared', 'compare']],
 'why': [], 'experts': [['Expert frame', 'expert-frame']],
 'examples': [['Writing a PR', 'ex-pr'], ['Reviewing', 'ex-review'], ['A leaked key', 'ex-leak']],
 'decision': [],
 'fails': [['Force push', 'f-force'], ['Lost fix', 'f-resolve'], ['Tracked .env', 'f-tracked'], ['Lost work', 'f-lost']],
 'antipatterns': [], 'assess': [], 'security-cost': [], 'project': [], 'scenarios': [], 'misconceptions': []}
subdata = {k: {'h': H, 'label': f'Section {n}', 'items': sub[k]} for k, n, _ in secs}

nav = ''.join(f'<a href="#{k}" data-id="{k}" style="--h:{H}"><span class="no">{n}</span>{t}</a>' for k, n, t in secs)
head = f'''<!doctype html>
<html lang="en-GB" data-theme="dark">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{ID} {TITLE} — Solution Architecture</title>
<meta name="description" content="Solution Architecture · {ID} {TITLE} · Phase 02 Software Engineering for Architects · Working tier">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600;9..144,700&family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@500;600;700&display=swap" rel="stylesheet">
{css}
</head>
<body>
<div id="progress"></div>
<div class="stick">
<header class="topbar">
  <div class="brand">Solution Architecture <span>· {ID}</span></div>
  <nav class="docnav" aria-label="Topic navigation"><a href="sa_curriculum.html#phase-p02-software-engineering-for-architects"><span class="n">P02</span><span class="t">Phase overview</span></a><a class="on" href="sa_curriculum.html#p02-t02"><span class="n">SA</span><span class="t">Syllabus entry</span></a><a href="{QB}"><span class="n">QB</span><span class="t">Question bank</span></a><a href="{NEXT}"><span class="n">→</span><span class="t">{NEXT_T}</span></a></nav>
  <button class="iconbtn" id="themebtn" aria-label="Toggle colour theme">☀ Light</button>
</header>
<nav class="row" id="secrow" aria-label="Sections">{nav}</nav>
<nav class="row" id="subrow" aria-label="Sub-sections"></nav>
</div>
<script type="application/json" id="subdata">{json.dumps(subdata)}</script>
<main>
<div class="hero">
  <div class="kicker">{ID} · Phase 02 — Software Engineering for Architects</div>
  <h1><span class="grad">{TITLE}</span></h1>
  <div class="meta"><span class="pill"><span class="tier t-working">Working</span></span><span class="pill">Study time <b>≈ 3 h</b></span><span class="pill">File <b>{FILE}</b></span></div>
  <div class="tags"><span class="tl">Prerequisites</span><a class="chip" href="p02-t01-programs-languages-and-runtimes.html">P02-T01</a><a class="chip" href="p01-t03-operating-systems-processes-and-services.html">P01-T03</a></div>
  <div class="tags"><span class="tl">Key concepts</span><span class="chip">Commits and the object model</span><span class="chip">Branches and merges</span><span class="chip">Conflicts</span><span class="chip">Rebase, revert and reset</span><span class="chip">Pull requests and review</span><span class="chip">Trunk-based development</span><span class="chip">Secrets in history</span></div>
</div>
<div class="content">
'''
body = sec('01', 'concept', 'The concept from first principles', 'How Git records work, and how a team shares and reviews it', '\n'.join(s01.S01))
body += sec('02', 'why', 'Why it matters to an architect', 'The repository is the system of record for change', s02.S02)
body += sec('03', 'experts', 'How experts think about it', 'The questions they ask about how a team integrates work', s02.S03)
body += sec('04', 'examples', 'Worked examples', 'Writing a pull request, reviewing one, and responding to a leaked key', s02.S04)
body += sec('05', 'decision', 'Making the decision', 'Choosing a branching strategy and review rules', s02.S05)
body += sec('06', 'fails', 'How it fails', 'What you see, what is happening, how to confirm and fix it', s02.S06)
body += sec('07', 'antipatterns', 'Anti-patterns', 'Habits that look reasonable and cost time, quality or data', s02.S07)
body += sec('08', 'assess', 'How to assess and investigate', 'Assessing a team\'s practice, or tracing a change, one question per step', s02.S08)
body += sec('09', 'security-cost', 'Security, cost and compliance', 'What the repository decides about risk, money and duties', s02.S09)
body += sec('10', 'project', 'Hands-on project', 'Make, share, break and repair a real history', s02.S10)
body += sec('11', 'scenarios', 'Real-world scenarios', 'Composite cases, each with a lesson of its own', s02.S11)
body += sec('12', 'misconceptions', 'Common misconceptions', 'Plausible, and wrong', s02.S12)
foot = f'''</div>

<div class="foot">
  <span>Solution Architecture · AI &amp; Integration · {ID} {TITLE}</span>
  <span><a href="sa_curriculum.html#p02-t02">Syllabus entry</a> · <a href="{QB}">Question bank</a> · <a href="{NEXT}">Next: {NEXT_T}</a></span>
</div>
</main>
<a class="iconbtn totop" href="#" aria-label="Back to top">↑ Top</a>
{scripts}'''
html_out = head + body + foot
open('/home/claude/p02t02/out/' + FILE, 'w').write(html_out)
print(len(html_out))
