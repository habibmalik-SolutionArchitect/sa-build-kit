#!/usr/bin/env python3
"""S5 prose word count for a topic page (method fixed by the 1 Dec 2026 review).

Counts the text of every <p> and <li> inside Sections 01-12 (section.sec), including
callouts (.callout) and diagnostic steps (ol.diag). Excludes headings, tables, code,
figures and captions, definition lists (dl.defs), the layer chain (ol.chain), failure
cards (.fcard), anti-patterns (.ap), scenario cards (.scen-card), misconceptions (.myth),
the hands-on project box (.project) and template notes (.tmpl-note). Section taglines count, as in the 1 Dec 2026 figures.

Usage: python3 tools/wordcount.py PAGE.html [PAGE.html ...]
"""
import sys
from html.parser import HTMLParser

EXCLUDE_TAGS = {'table', 'pre', 'figure', 'figcaption', 'svg', 'h1', 'h2', 'h3', 'h4', 'script', 'style'}
EXCLUDE_CLASSES = {'defs', 'chain', 'fcard', 'ap', 'scen-card', 'myth', 'project', 'tmpl-note', 'code'}
VOID = {'br', 'img', 'hr', 'meta', 'link', 'input', 'source', 'wbr', 'col', 'area', 'base', 'embed', 'param', 'track'}


class Counter(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []          # (tag, excluded, counted_block, in_section)
        self.words = 0
        self.buf = []

    def _state(self):
        excluded = any(s[1] for s in self.stack)
        block = any(s[2] for s in self.stack)
        insec = any(s[3] for s in self.stack)
        return excluded, block, insec

    def handle_starttag(self, tag, attrs):
        if tag in VOID:
            return
        a = dict(attrs)
        classes = set((a.get('class') or '').split())
        excl = tag in EXCLUDE_TAGS or bool(classes & EXCLUDE_CLASSES)
        insec = tag == 'section' and 'sec' in classes
        excluded, block, _ = self._state()
        counted = tag in ('p', 'li') and not block
        self.stack.append((tag, excl, counted, insec))

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        while self.stack:
            t = self.stack.pop()
            if t[2]:
                self.words += len(' '.join(self.buf).split())
                self.buf = []
            if t[0] == tag:
                break

    def handle_data(self, data):
        excluded, block, insec = self._state()
        if insec and block and not excluded:
            self.buf.append(data)


def count(path):
    c = Counter()
    c.feed(open(path, encoding='utf-8').read())
    return c.words


if __name__ == '__main__':
    for p in sys.argv[1:]:
        print(f'{count(p):,}\t{p}')
