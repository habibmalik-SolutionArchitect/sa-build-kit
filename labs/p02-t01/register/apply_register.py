"""Apply the P02-T01 register rows to volatile_facts.html. Each replacement must match once."""
import sys
P = sys.argv[1]
s = open(P, encoding='utf-8').read()

def rep(old, new):
    global s
    n = s.count(old)
    assert n == 1, (n, old[:80])
    s = s.replace(old, new)

def row(fact, value, used, checked, source, status):
    return f'<tr><td><strong>{fact}</strong></td><td>{value}</td><td>{used}</td><td>{checked}</td><td>{source}</td><td>{status}</td></tr>'

# --- updated rows
rep('<td>3.15.2 (25 October 2026); 3.15 first released 9 October 2026.',
    '<td>3.15.3 (8 December 2026); 3.15 first released 9 October 2026, supported to October 2031 (five years per version). Free-threaded build supported since 3.14, not the default; experimental JIT in 3.15, off by default.')
rep('Set-up; P01-T03; P01-T04; P01-T06; P02; P01-T08; P01-T12; P01-T14; P01-T15</td><td>1 Dec 2026</td>',
    'Set-up; P01-T03; P01-T04; P01-T06; P02; P01-T08; P01-T12; P01-T14; P01-T15; P02-T01</td><td>15 Dec 2026</td>')
rep('<td><code>python:3.15-slim</code>: Python 3.15.2. <code>ubuntu:26.04</code>: 26.04.1 LTS</td><td>P01-T01; P01-T04; P01-T05; P01-T06; P01-T07; P01-T13</td><td>1 Dec 2026</td>',
    '<td><code>python:3.15-slim</code>: Python 3.15.3 on 15 Dec 2026 (3.15.2 on 1 Dec). <code>ubuntu:26.04</code>: 26.04.1 LTS. <code>eclipse-temurin:25-jdk</code> and <code>25-jre</code>: Temurin 25.0.5.1+2 on Ubuntu 26.04.1. <code>mcr.microsoft.com/dotnet/sdk:10.0</code>: SDK 10.0.405; <code>aspnet:10.0</code>: runtime 10.0.16 (Ubuntu 24.04 base). <code>node:26-slim</code>: Node.js 26.15.0, npm 11.21.3 (Debian 13). Compressed sizes: python 56 MB, JRE 122 MB, JDK 156 MB, aspnet 98 MB, .NET SDK 357 MB, node-slim 92 MB</td><td>P01-T01; P01-T04; P01-T05; P01-T06; P01-T07; P01-T13; P02-T01</td><td>15 Dec 2026</td>')
rep('<a href="https://hub.docker.com/_/python">Docker Hub: python</a>; <a href="https://hub.docker.com/_/ubuntu">Docker Hub: ubuntu</a></td>',
    '<a href="https://hub.docker.com/_/python">Docker Hub: python</a>; <a href="https://hub.docker.com/_/ubuntu">Docker Hub: ubuntu</a>; <a href="https://hub.docker.com/_/eclipse-temurin">Docker Hub: eclipse-temurin</a>; <a href="https://mcr.microsoft.com/en-us/artifact/mar/dotnet/aspnet">MCR: dotnet/aspnet</a>; <a href="https://hub.docker.com/_/node">Docker Hub: node</a></td>')
rep("P01-T07's to P01-T15's on 29.9.3</td><td>Set-up; P01-T01; P01-T02; P01-T04; P01-T05; P01-T06; P01-T07; P01-T08; P01-T09; P01-T10; P01-T11; P01-T12; P01-T13; P01-T14; P01-T15</td>",
    "P01-T07's to P01-T15's on 29.9.3; P02-T01's on 29.10.1 (15 Dec 2026)</td><td>Set-up; P01-T01; P01-T02; P01-T04; P01-T05; P01-T06; P01-T07; P01-T08; P01-T09; P01-T10; P01-T11; P01-T12; P01-T13; P01-T14; P01-T15; P02-T01</td>")
rep('separate administrative accounts not used for email or browsing, MFA for cloud services</td><td>P01-T03; P01-T07; P01-T08</td><td>1 Dec 2026</td>',
    'separate administrative accounts not used for email or browsing, MFA for cloud services. Security update management: software in scope licensed and supported, removed when unsupported, and updated within 14 days of a fix for a critical or high-risk vulnerability</td><td>P01-T03; P01-T07; P01-T08; P02-T01</td><td>15 Dec 2026</td>')
rep('Illustrative, converted at the rate below</td><td>P01-T04</td><td>1 Dec 2026</td>',
    'Illustrative, converted at the rate below</td><td>P01-T04; P02-T01</td><td>1 Dec 2026</td>')

rep('P01-T11; P01-T12; P01-T13; P01-T14</td><td>1 Dec 2026</td><td><a href="https://www.bankofengland.co.uk/boeapps/database/">',
    'P01-T11; P01-T12; P01-T13; P01-T14; P02-T01</td><td>1 Dec 2026</td><td><a href="https://www.bankofengland.co.uk/boeapps/database/">')

# --- new product rows (end of Products and specifications)
prod = [
 row('Java releases and Eclipse Temurin',
     'A feature release every six months; every two years one is LTS. Java 25 LTS (September 2025) is current LTS; Java 27 (September 2026) is non-LTS, Temurin support to March 2027. Temurin 25.0.5.1+2 in the official image on 15 Dec 2026. Free OpenJDK builds: Eclipse Temurin, Microsoft Build of OpenJDK, Amazon Corretto. Class-file major version 69 (0x45) = Java 25',
     'P02-T01', '15 Dec 2026',
     '<a href="https://adoptium.net/support/">Adoptium: support</a>; <a href="https://endoflife.date/eclipse-temurin">endoflife.date: Eclipse Temurin</a>', 'Verified'),
 row('.NET support policy and versions',
     'A release every November; even numbers LTS (three years), odd numbers STS (two years). .NET 10 LTS and .NET 11 STS (10 November 2026) both supported to November 2028; .NET 8 and .NET 9 out of support 10 November 2026. aspnet:10.0 had runtime 10.0.16 on 15 Dec 2026. .NET Framework 4.8.1 is the separate, Windows-only runtime. ASP.NET Core sets the server garbage collector on by default; the aspnet images set <code>ASPNETCORE_HTTP_PORTS=8080</code>, which a <code>Urls</code> setting overrides with a warning',
     'P02-T01', '15 Dec 2026',
     '<a href="https://dotnet.microsoft.com/platform/support/policy/dotnet-core">.NET support policy</a>; <a href="https://devblogs.microsoft.com/dotnet/">.NET Blog</a>', 'Verified'),
 row('Node.js release lines',
     'Node.js 26 Active LTS since 28 October 2026, end of life April 2029: the last line under the odd/even model. From Node.js 27 (alpha from October 2026, 27.0.0 April 2027, LTS October 2027, end of life April 2030) one major release a year, each becoming LTS, numbered by year. Node.js 18 reached end of life 30 April 2025. Node.js 26 runs <code>.ts</code> files by stripping types without checking them',
     'P02-T01', '15 Dec 2026',
     '<a href="https://nodejs.org/en/about/previous-releases">Node.js releases</a>; <a href="https://nodejs.org/en/blog/announcements/evolving-the-nodejs-release-schedule">Node.js: Evolving the release schedule</a>', 'Verified'),
 row('Oracle Java SE Universal Subscription prices',
     'Priced on total employee count, not on Java use. Oracle pricing of 8 October 2026 for organisations under 3,000 employees: US$100 a year for up to 10 employees; US$10,000 a year for up to 500; US$147.20 a year for each additional employee up to 2,999. Example on P02-T01: 1,500 employees = US$157,200 ≈ £120,923 a year. Illustrative, converted at the rate below',
     'P02-T01', '15 Dec 2026',
     '<a href="https://www.oracle.com/java/java-se-subscription/">Oracle: Java SE Subscription</a>; <a href="https://blogs.oracle.com/java/">Oracle Java blog</a>', 'Verified; recheck'),
]
end_prod = s.find('</tbody>', s.find('id="products-and-specifications"', 20000))
s = s[:end_prod] + ''.join(prod) + s[end_prod:]

# --- new lab row
lab = row('Runtime lab tools and behaviour',
     'Measured 15 Dec 2026 on Docker Engine 29.10.1, one CPU and 512 MiB per container, five starts each (P02-T01): start to first answer CPython 3.15.3 + FastAPI 0.168.1 0.58 s; Temurin 25 + Spring Boot 4.2.0 4.54 s; .NET 10.0.16 ASP.NET Core 0.42 s; Node.js 26.15.0 + Express 5.3.0 0.30 s. Memory after load 38.8, 128.1, 33.4 and 38.7 MiB. Spring Boot start 3.395 s at 1 CPU, 1.768 s at 2. Spring PetClinic (commit 3be767b): 93 library jars, 67 MB jar, 84 tests, start 14.4 s at 1 CPU and 6.7 s at 2, 268 MiB. JVM default heap 25% of the container limit (<code>MaxRAMPercentage</code>). TypeScript 7.0.2 requires <code>rootDir</code> with <code>outDir</code> (TS5011). Library versions: FastAPI 0.168.1, Uvicorn 0.57.0, Spring Boot 4.2.0, Express 5.3.0, TypeScript 7.0.2',
     'P02-T01', '15 Dec 2026',
     'Build-lab captures (<code>labs/p02-t01/cap/</code> in sa-build-kit); <a href="https://pypi.org/">PyPI</a>; <a href="https://central.sonatype.com/">Maven Central</a>; <a href="https://www.npmjs.com/">npm</a>', 'Verified; one small service, illustrative')
end_lab = s.find('</tbody>', s.find('id="lab-and-set-up-tooling"', 20000))
s = s[:end_lab] + lab + s[end_lab:]

# --- header and footer
rep('<span class="pill"><b>172</b> facts verified</span>', '<span class="pill"><b>177</b> facts verified</span>')
rep('<span class="pill">Checked <b>5 Dec 2026</b></span>', '<span class="pill">Checked <b>15 Dec 2026</b></span>')
rep('<span>Solution Architecture · Volatile Facts Register · 5 December 2026</span>', '<span>Solution Architecture · Volatile Facts Register · 15 December 2026</span>')
open(P, 'w', encoding='utf-8').write(s)
print('ok')
