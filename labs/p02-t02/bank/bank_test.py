import json, re, sys
from playwright.sync_api import sync_playwright
path = sys.argv[1]
s = open(path).read()
Q = json.loads(re.search(r'id="qdata">(.*?)</script>', s, flags=re.S).group(1))
page = open(sys.argv[2]).read()
ids = set(re.findall(r'id="([^"]+)"', page))
assert all(q['anchor'] in ids for q in Q), 'anchor missing'
with sync_playwright() as p:
    b = p.chromium.launch()
    for w, block in ((1440, False), (390, False), (1440, True)):
        ctx = b.new_context(viewport={'width': w, 'height': 900})
        if block:
            ctx.add_init_script("Object.defineProperty(window,'localStorage',{get(){throw new Error('blocked')}});")
        pg = ctx.new_page(); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.route('**/fonts.googleapis.com/**', lambda r: r.abort())
        pg.goto('file://' + path)
        btn = pg.locator('#sets button, #sets [role=button], #sets a').filter(has_text='Full run').first
        btn.click()
        links = set()
        for i, q in enumerate(Q):
            pick = q['answer'] if i % 2 == 0 else (q['answer'] + 1) % 4
            pg.keyboard.press(str(pick + 1))
            for a in pg.locator('#fb a').all():
                links.add(a.get_attribute('href'))
            pg.keyboard.press('Enter')
        pg.wait_for_timeout(300)
        score = pg.locator('#scores').inner_text()
        hs = pg.evaluate('document.documentElement.scrollWidth > document.documentElement.clientWidth')
        print(w, 'storage blocked' if block else '', '| score:', score.replace('\n', ' ')[:80], '| links:', len(links),
              '| page ok:', all(l.split('#')[0].endswith('p02-t02-git-and-collaborative-development.html') for l in links),
              '| hscroll', hs, '| errors', errs, '| storenote', pg.locator('#storenote').inner_text()[:60] if block else '')
        ctx.close()
    b.close()
