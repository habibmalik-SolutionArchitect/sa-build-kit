import json, os, re, sys
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from kit import *
import s01, s02

REF = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'project', 'p01', 'p01-t15-a-web-request-end-to-end.html')
ref = open(REF).read()
css = ref[ref.index('<style>'):ref.index('</style>') + 8]
scripts = ref[ref.index('<a class="iconbtn totop"'):]
scripts = scripts[scripts.index('<script>'):]

ID, FILE = 'P02-T06', 'p02-t06-calling-apis-from-code.html'
TITLE = 'Calling APIs from code'
QB = 'p02-t06-calling-apis-from-code-questions.html'
NEXT, NEXT_T = 'p02-t07-testing-and-code-quality.html', 'P02-T07 Testing and code quality'
H = 262

secs = [('concept', '01', 'The concept'), ('why', '02', 'Why it matters'), ('experts', '03', 'How experts think'),
        ('examples', '04', 'Worked examples'), ('decision', '05', 'Making the decision'), ('fails', '06', 'How it fails'),
        ('antipatterns', '07', 'Anti-patterns'), ('assess', '08', 'Assess and investigate'),
        ('security-cost', '09', 'Security, cost, compliance'), ('project', '10', 'Hands-on project'),
        ('scenarios', '11', 'Real-world scenarios'), ('misconceptions', '12', 'Misconceptions')]
sub = {
 'concept': [['The lab', 'c-lab'], ['A first call', 'c-call'], ['Reuse', 'c-reuse'], ['Timeouts', 'c-timeouts'], ['Deadlines', 'c-deadline'],
             ['Retries', 'c-retry'], ['Budgets', 'c-budget'], ['Pagination', 'c-pages'], ['Errors', 'c-errors'], ['Rate limits', 'c-rate'],
             ['Request IDs', 'c-ids'], ['Key terms', 'key-terms'], ['The layers', 'build-up'], ['Compared', 'compare']],
 'why': [], 'experts': [['Expert frame', 'expert-frame']],
 'examples': [['Sizing a bulk read', 'ex-size'], ['A call inside a deadline', 'ex-deadline'], ['Reviewing a client', 'ex-review']],
 'decision': [],
 'fails': [['Slow, not timed out', 'f-trickle'], ['Short totals', 'f-firstpage'], ['Duplicates', 'f-drift'], ['Empty and green', 'f-silent'], ['Gave up on 429', 'f-429']],
 'antipatterns': [], 'assess': [], 'security-cost': [], 'project': [], 'scenarios': [], 'misconceptions': []}
subdata = {k: {'h': H, 'label': f'Section {n}', 'items': sub[k]} for k, n, _ in secs}

nav = ''.join(f'<a href="#{k}" data-id="{k}" style="--h:{H}"><span class="no">{n}</span>{t}</a>' for k, n, t in secs)
head = f'''<!doctype html>
<html lang="en-GB" data-theme="dark">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{ID} {TITLE} — Solution Architecture</title>
<meta name="description" content="Solution Architecture · Topic page · {ID} {TITLE} · template v1.3-SA">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600;9..144,700&family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@500;600;700&display=swap" rel="stylesheet">
{css}
</head>
<body>
<div id="progress"></div>
<div class="stick">
<header class="topbar">
  <div class="brand">Solution Architecture <span>· {ID}</span></div>
  <nav class="docnav" aria-label="Topic navigation"><a href="sa_curriculum.html#phase-p02-software-engineering-for-architects"><span class="n">P02</span><span class="t">Phase overview</span></a><a class="on" href="sa_curriculum.html#p02-t06"><span class="n">SA</span><span class="t">Syllabus entry</span></a><a href="{QB}"><span class="n">QB</span><span class="t">Question bank</span></a><a href="{NEXT}"><span class="n">→</span><span class="t">{NEXT_T}</span></a></nav>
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
  <div class="meta"><span class="pill"><span class="tier t-working">Working</span></span><span class="pill">Study time <b>≈ 3.5 h</b></span><span class="pill">File <b>{FILE}</b></span></div>
  <div class="tags"><span class="tl">Prerequisites</span><a class="chip" href="p02-t04-python-fundamentals.html">P02-T04</a><a class="chip" href="p02-t05-data-formats.html">P02-T05</a><a class="chip" href="p01-t08-tcp-udp-ports-latency-and-bandwidth.html">P01-T08</a><a class="chip" href="p01-t09-reading-network-failures.html">P01-T09</a><a class="chip" href="p01-t12-http.html">P01-T12</a><a class="chip" href="p01-t13-tls-certificates-and-public-key-cryptography.html">P01-T13</a></div>
  <div class="tags"><span class="tl">Key concepts</span><span class="chip">Hypertext Transfer Protocol (HTTP) clients and connection reuse</span><span class="chip">Application programming interface (API) keys and bearer tokens in code</span><span class="chip">Connect, read and total timeouts</span><span class="chip">Retries with backoff, jitter and a budget</span><span class="chip">Offset, cursor and Link-header pagination</span><span class="chip">Status checks and problem details</span><span class="chip">Rate limits and request IDs</span></div>
</div>
</div>
<div class="content">
'''
body = sec('01', 'concept', 'The concept from first principles', 'A call that cannot hang, retries only what can succeed, and reads every page', '\n'.join(s01.S01))
body += sec('02', 'why', 'Why it matters to an architect', 'Most integrations are a client someone wrote in an afternoon', s02.S02)
body += sec('03', 'experts', 'How experts think about it', 'The questions they ask of any code that calls an API', s02.S03)
body += sec('04', 'examples', 'Worked examples', 'Sizing a bulk read, fitting retries inside a deadline, and reviewing a client', s02.S04)
body += sec('05', 'decision', 'Making the decision', 'Designing a client\'s timeouts, retries and paging', s02.S05)
body += sec('06', 'fails', 'How it fails', 'What you see, what is happening, how to confirm and fix it', s02.S06)
body += sec('07', 'antipatterns', 'Anti-patterns', 'Habits that look reasonable and cost time, quality or money', s02.S07)
body += sec('08', 'assess', 'How to assess and investigate', 'Reviewing the code that calls an API, one question per step', s02.S08)
body += sec('09', 'security-cost', 'Security, cost and compliance', 'Keys, request volumes and the terms of the API you call', s02.S09)
body += sec('10', 'project', 'Hands-on project', 'Add a reliable fetch command to rvw-tools', s02.S10)
body += sec('11', 'scenarios', 'Real-world scenarios', 'Composite cases, each with a lesson of its own', s02.S11)
body += sec('12', 'misconceptions', 'Common misconceptions', 'Plausible, and wrong', s02.S12)
foot = f'''</div>

<div class="foot">
  <span>Solution Architecture · AI &amp; Integration · {ID} {TITLE}</span>
  <span><a href="sa_curriculum.html#p02-t06">Syllabus entry</a> · <a href="{QB}">Question bank</a> · <a href="{NEXT}">Next: {NEXT_T}</a></span>
</div>
</main>
<a class="iconbtn totop" href="#" aria-label="Back to top">↑ Top</a>
{scripts}'''
html_out = head + body + foot
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'project', 'p02', FILE), 'w').write(html_out)
print(len(html_out))
