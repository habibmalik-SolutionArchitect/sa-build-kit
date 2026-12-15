import json, re, sys
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from kit import *
import s01, s02

REF = '/home/claude/sa-build-kit/project/p01/p01-t15-a-web-request-end-to-end.html'
ref = open(REF).read()
css = ref[ref.index('<style>'):ref.index('</style>') + 8]
scripts = ref[ref.index('<a class="iconbtn totop"'):]
scripts = scripts[scripts.index('<script>'):]

ID, FILE = 'P02-T03', 'p02-t03-delivery-lifecycles-and-agile-working.html'
TITLE = 'Delivery lifecycles and agile working'
QB = 'p02-t03-delivery-lifecycles-and-agile-working-questions.html'
NEXT, NEXT_T = 'p02-t04-python-fundamentals.html', 'P02-T04 Python fundamentals'
H = 262

secs = [('concept', '01', 'The concept'), ('why', '02', 'Why it matters'), ('experts', '03', 'How experts think'),
        ('examples', '04', 'Worked examples'), ('decision', '05', 'Making the decision'), ('fails', '06', 'How it fails'),
        ('antipatterns', '07', 'Anti-patterns'), ('assess', '08', 'Assess and investigate'),
        ('security-cost', '09', 'Security, cost, compliance'), ('project', '10', 'Hands-on project'),
        ('scenarios', '11', 'Real-world scenarios'), ('misconceptions', '12', 'Misconceptions')]
sub = {
 'concept': [['Lifecycles', 'c-lifecycle'], ['Waterfall', 'c-waterfall'], ['Agile', 'c-agile'], ['Scrum', 'c-scrum'], ['Kanban', 'c-kanban'],
             ["Little's law", 'c-little'], ['Stories', 'c-stories'], ['Acceptance criteria', 'c-ac'], ['Ready and done', 'c-ready-done'],
             ['Estimation', 'c-estimation'], ['SAFe', 'c-safe'], ['The architect', 'c-architect'], ['Public sector', 'c-gds'],
             ['Key terms', 'key-terms'], ['The layers', 'build-up'], ['Compared', 'compare']],
 'why': [], 'experts': [['Expert frame', 'expert-frame']],
 'examples': [['Splitting an epic', 'ex-split'], ["Little's law", 'ex-flow'], ['A spike', 'ex-spike']],
 'decision': [],
 'fails': [['Velocity', 'f-velocity'], ['Undone work', 'f-done'], ['Too much WIP', 'f-wip'], ['No runway', 'f-runway']],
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
  <nav class="docnav" aria-label="Topic navigation"><a href="sa_curriculum.html#phase-p02-software-engineering-for-architects"><span class="n">P02</span><span class="t">Phase overview</span></a><a class="on" href="sa_curriculum.html#p02-t03"><span class="n">SA</span><span class="t">Syllabus entry</span></a><a href="{QB}"><span class="n">QB</span><span class="t">Question bank</span></a><a href="{NEXT}"><span class="n">→</span><span class="t">{NEXT_T}</span></a></nav>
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
  <div class="meta"><span class="pill"><span class="tier t-working">Working</span></span><span class="pill">Study time <b>≈ 2 h 45 min</b></span><span class="pill">File <b>{FILE}</b></span></div>
  <div class="tags"><span class="tl">Prerequisites</span><a class="chip" href="p02-t02-git-and-collaborative-development.html">P02-T02</a></div>
  <div class="tags"><span class="tl">Key concepts</span><span class="chip">Waterfall and stage gates</span><span class="chip">Scrum: accountabilities, events, artefacts</span><span class="chip">Kanban and work-in-progress limits</span><span class="chip">Little's law</span><span class="chip">User stories and acceptance criteria</span><span class="chip">Definition of done</span><span class="chip">Scaled Agile Framework (SAFe)</span><span class="chip">UK government service phases</span></div>
</div>
<div class="content">
'''
body = sec('01', 'concept', 'The concept from first principles', 'How teams arrange the work of building software in time, and how they describe it', '\n'.join(s01.S01))
body += sec('02', 'why', 'Why it matters to an architect', 'Designs reach users only through a team\'s lifecycle', s02.S02)
body += sec('03', 'experts', 'How experts think about it', 'The questions they ask about feedback and flow', s02.S03)
body += sec('04', 'examples', 'Worked examples', 'Splitting an epic, using Little\'s law on a slow team, and framing a spike', s02.S04)
body += sec('05', 'decision', 'Making the decision', 'Choosing a lifecycle for the work and the number of people', s02.S05)
body += sec('06', 'fails', 'How it fails', 'What you see, what is happening, how to confirm and fix it', s02.S06)
body += sec('07', 'antipatterns', 'Anti-patterns', 'Habits that look reasonable and cost time, quality or money', s02.S07)
body += sec('08', 'assess', 'How to assess and investigate', 'Assessing a delivery team, one question per step', s02.S08)
body += sec('09', 'security-cost', 'Security, cost and compliance', 'Where risk, money and duties enter the lifecycle', s02.S09)
body += sec('10', 'project', 'Hands-on project', 'Write, split, check and size the stories for one epic', s02.S10)
body += sec('11', 'scenarios', 'Real-world scenarios', 'Composite cases, each with a lesson of its own', s02.S11)
body += sec('12', 'misconceptions', 'Common misconceptions', 'Plausible, and wrong', s02.S12)
foot = f'''</div>

<div class="foot">
  <span>Solution Architecture · AI &amp; Integration · {ID} {TITLE}</span>
  <span><a href="sa_curriculum.html#p02-t03">Syllabus entry</a> · <a href="{QB}">Question bank</a> · <a href="{NEXT}">Next: {NEXT_T}</a></span>
</div>
</main>
<a class="iconbtn totop" href="#" aria-label="Back to top">↑ Top</a>
{scripts}'''
html_out = head + body + foot
open('/home/claude/p02t03/out/' + FILE, 'w').write(html_out)
print(len(html_out))
