"""Apply the December 2026 market-audit changes to sa_curriculum.html.

One-off script, kept for the record. Every replacement asserts how many times it matched,
so a change that misses its target stops the run instead of passing silently.
Usage: python3 tools/apply_market_audit_changes.py project/sa_curriculum.html
"""
import re
import sys

path = sys.argv[1]
t = open(path, encoding="utf-8").read()

def rep(old, new, count=1):
    global t
    n = t.count(old)
    assert n == count, f"expected {count}, found {n}: {old[:90]!r}"
    t = t.replace(old, new)

TIER = {"F": ("t-full", "Full"), "W": ("t-working", "Working"), "A": ("t-awareness", "Awareness")}

def set_tier(tid, old, new):
    """Change a topic's depth on its phase entry, in the Topic Index and in every Coverage Matrix cell."""
    global t
    oc, ow = TIER[old]
    nc, nw = TIER[new]
    low = tid.lower()
    # phase entry
    rep(f'<p class="topic" id="{low}"><span class="tid">{tid}</span><span class="tier {oc}">{ow}</span>',
        f'<p class="topic" id="{low}"><span class="tid">{tid}</span><span class="tier {nc}">{nw}</span>')
    # topic index row
    pat = re.compile(r'(<a class="tlink" href="#%s">%s</a></td><td><code>[^<]+</code></td><td>[^<]+</td><td>)<span class="tier %s">%s</span>'
                     % (low, tid, oc, ow))
    t, n = pat.subn(r'\1<span class="tier %s">%s</span>' % (nc, nw), t)
    assert n == 1, f"topic index row for {tid}: {n}"
    # coverage matrix cells (zero or more)
    t = t.replace(f'<a class="tlink" href="#{low}">{tid}</a>&nbsp;<span class="tier {oc}">{old}</span>',
                  f'<a class="tlink" href="#{low}">{tid}</a>&nbsp;<span class="tier {nc}">{new}</span>')

# 1-3, 5-7, 10-14, 16-17: depth changes
for tid, o, n in [("P13-T02", "F", "W"), ("P13-T14", "F", "W"), ("P14-T06", "F", "W"),
                  ("P03-T01", "W", "F"), ("P03-T07", "W", "F"), ("P03-T08", "W", "F"),
                  ("P05-T03", "W", "F"), ("P05-T05", "W", "F"), ("P05-T10", "W", "F"),
                  ("P05-T09", "A", "W"), ("P04-T21", "W", "F"),
                  ("P16-T03", "W", "F"), ("P16-T08", "A", "W")]:
    set_tier(tid, o, n)

# 12: P05-T10 scope
rep("ISO/IEC 27001, and the UK Government's Secure by Design approach. <em>Outcome:</em> Map a design to the CAF objectives",
    "ISO/IEC 27001, the UK Government's Secure by Design approach, the Cyber Security and Resilience Bill (expected to receive Royal Assent in early 2027) and how a design authority records risk acceptance. <em>Outcome:</em> Map a design to the CAF objectives")

# 17: P16-T08 scope
rep("BPSS and Security Check (SC) clearance, residency requirements, and which civilian public-sector roles ask for them. <em>Outcome:</em>",
    "BPSS and Security Check (SC) clearance, residency requirements, sponsorship through a first public-sector contract, and which civilian public-sector roles ask for them. Study it before the first applications: clearance is named in about half of UK contract architect adverts. <em>Outcome:</em>")

# 8-9: new P03 topics, after P03-T06 in P03.2
p03_new = (
    '\n<p class="topic" id="p03-t11"><span class="tid">P03-T11</span><span class="tier t-working">Working</span><strong>Analytical data modelling.</strong> '
    'Dimensional models (facts, dimensions, grain, slowly changing dimensions), star and snowflake schemas, semantic models for reporting such as Power BI semantic models, '
    'and how analytical models differ from operational ones. <em>Outcome:</em> Design a dimensional model and semantic layer for a stated reporting need.</p>'
    '\n<p class="topic" id="p03-t12"><span class="tid">P03-T12</span><span class="tier t-working">Working</span><strong>Data platform architecture.</strong> '
    'Lakehouse layers (raw, cleaned and curated), Microsoft Fabric workspaces and OneLake at the level of design choices, data products and data mesh principles, '
    'and where governance and access control sit in the platform. <em>Outcome:</em> Lay out a data platform for an organisation and assign ownership of its data products.</p>')
anchor = "reporting with Power BI. <em>Outcome:</em> Place an analytics platform in a solution and explain how data reaches it.</p>"
rep(anchor, anchor + p03_new)

# 15: new P09 topic, after P09-T07 in P09.2
p09_new = (
    '\n<p class="topic" id="p09-t17"><span class="tid">P09-T17</span><span class="tier t-working">Working</span><strong>ERP and CRM transformation.</strong> '
    'Business process mapping (BPMN at reading level), fit-gap against a platform\'s standard processes, configure against customise, data migration and cut-over for '
    'ERP and CRM replacements, and the integration and reporting estate a transformation must keep running. <em>Outcome:</em> Plan an ERP or CRM replacement\'s '
    'process, data-migration and integration workstreams.</p>')
anchor = "exit plans and data portability. <em>Outcome:</em> Run a build-against-buy decision with a defensible outcome.</p>"
rep(anchor, anchor + p09_new)

# topic counts on the phase chips
rep('<span class="chip k">10 topics</span><span class="chip">Requires: P02</span>',
    '<span class="chip k">12 topics</span><span class="chip">Requires: P02</span>')
rep('<span class="chip k">16 topics</span><span class="chip">Requires: P08</span>',
    '<span class="chip k">17 topics</span><span class="chip">Requires: P08</span>')

# topic index rows for the new topics
def idx_row(tid, file, title):
    return (f'<tr><td><a class="tlink" href="#{tid.lower()}">{tid}</a></td><td><code>{file}</code></td>'
            f'<td>{title}</td><td><span class="tier t-working">Working</span></td></tr>')
row10 = idx_row("P03-T10", "p03-t10-data-residency-and-sovereignty.html", "Data residency and sovereignty")
rep(row10, row10 + idx_row("P03-T11", "p03-t11-analytical-data-modelling.html", "Analytical data modelling")
    + idx_row("P03-T12", "p03-t12-data-platform-architecture.html", "Data platform architecture"))
m = re.search(r'<tr><td><a class="tlink" href="#p09-t16">P09-T16</a></td>.*?</tr>', t)
assert m, "P09-T16 index row"
t = t[:m.end()] + idx_row("P09-T17", "p09-t17-erp-and-crm-transformation.html", "ERP and CRM transformation") + t[m.end():]

# P03 practice drills
rep('"which store?" selection drills; GDPR scenario questions',
    '"which store?" selection drills; grain and fact-or-dimension drills; GDPR scenario questions')

# 19: MuleSoft Developer optional
rep('<td>C · Integration Track</td><td>Salesforce Certified MuleSoft Developer</td>',
    '<td>C · Integration Track</td><td>Salesforce Certified MuleSoft Developer (optional)</td>')
rep('<td>MuleSoft Integration Architect or Platform Architect is a later option once you have delivery experience</td>',
    '<td>Optional: sit it only if target roles name MuleSoft. The December 2026 market audit found integration products named in few adverts outside MuleSoft-specific roles. MuleSoft Integration Architect or Platform Architect is a later option once you have delivery experience</td>')
rep('<p>Sit Salesforce Certified MuleSoft Developer after you pass.</p>',
    '<p>Salesforce Certified MuleSoft Developer is optional: sit it after this phase only if your target roles name MuleSoft.</p>')
rep('TOGAF Foundation, Salesforce Certified MuleSoft Developer, AI-103 and AB-100</td>',
    'TOGAF Foundation, AI-103 and AB-100, plus Salesforce Certified MuleSoft Developer if your target roles name MuleSoft</td>')
rep('<td>P11 (Developer); Architect certs after delivery experience</td>',
    '<td>P11 (Developer, optional); Architect certs after delivery experience</td>')

# 18: TOGAF Practitioner stays optional, with the reason
rep('<td>Practitioner is scenario-based and needs the full architecture portfolio behind it</td><td>Optional</td>',
    '<td>Practitioner is scenario-based and needs the full architecture portfolio behind it</td><td>Optional. Enterprise Architect adverts ask for TOGAF knowledge far more often than the certificate (December 2026 market audit); P07 teaches the knowledge</td>')

# 20: target profile and market positioning
rep('an <strong>AI integration architect for public-sector, health and utilities organisations</strong>, Azure-first, design-led, with working governance knowledge and a differentiator in private, on-premises and sovereign AI. The foundations are broad',
    'a <strong>Solution Architect with deep integration design skills, backed by security and data architecture at design level, for public-sector, health and utilities organisations</strong>: Azure-first, design-led, with working AI governance knowledge and a differentiator in private, on-premises and sovereign AI. The December 2026 market audit (<code>claude/market_audit_2026-12.md</code>) found integration asked for in over half of UK architect adverts, security asked for more than data in contract roles outside London, and AI asked for far more often in permanent than in contract roles. The foundations are broad')
rep('<strong>Market positioning.</strong> The target profile; public-sector, health and utility employers and consultancies; titles to search beyond "AI Architect"; permanent against contract work; IR35 at awareness level; the market in the North of England.',
    '<strong>Market positioning.</strong> The target profile; generic Solution and Technical Architect titles as the main search, because specialist titles are a minority of contract adverts; integration, security and data as the differentiators; public-sector, health and utility employers, consultancies and framework suppliers; permanent against contract work; IR35 at awareness level; clearance as the most-asked contract requirement; the market outside London and for remote roles.')

# Full-depth list
rep('generative AI solution architecture, including retrieval-augmented generation; agentic AI architecture; AI governance; and stakeholder communication.</p>',
    'security architecture at design level (identity architecture, threat modelling and UK security frameworks); data modelling, data quality and data governance; migration strategies; generative AI solution architecture, including retrieval-augmented generation; agentic AI architecture; AI governance; architecture strategy and roadmaps; and stakeholder communication.</p>')

# 21: coverage matrix additions
rep('<tr><td>Microsoft Fabric, Databricks, BigQuery</td><td>Medium</td><td><a class="tlink" href="#p03-t06">P03-T06</a>&nbsp;<span class="tier t-working">W</span></td>',
    '<tr><td>Microsoft Fabric, Databricks, BigQuery</td><td>Medium</td><td><a class="tlink" href="#p03-t06">P03-T06</a>&nbsp;<span class="tier t-working">W</span> <a class="tlink" href="#p03-t12">P03-T12</a>&nbsp;<span class="tier t-working">W</span></td>')
rep("Of 125 items, 123 are covered and 2 are deliberately excluded, each with its reason.",
    "Of 125 items, 123 are covered and 2 are deliberately excluded, each with its reason. A table of the six Solution Architect specialisms, from the December 2026 market audit, follows the certifications.")

def L(tid, tier):
    c, _ = TIER[tier]
    return f'<a class="tlink" href="#{tid.lower()}">{tid}</a>&nbsp;<span class="tier {c}">{tier}</span>'

spec_rows = [
    ("Integration and APIs", "Most common technical requirement: in 55–64% of coded adverts; integration patterns ×9 in contract share in two years",
     [("P10-T02", "F"), ("P10-T04", "F"), ("P10-T12", "F"), ("P11-T01", "F")], "Core: Full"),
    ("Security and identity", "In 42% of contract adverts outside London or remote; largest architect group in central government; clearance in about half of contracts",
     [("P05-T03", "F"), ("P05-T05", "F"), ("P05-T10", "F"), ("P14-T10", "F")], "Second specialism: Full at design level"),
    ("Data and analytics", "Largest specialist architect title; data governance and modelling rising; in 14–23% of Enterprise Architect and Head of Architecture adverts",
     [("P03-T01", "F"), ("P03-T07", "F"), ("P03-T08", "F"), ("P03-T11", "W"), ("P03-T12", "W")], "Second specialism: Full at design level"),
    ("Cloud and infrastructure", "Azure in 38–45% of adverts; Cloud Architect adverts ask for infrastructure as code (44%)",
     [("P04-T04", "F"), ("P04-T15", "F"), ("P04-T21", "F"), ("P06-T03", "W")], "Platform knowledge: Full for Azure; the Cloud Architect title is not targeted"),
    ("Enterprise applications", "ERP or CRM in 19–29% of adverts; enterprise-application adverts mention integration in 89%",
     [("P09-T03", "W"), ("P09-T04", "W"), ("P09-T17", "W"), ("P11-T11", "W")], "Working"),
    ("AI and machine learning", "In 38% of permanent adverts against 16% of contracts; RAG ×10 in two years from a small base",
     [("P13-T01", "F"), ("P14-T12", "F"), ("P15-T01", "F")], "Governance and integration of AI: Full; build-heavy topics Working"),
    ("Route to Enterprise Architect", "Enterprise Architect adverts: roadmaps 85%, enterprise architecture 77%, TOGAF knowledge 69%, migration 62%",
     [("P09-T01", "W"), ("P16-T03", "F"), ("P04-T21", "F"), ("P07-T02", "W")], "Strategy and migration: Full"),
]
rows = "".join(f'<tr><td>{n}</td><td>{s}</td><td>{" ".join(L(a, b) for a, b in tl)}</td><td>{d}</td></tr>\n'
               for n, s, tl, d in spec_rows)
spec_html = ('<h3 id="cov-specialisms">Specialism coverage (December 2026 market audit)</h3>'
             '<p>From 203 coded UK architect adverts and ITJobsWatch trends, 10 December 2026. Full figures, sample sizes and margins of error are in <code>claude/market_audit_2026-12.md</code>.</p>'
             '<div class="tw wide"><table><thead><tr><th>Specialism</th><th>Market signal</th><th>Taught in</th><th>Depth in this curriculum</th></tr></thead><tbody>\n'
             + rows + '</tbody></table></div>\n')
rep('</tbody></table></div>\n<p>Re-run this matrix at every re-audit:',
    '</tbody></table></div>\n' + spec_html + '<p>Re-run this matrix at every re-audit:')

# footer version
rep("AI &amp; Integration Curriculum · Draft 0.4", "AI &amp; Integration Curriculum · Draft 0.5")

open(path, "w", encoding="utf-8").write(t)
print("applied")
# Applied separately after the first run: the Coverage Matrix sub-navigation gains "Specialisms" -> #cov-specialisms
# (subdata JSON: ["Certifications", "cov-certs"]]} -> ["Certifications", "cov-certs"], ["Specialisms", "cov-specialisms"]]}).
