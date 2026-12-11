#!/usr/bin/env python3
"""Fixes from the second independent review (of commit 67cb67a), 11 December 2026.

Every replacement must match exactly once. IDs are the Draft 0.6 IDs; there is
no renumbering. Run from the repo root.
"""
import html as _html
import re
from pathlib import Path

P = Path("project")
cur = P / "sa_curriculum.html"
t = cur.read_text(encoding="utf-8")


def sub1(old, new):
    global t
    n = t.count(old)
    assert n == 1, f"expected 1 of {old[:90]!r}, found {n}"
    t = t.replace(old, new)


def L(tid, tier):
    cls = {"F": "full", "W": "working", "A": "awareness"}[tier]
    return f'<a class="tlink" href="#{tid.lower()}">{tid}</a>&nbsp;<span class="tier t-{cls}">{tier}</span>'


# C1
sub1("Professional after P16", "Professional after P17")
# M1 selection is taught in P10-T14.
sub1("Requirements-led selection applied to integration platforms: selection criteria,",
     "Requirements-led selection, taught here for the first time and building on P05-T07's weighted evaluation: turning requirements into selection criteria,")
sub1("Outcome:</em> Run a platform selection that a procurement panel can defend.",
     "Outcome:</em> Run a platform selection, by a method you can reuse for any product, that a procurement panel can defend.")
# M2 P11 tests the platforms themselves.
sub1("Dynamics 365 and Dataverse;", "Dynamics 365 and Dataverse, including Dataverse's APIs and events as Dynamics 365's integration surface;")
sub1("Choose an integration approach for a CRM within its limits.",
     "Design a CRM extension that stays within governor limits, and choose between Salesforce and Dynamics 365 for a stated need.")
sub1("Platform integration-surface questions;", "Clean-core and extension questions; governor-limit arithmetic;")
sub1("Map an enterprise platform's integration surfaces for a requirement",
     "Design an extension for a supplied requirement that keeps SAP's core clean or stays within Salesforce's governor limits")
sub1("Correct integration surfaces,", "A clean-core extension within the platform's limits,")
# M3 NHS context.
sub1("at the level of what they are and when used.",
     "at the level of what they are and when used; the NHS's structure (trusts, integrated care boards and NHS England) at a first pass, ahead of P11-T09.")
sub1("UK Core,", "UK Core (the NHS's FHIR profiles; P11-T09 places them in the NHS landscape),")
sub1("NHS login and national services,", "NHS login, and the national services met in P09-T19 seen as part of the landscape,")
sub1("with data-sharing rules injected at minute 30",
     "with data-sharing rules (P03-T10's data-protection duties; the NHS's own rules come in P11-T09) injected at minute 30")
# M4 strategy tested in P16.
sub1("<li>The critique, scored to the phase threshold</li></ul><p><strong>To pass:</strong> Defensible portfolio decisions,",
     "<li>Write a one-page architecture strategy for a supplied organisation and defend one of its decisions to a design authority chair</li>"
     "<li>The critique, scored to the phase threshold</li></ul><p><strong>To pass:</strong> Defensible portfolio decisions, a strategy that guides decisions,")
sub1("defend RVW-1603 to a trust's evaluation panel.</p>",
     "defend RVW-1603 to a trust's evaluation panel; defend RVW-1604 to a chief information officer.</p>")
# M5 P17 leadership practice; RVW-1603 renamed.
sub1("<strong>RVW-1603 — Consultancy exercise.</strong>", "<strong>RVW-1603 — Tender response.</strong>")
sub1("<li><strong>RVW-1701 — Final design authority.</strong> Present the complete portfolio to a mock design authority and act on its conditions.</li></ul>",
     "<li><strong>RVW-1701 — Final design authority.</strong> Present the complete portfolio to a mock design authority and act on its conditions.</li>"
     "<li><strong>RVW-1702 — Design review chair.</strong> Chair a mock design review of a peer's or a supplied RVW design: conditions, waivers and the escalation route. Acceptance: every condition is actionable and owned, and delivery is not blocked without a stated reason.</li></ul>")
sub1("Three full mock panel interviews on portfolio pieces, each with different personas.</p>",
     "Three full mock panel interviews on portfolio pieces, each with different personas; and a client discovery meeting, run as P17-T03 teaches, with a scripted client.</p>")
sub1("<li>A full mock interview loop: competency, a 60-minute system design and a portfolio presentation with panel questions</li>",
     "<li>A full mock interview loop: competency, a 60-minute system design and a portfolio presentation with panel questions</li><li>Chair a 20-minute design review of a supplied design</li>")
sub1("<strong>To pass:</strong> Rubric pass in all three interviews,",
     "<strong>To pass:</strong> A design review that leaves actionable, owned conditions; rubric pass in all three interviews,")
sub1("Commit RVW-1701 under <code>17-portfolio/</code>", "Commit RVW-1701 and RVW-1702 under <code>17-portfolio/</code>")
# M6 RVW-504's first pass is revisited.
sub1("Acceptance: every actor type has an identity source, authentication strength and access model.",
     "Acceptance: every actor type has an identity source, authentication strength and access model, and RVW-504's security section is updated to match.")
sub1("A go-live checklist with the evidence required for each item.",
     "A go-live checklist with the evidence required for each item. Acceptance: RVW-504's operations section is updated to match.")
# m1, m2, m3 (five cases in full, the learner's choice), m4.
sub1("<code>RVW-102</code> … <code>RVW-1601</code>)", "<code>RVW-102</code> … <code>RVW-1702</code>)")
sub1("net present value at concept level, and benefits realisation.",
     "net present value at concept level, and benefits realisation, building on the first passes in P11-T07 (spend controls), P12-T09 (the one-page case) and P15-T10 (cost and benefit per stage).")
sub1("Write the strategic, economic and commercial cases for a technology investment.",
     "Write all five cases (strategic, economic, commercial, financial and management) for a technology investment.")
sub1("Write the strategic, economic and commercial cases for a supplied scenario,", "Write the five cases for a supplied scenario,")
sub1("procurement in P14-T15,",
     "procurement in P10-T14 and P14-T15, licensing in P10-T14 and P11-T05, the spend-control case in P11-T07,")
# m5 closing section rows.
sub1("<tr><td><strong>AI</strong></td>",
     "<tr><td><strong>Platforms and sectors</strong></td><td>Extend SAP and Salesforce without breaking their cores, run a fit-gap and a build-against-buy decision, and shape a solution to GDS, NHS, accessibility and utility regulation</td></tr>\n<tr><td><strong>AI</strong></td>")
sub1("<tr><td><strong>Credentials</strong></td>",
     "<tr><td><strong>Leadership and hiring</strong></td><td>Lead without authority, chair a design review, run a client engagement, and perform in every interview format with a portfolio to show</td></tr>\n<tr><td><strong>Credentials</strong></td>")
# m6 FinOps themes.
sub1("availability against cost (P08); licences and total cost of ownership (P11, P16); iPaaS licensing against cloud-native integration (P09–P10);",
     "options costed over five years (P05); availability against cost (P08); broker and messaging costs (P09); iPaaS licensing against cloud-native integration, with total cost of ownership (P10); licences and total cost of ownership (P11, P16);")
# m7 notes name topics.
sub1("ahead of P06 and P09", "ahead of P06-T01 and P09-T07")
sub1("a first look at embeddings ahead of P12", "a first look at embeddings ahead of P12-T04")
sub1("change data capture at concept level, ahead of P09", "change data capture at concept level, ahead of P09-T15")
sub1("at a first pass, ahead of P14.", "at a first pass, ahead of P14-T14.")
# m8 RVW-402 is rewritten in P05.
sub1("(written as a decision record from P05-T08 onwards)", "(in P05, rewrite it as your first decision record, as P05-T08 teaches)")
sub1("Set up a decision register and write three ADRs.", "Set up a decision register and write three ADRs, including RVW-402 rewritten as an ADR.")
# m9, m10.
sub1("met here, at the end of P04.1 and after P04-T01's shared responsibility,", "placed at the end of P04.1, after P04-T01's shared responsibility,")
sub1("provider support access, and P03-T10's international transfer rules applied to each copy, and what",
     "provider support access; P03-T10's international transfer rules applied to each copy; and what")
# m11 P15 needs P11.
sub1("This phase joins P09–P10 and P12–P14", "This phase joins P09–P11 and P12–P14")
sub1('<span class="chip">Requires: P10, P14</span>', '<span class="chip">Requires: P10, P11, P14</span>')
# m12, m13, m14.
sub1("how it is extended,", "how it is extended (SAP and Salesforce),")
sub1("IT/OT boundaries", "IT/OT boundaries (building on P06-T10 and P09-T20)")
sub1("Namespaces, queues,", "Namespaces, tiers, queues,")
sub1("on Service Bus tiers,", "on Service Bus tiers (the price sheet explains each; P10-T03 teaches them),")
# m15 Coverage Matrix reading order.
sub1(L("P11-T01", "W") + " " + L("P10-T11", "W"), L("P10-T11", "W") + " " + L("P11-T01", "W"))
sub1(L("P11-T02", "W") + " " + L("P10-T12", "W"), L("P10-T12", "W") + " " + L("P11-T02", "W"))
sub1(L("P11-T01", "W") + " " + L("P11-T02", "W") + " " + L("P11-T06", "W") + " " + L("P10-T11", "W"),
     L("P10-T11", "W") + " " + L("P11-T01", "W") + " " + L("P11-T02", "W") + " " + L("P11-T06", "W"))
sub1(L("P11-T01", "W") + " " + L("P11-T02", "W") + " " + L("P11-T03", "A"),
     L("P10-T11", "W") + " " + L("P10-T12", "W") + " " + L("P11-T03", "A"))
# m16, m20.
sub1("A distinct leadership artefact", "A distinct strategy artefact")
sub1("incident, problem and change management, ServiceNow, and",
     "incident, problem and change management, ServiceNow as the usual tool (P11-T03 covers the platform), and")
# Judgement calls 6 and 7.
sub1("<p><strong>No prior knowledge is assumed.</strong>",
     "<p><strong>One topic to read early.</strong> Security clearance takes months to obtain, and about half of UK contract architect adverts ask for it. Read P17-T07 (Eligibility and clearance) before you start applying for roles, whichever phase you have reached.</p>\n<p><strong>No prior knowledge is assumed.</strong>")
sub1("<strong>RVW-901 — Integration strategy.</strong>", "<strong>RVW-901 — Integration approach and standards.</strong>")
sub1("RVW's integration strategy: API-led layers,", "RVW's integration approach and standards: API-led layers,")

# Hero word count (same version and date).
c = t[t.index('<div class="content">'):t.index('<div class="foot">')]
words = len(_html.unescape(re.sub(r"<[^>]+>", " ", c)).split())
t = re.sub(r'<span class="pill"><b>[\d,]+</b> words</span>', f'<span class="pill"><b>{words:,}</b> words</span>', t, count=1)
cur.write_text(t, encoding="utf-8")
print("curriculum done; words", words)


def fix(path, pairs):
    s = path.read_text(encoding="utf-8")
    for old, new in pairs:
        assert s.count(old) == 1, (path, old[:60], s.count(old))
        s = s.replace(old, new)
    path.write_text(s, encoding="utf-8")


fix(P / "claude/p02_build_plan.md", [
    ("Teach the practical rule in T04 and leave the representation to P03.",
     "No P03 topic teaches number representation, so T04 teaches the practical rule and why binary floats cannot hold most decimal fractions exactly (see the P02-T04 entry above)."),
    ("performance testing (P08 or P12)", "performance testing (P08-T09)"),
])
fix(P / "claude/market_audit_2026-12.md", [
    ('"Spec change: second reorder"', '"Spec change: review fixes and second reorder (Draft 0.6)"'),
])
fix(P / "p01/p01-t02-data-representation-and-units.html", [
    ("The integration design for P10 now states", "The integration design for P09-T16 now states"),
    ("which holds messages until another system collects them; P09).", "which holds messages until another system collects them; P10-T03)."),
])
print("docs done")
