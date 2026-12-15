"""Apply the register changes from the independent review of P02-T01 to T05 (15 Dec 2026) to volatile_facts.html.
Each replacement must match exactly once. Usage: python3 apply_register.py path/to/volatile_facts.html"""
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

# T01-C1: Oracle JDK licence terms (new row)
after_row('Oracle Java SE Universal Subscription prices', row(
    'Oracle JDK licence terms',
    'Oracle JDK 25 is under the Oracle No-Fee Terms and Conditions (NFTC), which permit free use including commercial and production use; JDK 25 updates stay under NFTC until September 2028, then move to the OTN licence. JDK 21 updates from 21.0.13 (after September 2026) and JDK 17 updates from 17.0.13 (after September 2024) are under the Oracle Technology Network licence: personal and development use only, so commercial production use needs a Java SE Universal Subscription. JDK 8 and 11 updates likewise need a subscription',
    'P02-T01', '15 Dec 2026',
    '<a href="https://www.oracle.com/java/technologies/javase/jdk-faqs.html">Oracle Java SE Licensing FAQ</a>',
    'Verified; recheck before September 2028'))
# T02-C1: reflog windows
rep('Reflog entries expire after 90 days by default (<code>gc.reflogExpire</code>)</td>',
    'Reflog entries expire after 90 days by default (<code>gc.reflogExpire</code>), and after 30 days for entries no longer reachable from the branch tip, such as a commit dropped by a reset (<code>gc.reflogExpireUnreachable</code>)</td>')
# Cyber Essentials: Used in (T02-m10, T04-M8); scope note (T01-M2)
rep('updated within 14 days of a fix for a critical or high-risk vulnerability</td><td>P01-T03; P01-T07; P01-T08; P02-T01</td>',
    'updated within 14 days of a fix that the vendor rates critical or high-risk, has a CVSS v3 score of 7 or more, or has no severity given. Bespoke and custom components of web applications are out of scope</td><td>P01-T03; P01-T07; P01-T08; P02-T01; P02-T02; P02-T04</td>')
# X-M10: D-series prices Used in
rep('<td>P01-T01; P01-T03; P01-T04; P01-T11; P01-T12</td><td>1 Dec 2026</td><td><a href="https://learn.microsoft.com/rest/api/cost-management/retail-prices/azure-retail-prices">Azure Retail Prices API</a> (<code>currencyCode=GBP</code>, <code>armRegionName=uksouth</code>, Consumption)',
    '<td>P01-T01; P01-T03; P01-T04; P01-T11; P01-T12; P02-T01</td><td>1 Dec 2026</td><td><a href="https://learn.microsoft.com/rest/api/cost-management/retail-prices/azure-retail-prices">Azure Retail Prices API</a> (<code>currencyCode=GBP</code>, <code>armRegionName=uksouth</code>, Consumption)')
# X-M10: Official runtime images Used in
rep('<td>P01-T01; P01-T04; P01-T05; P01-T06; P01-T07; P01-T13; P02-T01</td><td>15 Dec 2026</td><td><a href="https://hub.docker.com/_/python">',
    '<td>P01-T01; P01-T04; P01-T05; P01-T06; P01-T07; P01-T13; P02-T01; P02-T03; P02-T04; P02-T05</td><td>15 Dec 2026</td><td><a href="https://hub.docker.com/_/python">')
# X-M10: Docker Last checked
rep('P02-T01; P02-T02; P02-T03; P02-T04; P02-T05</td><td>1 Dec 2026</td><td><a href="https://docs.docker.com/engine/release-notes/">',
    'P02-T01; P02-T02; P02-T03; P02-T04; P02-T05</td><td>15 Dec 2026</td><td><a href="https://docs.docker.com/engine/release-notes/">')
# X-m14: Docker flags now due
rep('<td>Verified; recheck when Engine 29.10 or later is captured</td>',
    '<td>Verified on 29.9.3; recheck due (P02 runs on Engine 29.10.1 but did not exercise this; re-run at the next phase that uses Docker networks)</td>')
rep('<td>Verified; recheck on Engine 29.10 or later</td>',
    '<td>Verified on 29.9.3; recheck due (P02 runs on Engine 29.10.1 but did not exercise this; re-run at the next phase that uses Docker networks)</td>')
# T05-C3, T05-m2: YAML booleans and yaml.load
rep('<code>yes</code>, <code>no</code>, <code>on</code>, <code>off</code> (any case) load as booleans,',
    '<code>yes</code>, <code>no</code>, <code>on</code>, <code>off</code> (lower, Title or UPPER case; PyYAML does not treat <code>y</code>/<code>n</code> as booleans, and mixed case such as <code>yEs</code> stays a string) load as booleans,')
rep('<code>yaml.safe_load</code> refuses <code>!!python/object</code> tags; <code>yaml.unsafe_load</code> runs them (observed 15 Dec 2026)',
    '<code>yaml.safe_load</code> refuses <code>!!python/object</code> tags; <code>yaml.unsafe_load</code> runs them (observed 15 Dec 2026). Since PyYAML 6.0, <code>yaml.load</code> without <code>Loader=</code> raises TypeError; <code>Loader=yaml.Loader</code> or <code>UnsafeLoader</code> runs <code>!!python/object/apply</code>, <code>FullLoader</code> refuses it. ruamel.yaml (YAML 1.2) writes <code>NO</code> and <code>off</code> unquoted, which PyYAML then reads as booleans')
# T05-m15: lxml boundaries
rep('defusedxml 0.7.1 (last release March 2021) raises <code>EntitiesForbidden</code></td>',
    'defusedxml 0.7.1 (last release March 2021) raises <code>EntitiesForbidden</code>. lxml 5.0 changed the parser default to <code>resolve_entities=\'internal\'</code>; <code>iterparse</code> and <code>ETCompatXMLParser</code> still resolved external entities in every version before 6.1.0 (CVE-2026-41066, 22 April 2026)</td>')
rep('<a href="https://pypi.org/project/lxml/">lxml</a>; build-lab capture c05</td>',
    '<a href="https://pypi.org/project/lxml/">lxml</a>; <a href="https://lxml.de/changes-5.0.0.html">lxml 5.0 changes</a>; <a href="https://security.snyk.io/vuln/SNYK-PYTHON-LXML-16119103">Snyk: CVE-2026-41066</a>; build-lab capture c05</td>')
# T03-m8: dates
rep('14 July 2026: GDS announced it will rework the standard',
    '2 July 2026 (GDS blog; reported by Civil Service World 14 July): GDS announced it will rework the standard')
rep('<a href="https://www.civilserviceworld.com/news/article/gds-to-reinvent-service-standard-in-shift-from-a-static-assessment-to-living-system">Civil Service World, 14 Jul 2026</a></td>',
    '<a href="https://gds.blog.gov.uk/2026/07/02/evolving-the-service-standard-for-the-future-of-public-services/">GDS blog, 2 Jul 2026</a>; <a href="https://www.civilserviceworld.com/news/article/gds-to-reinvent-service-standard-in-shift-from-a-static-assessment-to-living-system">Civil Service World, 14 Jul 2026</a></td>')
rep('AI-Native SAFe released 23 June 2026 alongside', 'AI-Native SAFe unveiled 16 June 2026 (blog 23 June) alongside')
# T04-M8: Python 3.14 end date
rep('3.14 in bugfix; 3.13 and 3.12 security fixes only.', '3.14 in bugfix, supported to October 2030; 3.13 and 3.12 security fixes only.')
# T04-M8, T04-m1: pip row
rep('26.1 (April 2026) added experimental support for reading and installing lock files (<code>pylock.toml</code>).',
    'pip 25.1 (April 2025) added the experimental <code>pip lock</code> command, which writes <code>pylock.toml</code> (PEP 751); 26.1 (April 2026) added experimental support for installing from it with <code>-r</code>. pip 26.3\'s files on PyPI carry provenance attestations.')
# T04-M8: new row for Python code-quality tools
after_row('pip and pip-tools', row(
    'Python code-quality tools',
    'Ruff 0.17.7 (observed in the <code>python:3.15-slim</code> lab image, 15 Dec 2026; from Astral; its default rules include B006 and E722); mypy 2.4.1 (28 October 2026); setuptools 84.2.1',
    'P02-T04', '15 Dec 2026',
    '<a href="https://pypi.org/project/ruff/">PyPI: ruff</a>; <a href="https://pypi.org/project/mypy/">PyPI: mypy</a>; <a href="https://pypi.org/project/setuptools/">PyPI: setuptools</a>',
    'Verified; recheck quarterly'))
# X-m17: procps-ng upstream
rep('procps-ng 4.0.4 (4.0.6);', 'procps-ng 4.0.4 (4.0.7, 12 August 2026, checked 15 Dec 2026);')
rep('<span class="pill"><b>193</b> facts verified</span>', '<span class="pill"><b>195</b> facts verified</span>')
open(P, 'w', encoding='utf-8').write(s)
print('applied')
