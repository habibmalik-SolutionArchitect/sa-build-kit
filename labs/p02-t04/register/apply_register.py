"""Apply the P02-T04 register rows to volatile_facts.html. Each replacement must match once."""
import sys
P = sys.argv[1]
s = open(P, encoding='utf-8').read()
def rep(old, new):
    global s
    n = s.count(old); assert n == 1, (n, old[:90]); s = s.replace(old, new)
def row(fact, value, used, checked, source, status):
    return f'<tr><td><strong>{fact}</strong></td><td>{value}</td><td>{used}</td><td>{checked}</td><td>{source}</td><td>{status}</td></tr>'
def after_row(name, new):
    global s
    i = s.index(f'<strong>{name}</strong>'); end = s.index('</tr>', i) + 5
    s = s[:end] + new + s[end:]

rep('P01-T12; P01-T14; P01-T15; P02-T01; P02-T03</td><td>15 Dec 2026</td><td><a href="https://www.python.org/downloads/">',
    'P01-T12; P01-T14; P01-T15; P02-T01; P02-T03; P02-T04</td><td>15 Dec 2026</td><td><a href="https://www.python.org/downloads/">')
rep("P02-T01's, P02-T02's and P02-T03's on 29.10.1 (15 Dec 2026)</td><td>Set-up; P01-T01; P01-T02; P01-T04; P01-T05; P01-T06; P01-T07; P01-T08; P01-T09; P01-T10; P01-T11; P01-T12; P01-T13; P01-T14; P01-T15; P02-T01; P02-T02; P02-T03</td>",
    "P02-T01's to P02-T04's on 29.10.1 (15 Dec 2026)</td><td>Set-up; P01-T01; P01-T02; P01-T04; P01-T05; P01-T06; P01-T07; P01-T08; P01-T09; P01-T10; P01-T11; P01-T12; P01-T13; P01-T14; P01-T15; P02-T01; P02-T02; P02-T03; P02-T04</td>")

new = row('pip and pip-tools',
          'pip 26.3.1 (10 December 2026); 26.3 released 2 November 2026 (final quarterly feature release of 2026; new feature release every three months). 26.1 (April 2026) added experimental support for reading and installing lock files (<code>pylock.toml</code>). The <code>python:3.15-slim</code> image of 8 December 2026 includes pip 26.3. pip-tools 7.7.0 (16 November 2026): <code>pip-compile --generate-hashes</code>. Debian and Ubuntu system Pythons refuse <code>pip install</code> outside a virtual environment (externally managed environment)',
          'P02-T04', '15 Dec 2026',
          '<a href="https://pypi.org/project/pip/">PyPI: pip</a>; <a href="https://discuss.python.org/t/announcement-pip-26-3-release/109822">pip 26.3 announcement</a>; <a href="https://discuss.python.org/t/announcement-pip-26-1-release/107108">pip 26.1 announcement</a>; <a href="https://pypi.org/project/pip-tools/">PyPI: pip-tools</a>',
          'Verified; recheck quarterly') + \
      row('uv',
          'uv 0.13.15 (12 December 2026), from Astral; free and open source. 0.13.0 (9 October 2026) made Python 3.15 the default. <code>uv init</code> uses the <code>uv_build</code> backend and writes <code>requires-python</code> from the interpreter found. Prefers Python versions it manages over the system Python when both satisfy <code>requires-python</code> (observed 15 Dec 2026). <code>uv python pin</code> refuses a version outside <code>requires-python</code>. <code>uv sync --locked</code> fails if <code>uv.lock</code> is out of date',
          'P02-T04', '15 Dec 2026',
          '<a href="https://pypi.org/project/uv/">PyPI: uv</a>; <a href="https://newreleases.io/project/pypi/uv/release/0.13.0">uv 0.13.0 release notes</a>; build-lab captures c05 and c06 (<code>labs/p02-t04/cap/</code> in sa-build-kit)',
          'Verified; recheck (frequent releases)')
after_row('SAFe versions and terms', new)
after_row('Git lab tools and behaviour', row('Python lab tools and behaviour',
          '<code>python:3.15-slim</code> (digest sha256:b70a7fb3…, created 8 December 2026): Python 3.15.3 on Debian 13.8, pip 26.3. Lab library tabulate 0.10.0. Observed 15 Dec 2026, one run each: 28 packages from ten requirements installed in 14.46 s by pip without cache, 2.02 s by uv with an empty cache, 0.20 s with a warm cache. uv downloaded CPython 3.14.11 (31.2 MiB). uv warns when its cache and the project are on different file systems; <code>UV_LINK_MODE=copy</code> silences it. A float <code>0.1 + 0.2</code> prints 0.30000000000000004',
          'P02-T04', '15 Dec 2026',
          'Build-lab captures c01–c07 (<code>labs/p02-t04/cap/</code> in sa-build-kit)',
          'Verified; timings vary by machine and network'))
rep('<span class="pill"><b>185</b> facts verified</span>', '<span class="pill"><b>188</b> facts verified</span>')
open(P, 'w', encoding='utf-8').write(s)
print('ok')
