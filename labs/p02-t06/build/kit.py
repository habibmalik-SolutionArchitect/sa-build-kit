"""Helpers for the P02-T06 page (from P02-T01's kit; carriage returns rendered as a terminal shows them): code blocks rendered from capture files, so output lines
match the captures by construction, plus small HTML helpers."""
import html, re

import os
HERE = os.path.dirname(os.path.abspath(__file__))
CAP = os.environ.get('P02T06_CAP', os.path.join(HERE, '..', 'cap', ''))
LAB = os.environ.get('P02T06_LAB', os.path.join(HERE, '..', 'lab', ''))
E = html.escape


def mk(n):
    return f'<span class="mk">{n}</span>'


def block(header, lang, lines):
    """lines: list of (cls, text, marker or None, highlight bool). cls in cmd/out/cmt."""
    body = []
    for cls, text, mark, hl in lines:
        c = cls + (' hl' if hl else '')
        m = mk(mark) if mark else ''
        body.append(f'<span class="{c}">{E(text)}{m}</span>')
    return (f'<div class="code"><div class="code-head"><span>{header}</span><span class="lang">{lang}</span>'
            f'<button class="copy" type="button">Copy</button></div><pre><code>' + '\n'.join(body) + '</code></pre></div>')


def from_text(text, marks=None, cmd_prefix='$ ', keep=None, all_out=False):
    """Turn captured text into block lines. marks: {substring: n}; first line containing the
    substring gets the marker and a highlight. keep: optional predicate on line text."""
    marks = dict(marks or {})
    out = []
    for raw in text.rstrip('\n').split('\n'):
        raw = raw.split('\r')[-1] if '\r' in raw else raw
        if keep and not keep(raw):
            continue
        cls = 'cmd' if ((raw.startswith(cmd_prefix) or re.match(r'^[a-z]+ \$ ', raw)) and not all_out) else 'out'
        mark = None
        for k in list(marks):
            if k in raw:
                mark = marks.pop(k)
                break
        out.append((cls, raw, mark, mark is not None))
    if marks:
        raise SystemExit(f'markers not placed: {marks}')
    return out


def cap(name, **kw):
    return from_text(open(CAP + name).read(), **kw)


def src(path, marks=None):
    """A source file from the lab, all lines as body text."""
    return from_text(open(LAB + path).read(), marks=marks, all_out=True)


def mtable(rows, head=('#', 'Line', 'Meaning')):
    """rows: (n, item, meaning) -> marker table."""
    tr = ''.join(f'<tr><td>{mk(n)}</td><td>{a}</td><td>{b}</td></tr>' for n, a, b in rows)
    return (f'<div class="tw"><table><thead><tr>' + ''.join(f'<th>{h}</th>' for h in head) +
            f'</tr></thead><tbody>{tr}</tbody></table></div>')


def table(head, rows, cls='tw'):
    th = ''.join(f'<th>{h}</th>' for h in head)
    tr = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows)
    return f'<div class="{cls}"><table><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>'


def fcard(id_, name, badge, see, real, confirm, fix, prevent):
    return (f'<div class="fcard" id="{id_}"><div class="fcard-head"><span class="fname">{name}</span>'
            f'<span class="badge b-{badge.lower()}">{badge}</span></div><div class="fgrid">'
            f'<div><span class="fl">What you see</span>{see}</div>'
            f'<div><span class="fl">What is actually happening</span>{real}</div>'
            f'<div><span class="fl">How to confirm</span>{confirm}</div>'
            f'<div><span class="fl">Fix</span>{fix}</div>'
            f'<div class="wide"><span class="fl">Prevention</span>{prevent}</div></div></div>')


def ap(label, title, assumption, damage, fix):
    return (f'<div class="ap"><div class="ap-label">{label}</div><div class="ap-title">{title}</div>'
            f'<p class="ap-row"><b>Assumption:</b> {assumption}</p><p class="ap-row"><b>Damage:</b> {damage}</p>'
            f'<p class="ap-fix"><b>Fix:</b> {fix}</p></div>')


def scen(sector, title, situation, first, cause, numbers, lesson):
    return (f'<div class="scen-card"><div class="sh"><span class="sector">{sector}</span><span class="st">{title}</span></div>'
            f'<div class="sb"><p><b>Situation:</b> {situation}</p><p><b>First reading:</b> {first}</p>'
            f'<p><b>Real cause:</b> {cause}</p><p><b>The numbers:</b> {numbers}</p>'
            f'<p class="lesson"><b>Lesson:</b> {lesson}</p></div></div>')


def myth(belief, reality):
    return (f'<div class="myth"><div class="belief"><span class="fl">Belief</span>{belief}</div>'
            f'<div class="reality"><span class="fl">Reality</span>{reality}</div></div>')


def sec(num, id_, title, tagline, body, h=262):
    return (f'<!-- {num} -->\n<section class="sec" style="--h:{h}"><div class="sec-head"><div class="num">Section {num}</div>'
            f'<h2 id="{id_}">{title}</h2><p class="tagline">{tagline}</p></div>\n{body}\n</section>\n')
