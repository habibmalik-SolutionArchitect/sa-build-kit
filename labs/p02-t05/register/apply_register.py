"""Apply the P02-T05 register rows to volatile_facts.html. Each replacement must match once."""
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

rep('P01-T12; P01-T14; P01-T15; P02-T01; P02-T03; P02-T04</td><td>15 Dec 2026</td><td><a href="https://www.python.org/downloads/">',
    'P01-T12; P01-T14; P01-T15; P02-T01; P02-T03; P02-T04; P02-T05</td><td>15 Dec 2026</td><td><a href="https://www.python.org/downloads/">')
rep("P02-T01's to P02-T04's on 29.10.1 (15 Dec 2026)</td><td>Set-up; P01-T01; P01-T02; P01-T04; P01-T05; P01-T06; P01-T07; P01-T08; P01-T09; P01-T10; P01-T11; P01-T12; P01-T13; P01-T14; P01-T15; P02-T01; P02-T02; P02-T03; P02-T04</td>",
    "P02-T01's to P02-T05's on 29.10.1 (15 Dec 2026)</td><td>Set-up; P01-T01; P01-T02; P01-T04; P01-T05; P01-T06; P01-T07; P01-T08; P01-T09; P01-T10; P01-T11; P01-T12; P01-T13; P01-T14; P01-T15; P02-T01; P02-T02; P02-T03; P02-T04; P02-T05</td>")
rep('runs <code>.ts</code> files by stripping types without checking them</td><td>P02-T01</td>',
    'runs <code>.ts</code> files by stripping types without checking them. <code>node:26-slim</code> ran v26.15.0 on 15 Dec 2026 (P02-T05 capture)</td><td>P02-T01; P02-T05</td>')
rep('follow the Data Standards Catalogue</td><td>P01-T12; P09</td>', 'follow the Data Standards Catalogue</td><td>P01-T12; P02-T05; P09</td>')
rep('Data transfer within the same availability zone: free. Illustrative, excluding VAT</td><td>P01-T08</td>',
    'Data transfer within the same availability zone: free. Illustrative, excluding VAT</td><td>P01-T08; P02-T05</td>')

new = row('JSON Schema version',
          'Current published version 2020-12 (previous 2019-09). IETF standardisation under way: draft-ietf-jsonschema-json-schema, revision -04 published October 2026; the project plans yearly, versioned releases named like "v1/2026". The jsonschema Python library 4.26.0 validates 2020-12',
          'P02-T05', '15 Dec 2026',
          '<a href="https://json-schema.org/specification">json-schema.org: Specification</a>; <a href="https://datatracker.ietf.org/doc/draft-ietf-jsonschema-json-schema/">IETF: draft-ietf-jsonschema-json-schema</a>',
          'Verified; recheck for a new release') + \
      row('YAML specification and Python parsers',
          'YAML 1.2 (revision 1.2.2, October 2021) is current. PyYAML 6.0.5 (15 December 2026) follows YAML 1.1: <code>yes</code>, <code>no</code>, <code>on</code>, <code>off</code> (any case) load as booleans, <code>0755</code> as octal 493. ruamel.yaml 0.19.1 follows YAML 1.2: those stay strings and <code>0755</code> is 755. Both load <code>3.10</code> as the float 3.1 and an unquoted date as a date. <code>yaml.safe_load</code> refuses <code>!!python/object</code> tags; <code>yaml.unsafe_load</code> runs them (observed 15 Dec 2026)',
          'P02-T05', '15 Dec 2026',
          '<a href="https://yaml.org/spec/1.2.2/">YAML 1.2.2 specification</a>; <a href="https://pypi.org/project/PyYAML/">PyYAML</a>; <a href="https://pypi.org/project/ruamel.yaml/">ruamel.yaml</a>; build-lab capture c03',
          'Verified') + \
      row('XML parser defaults and defusedxml',
          'Observed 15 Dec 2026 with an external file entity: lxml 6.2.1 resolves it only when the parser is created with <code>resolve_entities=True</code>; by default it fails with "Entity not defined"; Python\'s ElementTree fails with "undefined entity"; defusedxml 0.7.1 (last release March 2021) raises <code>EntitiesForbidden</code>',
          'P02-T05', '15 Dec 2026',
          '<a href="https://pypi.org/project/defusedxml/">defusedxml</a>; <a href="https://pypi.org/project/lxml/">lxml</a>; build-lab capture c05',
          'Verified; recheck on new lxml or Python versions') + \
      row('Excel automatic data conversion',
          'By default Excel removes leading zeros from numeric text, converts numbers longer than 15 digits to scientific notation (losing digits), converts text around "E" to scientific notation and converts date-like text to dates, when opening CSV or text files and when pasting. Excel for Microsoft 365 (Windows and Mac) and Excel 2024 let users switch these conversions off (File, Options, Data, Automatic Data Conversion); the defaults remain on',
          'P02-T05', '15 Dec 2026',
          '<a href="https://support.microsoft.com/en-gb/excel/set-automatic-data-conversions">Microsoft: Set automatic data conversions</a>; <a href="https://support.microsoft.com/en-us/excel/keeping-leading-zeros-and-large-numbers">Microsoft: Keeping leading zeros and large numbers</a>',
          'Verified; recheck yearly')
after_row('uv', new)
after_row('Python lab tools and behaviour', row('Data-format lab tools and behaviour',
          'Lab libraries (P02-T05): PyYAML 6.0.5, ruamel.yaml 0.19.1, lxml 6.2.1, defusedxml 0.7.1, jsonschema 4.26.0 on Python 3.15.3. Python\'s <code>json</code> writes <code>NaN</code> unless <code>allow_nan=False</code>; Node.js v26.15.0 reads 9007199254740993 as 9007199254740992. 50,000 readings: CSV 2,850,059 bytes, JSON 8,600,003, YAML 6,750,000, XML 8,100,089; gzip -9: 370,664, 425,326, 420,931 and 427,197',
          'P02-T05', '15 Dec 2026',
          'Build-lab captures c00–c09 (<code>labs/p02-t05/cap/</code> in sa-build-kit)',
          'Verified'))
rep('<span class="pill"><b>188</b> facts verified</span>', '<span class="pill"><b>193</b> facts verified</span>')
open(P, 'w', encoding='utf-8').write(s)
print('ok')
