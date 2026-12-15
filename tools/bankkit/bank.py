#!/usr/bin/env python3
"""Build a topic question bank from a question source, using an existing bank as the template.

Rebuilt 15 Dec 2026 from the P01-T15 bank (the earlier bankkit was lost with its sandbox).
The template supplies the CSS, layout and player script; this script replaces the topic's
metadata, links, hue, storage key and question data.

Usage:
  python3 tools/bankkit/bank.py --template project/p01/p01-t15-a-web-request-end-to-end-questions.html \
      --page project/p02/p02-t01-programs-languages-and-runtimes.html --questions Q.py --seed 2026121501 \
      --id P02-T01 --phase "Phase 02 — Software Engineering for Architects" --hue 262 \
      --next p02-t02-git-and-collaborative-development.html --next-title "P02-T02 Git and collaborative development" \
      --out project/p02/p02-t01-programs-languages-and-runtimes-questions.html

Q.py defines Q: a list of (layer, anchor, stem, correct, [three distractors], explanation).
Checks: every anchor exists on the page; labels come from the page's headings or failure-card
titles; four distinct options; answer positions spread evenly (seeded); the correct option is not
the longest by more than 3 characters (reported, not fixed).
"""
import argparse, html, importlib.util, json, random, re, sys
from collections import Counter

ap = argparse.ArgumentParser()
for a in ('template', 'page', 'questions', 'id', 'phase', 'next', 'next_title', 'out'):
    ap.add_argument('--' + a.replace('_', '-'), required=True)
ap.add_argument('--seed', type=int, required=True)
ap.add_argument('--hue', type=int, required=True)
o = ap.parse_args()

page = open(o.page, encoding='utf-8').read()
pagefile = o.page.split('/')[-1]
title = html.unescape(re.search(r'<h1><span class="grad">(.*?)</span></h1>', page).group(1))
labels = {}
for m in re.finditer(r'<(h2|h3|h4) id="([^"]+)">(.*?)</\1>', page):
    labels[m.group(2)] = html.unescape(re.sub('<[^>]+>', '', m.group(3)))
for m in re.finditer(r'<div class="fcard" id="([^"]+)"><div class="fcard-head"><span class="fname">(.*?)</span>', page):
    labels[m.group(1)] = html.unescape(re.sub('<[^>]+>', '', m.group(2)))
for m in re.finditer(r'<div class="callout frame" id="([^"]+)">', page):
    labels[m.group(1)] = 'Expert frame'

spec = importlib.util.spec_from_file_location('qsrc', o.questions)
qs = importlib.util.module_from_spec(spec); spec.loader.exec_module(qs)
rng = random.Random(o.seed)
n = len(qs.Q)
positions = [i % 4 for i in range(n)]
rng.shuffle(positions)
data, problems, longest = [], [], []
for i, (layer, anchor, stem, correct, wrong, expl) in enumerate(qs.Q):
    if anchor not in labels:
        problems.append(f'Q{i+1:02d}: anchor {anchor} not on page')
    opts = list(wrong)
    if len(opts) != 3 or len(set(opts + [correct])) != 4:
        problems.append(f'Q{i+1:02d}: options not four distinct')
    rng.shuffle(opts)
    pos = positions[i]
    opts.insert(pos, correct)
    if len(correct) > max(len(w) for w in wrong) + 3:
        longest.append(f'Q{i+1:02d} (+{len(correct) - max(len(w) for w in wrong)})')
    data.append({'id': f'Q{i+1:02d}', 'layer': layer, 'anchor': anchor, 'label': labels.get(anchor, anchor),
                 'stem': stem, 'options': opts, 'answer': pos, 'explanation': expl})

t = open(o.template, encoding='utf-8').read()
tid = re.search(r'<title>(P\d\d-T\d\d) Question bank', t).group(1)
tfile = re.search(r"PAGE='([^']+)'", t).group(1)
ttitle = html.unescape(re.search(r'<h1><span class="grad">(.*?)</span></h1>', t).group(1))
low, tlow = o.id.lower(), tid.lower()
qfile = pagefile.replace('.html', '-questions.html')

def one(old, new):
    global t
    c = t.count(old)
    if c != 1:
        sys.exit(f'template: expected one "{old[:60]}", found {c}')
    t = t.replace(old, new)

counts = Counter(q['layer'] for q in data)
t = re.sub(r'<script type="application/json" id="qdata">.*?</script>',
           lambda m: '<script type="application/json" id="qdata">' + json.dumps(data, ensure_ascii=False) + '</script>', t, flags=re.S)
one(f"PAGE='{tfile}'", f"PAGE='{pagefile}'")
one(f"KEY='sa-qb-{tlow}'", f"KEY='sa-qb-{low}'")
one(f'<title>{tid} Question bank — {html.escape(ttitle, quote=False)}</title>', f'<title>{o.id} Question bank — {html.escape(title, quote=False)}</title>')
t = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="Solution Architecture · Question bank · {o.id} {html.escape(title)}">', t, count=1)
one(f'<span>· {tid} question bank</span>', f'<span>· {o.id} question bank</span>')
nav = re.search(r'<nav class="docnav".*?</nav>', t, flags=re.S).group(0)
t = t.replace(nav, f'<nav class="docnav" aria-label="Topic navigation"><a href="{pagefile}"><span class="n">←</span><span class="t">{o.id} topic page</span></a>'
                   f'<a href="sa_curriculum.html#{low}"><span class="n">SA</span><span class="t">Syllabus entry</span></a>'
                   f'<a href="{o.next}"><span class="n">→</span><span class="t">{o.next_title.split(" ")[0]}</span></a></nav>')
t = re.sub(r'<div class="kicker">.*?</div>', f'<div class="kicker">{o.id} · Question bank · {o.phase}</div>', t, count=1)
t = re.sub(r'<h1><span class="grad">.*?</span></h1>', f'<h1><span class="grad">{html.escape(title, quote=False)}</span></h1>', t, count=1)
t = re.sub(r'<div class="meta">.*?</div>',
           f'<div class="meta"><span class="pill"><b>{n}</b> questions</span><span class="pill">Recall <b>{counts["Recall"]}</b></span>'
           f'<span class="pill">Applied <b>{counts["Applied"]}</b></span><span class="pill">Judgement <b>{counts["Judgement"]}</b></span>'
           f'<span class="pill">File <b>{qfile}</b></span></div>', t, count=1)
t = t.replace(f'href="{tfile}"', f'href="{pagefile}"')
t = re.sub(r'<section class="sec" style="--h:\d+">', f'<section class="sec" style="--h:{o.hue}">', t)
foot = re.search(r'<div class="foot">.*?</div>', t, flags=re.S).group(0)
t = t.replace(foot, f'<div class="foot">\n  <span>Solution Architecture · AI &amp; Integration · {o.id} question bank</span>\n'
                    f'  <span><a href="{pagefile}">Topic page</a> · <a href="{o.next}">Next: {html.escape(o.next_title, quote=False)}</a></span>\n</div>')
if tid in t.replace(o.id, '') or tlow in t:
    left = sorted(set(re.findall(re.escape(tid) + '|' + re.escape(tlow), t)))
    problems.append(f'template id left in output: {left}')
open(o.out, 'w', encoding='utf-8').write(t)
print(f'{n} questions: ' + ', '.join(f'{k} {v}' for k, v in counts.items()))
print('positions A–D:', [Counter(q['answer'] for q in data)[i] for i in range(4)])
print('correct longest by >3:', len(longest), longest)
print('problems:', problems or 'none')
