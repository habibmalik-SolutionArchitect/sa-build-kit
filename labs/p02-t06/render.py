import sys, json
from playwright.sync_api import sync_playwright
page_path = sys.argv[1]
with sync_playwright() as p:
    b = p.chromium.launch()
    for w in (1440, 390):
        pg = b.new_page(viewport={'width': w, 'height': 900})
        errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.on('console', lambda m: errs.append('console:' + m.text) if m.type == 'error' else None)
        pg.route('**/fonts.googleapis.com/**', lambda r: r.abort())
        pg.goto('file://' + page_path)
        pg.wait_for_timeout(500)
        res = pg.evaluate('''() => {
          const ids = [...document.querySelectorAll('[id]')].map(e => e.id);
          const dup = ids.filter((x, i) => ids.indexOf(x) !== i);
          const missing = [...document.querySelectorAll('a[href^="#"]')].map(a => a.getAttribute('href').slice(1)).filter(h => h && !document.getElementById(h));
          const sub = JSON.parse(document.getElementById('subdata').textContent);
          const subMissing = []; for (const k in sub) { if (!document.getElementById(k)) subMissing.push(k); sub[k].items.forEach(i => { if (!document.getElementById(i[1])) subMissing.push(i[1]); }); }
          const hscroll = document.documentElement.scrollWidth > document.documentElement.clientWidth;
          const overflow = [];
          document.querySelectorAll('svg').forEach(s => { const vb = s.viewBox.baseVal; s.querySelectorAll('text').forEach(t => { const bb = t.getBBox(); if (bb.x < vb.x - 1 || bb.y < vb.y - 1 || bb.x + bb.width > vb.x + vb.width + 1 || bb.y + bb.height > vb.y + vb.height + 1) overflow.push(t.textContent); }); });
          return {dup, missing, subMissing, hscroll, overflow};
        }''')
        print(w, json.dumps(res), 'errors:', [e for e in errs if 'fonts' not in e])
        if w == 1440:
            pg.screenshot(path='/home/claude/p02t06/shot1440.png', full_page=False)
            [pg.query_selector('#'+d).screenshot(path='/home/claude/p02t06/'+d+'.png') for d in ('dg-deadline', 'ex-review', 'f-trickle')]
    b.close()
