"""Apply the P02-T02 register rows to volatile_facts.html. Each replacement must match once."""
import sys
P = sys.argv[1]
s = open(P, encoding='utf-8').read()
def rep(old, new):
    global s
    n = s.count(old); assert n == 1, (n, old[:90]); s = s.replace(old, new)
def row(fact, value, used, checked, source, status):
    return f'<tr><td><strong>{fact}</strong></td><td>{value}</td><td>{used}</td><td>{checked}</td><td>{source}</td><td>{status}</td></tr>'

rep('<td>2.56.0 (September 2026); Git 3.0, with compatibility breaks, is planned next</td><td>Set-up; P02</td><td>1 Dec 2026</td>',
    '<td>2.56.1 (10 November 2026); 2.56.0 released 28 September 2026. 2.98.0 in release candidates (rc2) on 15 Dec 2026. Plan agreed at the 2026 Git Contributor Summit: 2.98 in December 2026, then 2.99 (long-term support) and 3.0 together in spring 2027; 3.0 makes SHA-256 the default object format and reftable the default reference storage. Ubuntu 26.04 archive: git 2.53.0 (P02-T02 lab)</td><td>Set-up; P02; P02-T02</td><td>15 Dec 2026</td>')
rep('<a href="https://git-scm.com/downloads">git-scm.com</a></td><td>Verified; recheck for 3.0</td>',
    '<a href="https://git-scm.com/downloads">git-scm.com</a>; <a href="https://mirrors.edge.kernel.org/pub/software/scm/git/">kernel.org: Git releases</a>; <a href="https://about.gitlab.com/blog/whats-new-in-git-2-56-0/">GitLab: What\'s new in Git 2.56.0</a></td><td>Verified; recheck for 2.98 and 3.0</td>')
rep("P01-T07's to P01-T15's on 29.9.3; P02-T01's on 29.10.1 (15 Dec 2026)</td><td>Set-up; P01-T01; P01-T02; P01-T04; P01-T05; P01-T06; P01-T07; P01-T08; P01-T09; P01-T10; P01-T11; P01-T12; P01-T13; P01-T14; P01-T15; P02-T01</td>",
    "P01-T07's to P01-T15's on 29.9.3; P02-T01's and P02-T02's on 29.10.1 (15 Dec 2026)</td><td>Set-up; P01-T01; P01-T02; P01-T04; P01-T05; P01-T06; P01-T07; P01-T08; P01-T09; P01-T10; P01-T11; P01-T12; P01-T13; P01-T14; P01-T15; P02-T01; P02-T02</td>")
rep('<td>P01-T01; P01-T02; all labs; P01-T04; P01-T05; P01-T06; P01-T07; P01-T08; P01-T09; P01-T10; P01-T11; P01-T12; P01-T13; P01-T14; P01-T15</td><td>1 Dec 2026</td><td><a href="https://documentation.ubuntu.com/release-notes/26.04/">',
    '<td>P01-T01; P01-T02; all labs; P01-T04; P01-T05; P01-T06; P01-T07; P01-T08; P01-T09; P01-T10; P01-T11; P01-T12; P01-T13; P01-T14; P01-T15; P02-T02</td><td>1 Dec 2026</td><td><a href="https://documentation.ubuntu.com/release-notes/26.04/">')
rep('P01-T11; P01-T12; P01-T13; P01-T14; P02-T01</td><td>1 Dec 2026</td><td><a href="https://www.bankofengland.co.uk/boeapps/database/">',
    'P01-T11; P01-T12; P01-T13; P01-T14; P02-T01; P02-T02</td><td>1 Dec 2026</td><td><a href="https://www.bankofengland.co.uk/boeapps/database/">')

prod = [
 row('GitHub plans and prices',
     'GitHub Free: unlimited public and private repositories, but required reviewers, protected branches and code owners on private repositories need GitHub Team (or Pro for personal accounts). GitHub Team US$4 per user a month. P02-T02 example: 25 users US$100 (≈ £76.92) a month. Illustrative, converted at the rate below',
     'P02-T02', '15 Dec 2026',
     '<a href="https://github.com/pricing">GitHub pricing</a>; <a href="https://docs.github.com/en/get-started/learning-about-github/githubs-plans">GitHub Docs: GitHub\'s plans</a>', 'Verified; recheck'),
 row('GitHub secret scanning and push protection',
     'Push protection blocks pushes containing supported secret formats; free and on by default for public repositories (and push protection for users covers a user\'s pushes to any public repository). For private and internal repositories, GitHub Secret Protection: US$19 per active committer a month (a committer is active if one of their commits was pushed in the last 90 days); GitHub Code Security US$30. Available to Team and Enterprise plans since 1 April 2025',
     'P02-T02', '15 Dec 2026',
     '<a href="https://docs.github.com/en/code-security/secret-scanning/introduction/about-push-protection">GitHub Docs: push protection</a>; <a href="https://docs.github.com/en/billing/concepts/product-billing/github-advanced-security">GitHub Docs: Advanced Security licences</a>', 'Verified; recheck'),
]
end_prod = s.find('</tbody>', s.find('id="products-and-specifications"', 20000))
s = s[:end_prod] + ''.join(prod) + s[end_prod:]
lab = row('Git lab tools and behaviour',
     'Ubuntu 26.04 archive: git 2.53.0 (package 1:2.53.0-1ubuntu1.2), git-filter-repo 2.47.0. Observed 15 Dec 2026 on Docker Engine 29.10.1: commit hashes repeat exactly when names, dates and content match; default merge strategy "ort"; a rejected push reports "(fetch first)" and <code>--force-with-lease</code> reports "(stale info)" when the remote moved since the last fetch; <code>git filter-repo</code> removes the <code>origin</code> remote after rewriting; <code>.gitignore</code> does not untrack a tracked file. Reflog entries expire after 90 days by default (<code>gc.reflogExpire</code>)',
     'P02-T02', '15 Dec 2026',
     '<code>dpkg-query</code> in <code>ubuntu:26.04</code>; build-lab captures (<code>labs/p02-t02/cap/</code> in sa-build-kit); <a href="https://git-scm.com/docs/git-gc">Git docs: git gc</a>', 'Verified; archive lags upstream by design')
end_lab = s.find('</tbody>', s.find('id="lab-and-set-up-tooling"', 20000))
s = s[:end_lab] + lab + s[end_lab:]
rep('<span class="pill"><b>177</b> facts verified</span>', '<span class="pill"><b>180</b> facts verified</span>')
open(P, 'w', encoding='utf-8').write(s); print('ok')
