#!/usr/bin/env python3
"""Point P01 outputs and shared docs at the second reorder (11 December 2026).

Fixes from the review first (exact replacements, each matching once), then the
remap from tools/reorder2_map.py. P01 files and the plain-text docs use the
upper-case phase remap only, so lab image names such as p10lab are untouched;
topic_template.html also needs its lower-case ids and file names remapped.
Run from the repo root.
"""
import sys
from pathlib import Path

sys.path.insert(0, "tools")
from reorder2_map import remap  # noqa: E402

P = Path("project")
FIXES = {
    P / "p01/p01-t02-data-representation-and-units.html": [
        ("the security tokens in P10-T07 use it", "the security tokens met in P06-T01 and validated in P10-T07 use it")],
    P / "p01/p01-t02-data-representation-and-units-questions.html": [
        ("Security tokens (P10-T07) use it", "Security tokens (P06-T01, validated in P10-T07) use it")],
    P / "claude/p02_build_plan.md": [
        ("(P10-T04, P10-T10)", "(P10-T04 contracts, P10-T05 versioning, P10-T03 and P11-T09 API-led layers)"),
        ("Keep it brief: P01-T02 deferred float representation to P03, so P03 owns the detail.",
         "P01-T02 deferred float representation to P03, but no P03 topic teaches number representation, so T04 teaches the practical rule (Decimal for money and readings) and why binary floats cannot hold most decimal fractions exactly, at the depth that rule needs."),
    ],
    P / "claude/market_audit_2026-12.md": [
        ("Audit date: 10 December 2026. This version replaces the two earlier drafts from the same day.\n\n**Note on topic IDs:** the IDs in this report are those of Draft 0.5 as first issued. Later on 10 December 2026 the syllabus was reordered (Craft became P05, Security P06, Delivery P07; enterprise architecture and commercial topics moved into P16; several topics moved between phases). The report is left as written; the build log entry \"Spec change: syllabus reordered for coherent learning\" gives the old-to-new mapping (for example P05-T03 is now P06-T02, P09-T17 is now P09-T06 and P16-T03 is now P16-T09). It's built on a coded sample of 203 full adverts, against the 24 in the previous draft.",
         "Audit date: 10 December 2026. This version replaces the two earlier drafts from the same day. It's built on a coded sample of 203 full adverts, against the 24 in the previous draft.\n\n**Note on topic IDs:** the IDs in this report are those of Draft 0.5 as first issued. The syllabus was then reordered twice: on 10 December 2026 (Craft became P05, Security P06, Delivery P07; several topics moved between phases) and on 11 December 2026 as Draft 0.6 (integration became P09–P10 and enterprise platforms and sectors P11; enterprise architecture and the commercial topics became P16, and leadership and getting hired P17). The report is left as written; the build log entries \"Spec change: syllabus reordered for coherent learning\" and \"Spec change: second reorder\" give the mappings. For example, P05-T03 is now P06-T02, P09-T17 is now P11-T06, and P16-T03 is still P16-T03 (Architecture strategy)."),
    ],
}
for path, pairs in FIXES.items():
    s = path.read_text(encoding="utf-8")
    for old, new in pairs:
        assert s.count(old) == 1, (path, old[:60], s.count(old))
        s = s.replace(old, new)
    path.write_text(s, encoding="utf-8")

targets = sorted(p for p in (P / "p01").rglob("*") if p.suffix in (".html",) ) + [
    P / "volatile_facts.html", P / "claude/p02_build_plan.md"]
total = {}
for path in targets:
    s = path.read_text(encoding="utf-8")
    st = {}
    new = remap(s, lowercase_phase=False, stats=st)
    if new != s:
        path.write_text(new, encoding="utf-8")
        print(path, st)
s = (P / "topic_template.html").read_text(encoding="utf-8")
st = {}
(P / "topic_template.html").write_text(remap(s, lowercase_phase=True, stats=st), encoding="utf-8")
print("topic_template.html", st)
