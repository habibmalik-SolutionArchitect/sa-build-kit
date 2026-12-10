#!/usr/bin/env python3
"""Point the shared project docs at the reordered syllabus (10 December 2026).

volatile_facts.html, topic_template.html and claude/p02_build_plan.md are
updated to the new phase and topic numbers. The market audit is a dated report:
its IDs are left as written and a note points to the mapping in the build log.
Each replacement must match exactly once. Run from the repo root.
"""
from pathlib import Path

P = Path("project")
EDITS = {
    P / "volatile_facts.html": [
        ("10th Edition</td><td>Start Here; P07; P16", "10th Edition</td><td>Start Here; P05; P16"),
        ("tested on Terraform 1.12</td><td>Start Here; P06", "tested on Terraform 1.12</td><td>Start Here; P07"),
        ("<td>1.17.2</td><td>P06</td>", "<td>1.17.2</td><td>P07</td>"),
        ("end-of-life announcement</td><td>Set-up; P07", "end-of-life announcement</td><td>Set-up; P05"),
        ("Structurizr recheck before P07", "Structurizr recheck before P05"),
        ("In force from 24 February 2025</td><td>P09</td>", "In force from 24 February 2025</td><td>P16</td>"),
        ("<td>P01-T06; P05; P09; P01-T09;", "<td>P01-T06; P06; P09; P01-T09;"),
    ],
    P / "topic_template.html": [
        ("describing resources as code (P06-T04)", "describing resources as code (P07-T04)"),
    ],
    P / "claude" / "p02_build_plan.md": [
        ("full sessions from P07)", "full sessions from P05)"),
        ("building images (P06-T07)", "building images (P07-T07)"),
        ("CI/CD pipelines (P06), branch protection detail (P06)", "CI/CD pipelines (P07), branch protection detail (P07)"),
        ("architecture governance and design authorities (P07), ITIL (P06-T11)", "architecture governance and design authorities (P05), ITIL (P07-T11)"),
        ("OAuth flows (P05)", "OAuth flows (P06)"),
        ("pipelines in depth (P06)", "pipelines in depth (P07)"),
        ("OAuth and OIDC in depth (P05)", "OAuth and OIDC in depth (P06)"),
        ("P04-T12 (edge and front doors) and P05-T02 (OAuth flows", "P04-T13 (edge and front doors) and P06-T01 (OAuth flows"),
    ],
    P / "claude" / "market_audit_2026-12.md": [
        ("Audit date: 10 December 2026. This version replaces the two earlier drafts from the same day.",
         "Audit date: 10 December 2026. This version replaces the two earlier drafts from the same day.\n\n"
         "**Note on topic IDs:** the IDs in this report are those of Draft 0.5 as first issued. Later on 10 December 2026 the syllabus was reordered "
         "(Craft became P05, Security P06, Delivery P07; enterprise architecture and commercial topics moved into P16; several topics moved between phases). "
         "The report is left as written; the build log entry \"Spec change: syllabus reordered for coherent learning\" gives the old-to-new mapping "
         "(for example P05-T03 is now P06-T02, P09-T17 is now P09-T06 and P16-T03 is now P16-T09)."),
    ],
}
n = 0
for path, pairs in EDITS.items():
    s = path.read_text(encoding="utf-8")
    for old, new in pairs:
        c = s.count(old)
        assert c == 1, f"{path}: expected 1 of {old!r}, found {c}"
        s = s.replace(old, new)
        n += 1
    path.write_text(s, encoding="utf-8")
print(f"{n} replacements in {len(EDITS)} files")
