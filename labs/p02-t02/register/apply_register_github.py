"""Second P02-T02 register change (15 Dec 2026): GitHub branch protection as observed in captures c13-c14.
Each replacement must match once."""
import sys
P = sys.argv[1]
s = open(P, encoding='utf-8').read()
def rep(old, new):
    global s
    n = s.count(old); assert n == 1, (n, old[:90]); s = s.replace(old, new)

i = s.index('<strong>GitHub secret scanning and push protection</strong>')
end = s.index('</tr>', i) + 5
new_row = ('<tr><td><strong>GitHub branch protection (observed)</strong></td>'
           '<td>Classic branch protection rule, public repository on GitHub Free (available free on public repositories; private ones need Team). '
           'Observed 15 Dec 2026 with one required approval, stale approvals dismissed, force pushes off and no bypass for administrators: '
           'a direct push is refused with "GH006: Protected branch update failed" and "Changes must be made through a pull request"; '
           'a forced push adds "Cannot force-push to this branch"; Git reports "(protected branch hook declined)"; '
           'the author\'s own approval is refused (HTTP 422, "Can not approve your own pull request"); '
           'the merge is refused (HTTP 405, "At least 1 approving review is required by reviewers with write access"); '
           'the REST API reports <code>mergeable_state</code> "blocked"</td>'
           '<td>P02-T02</td><td>15 Dec 2026</td>'
           '<td>Captures c13 and c14 (<code>labs/p02-t02/cap/</code> in sa-build-kit), repository habibmalik-SolutionArchitect/rvw-tools; '
           '<a href="https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches">GitHub Docs: About protected branches</a></td>'
           '<td>Verified; recheck (wording can change)</td></tr>')
s = s[:end] + new_row + s[end:]
rep('<span class="pill"><b>180</b> facts verified</span>', '<span class="pill"><b>181</b> facts verified</span>')
open(P, 'w', encoding='utf-8').write(s)
print('ok')
