#!/usr/bin/env python3
"""Reorder the curriculum for coherent learning (10 December 2026).

A. The Architect's Craft moves before Security and Delivery
   (Craft P07 -> P05, Security P05 -> P06, Delivery P06 -> P07).
B. P09 splits: platforms and sectors stay in P09 ("Enterprise Platforms and
   Sectors"); enterprise architecture and commercial topics move into P16
   ("Enterprise Architecture, Leadership and Interview Readiness").
C. Data residency moves from P03 into P04 (after monitoring, backup and
   recovery); data platform architecture moves from P03 into P08 (after data
   patterns).
D. Security principles move from the Security phase into P04.1.
Plus: password storage added to the OAuth topic, SSH keys and certificates
added to workload identities and secrets, the ERP/CRM transformation topic
rewritten to build on SaaS selection, and "first pass, ahead of ..." previews
wherever a phase now meets a concept before the topic that teaches it.

Usage: python3 tools/apply_reorder_2026_12_10.py IN.html OUT.html
Content edits are written with OLD topic IDs; one combined remap then moves
every ID, ticket and capstone folder to the new numbering in a single pass.
"""
import json
import re
import sys

SRC, DST = sys.argv[1], sys.argv[2]
t = open(SRC, encoding="utf-8").read()


def sub1(old, new, text=None, count=1):
    """Replace exactly `count` occurrences of old in t (or in text)."""
    global t
    target = t if text is None else text
    n = target.count(old)
    assert n == count, f"expected {count} of {old[:80]!r}, found {n}"
    out = target.replace(old, new)
    if text is None:
        t = out
    return out


def topic_para(tid):
    m = re.search(r'<p class="topic" id="%s">.*?</p>\n' % tid, t)
    assert m, tid
    return m.group(0)


def section_bounds(h2id, text=None):
    s = t if text is None else text
    h = s.index(f'<h2 id="{h2id}"')
    a = s.rindex('<section class="sec"', 0, h)
    b = s.index("</section>", h) + len("</section>")
    return a, b


# ---------------------------------------------------------------- old-ID edits
# The three pointer fixes: give the targets the scope the P01 pages promise.
sub1("federation with SAML; the common misconfigurations. <em>Outcome:</em> Choose the right flow for a web app, a mobile app, a service and a daemon, and explain why.",
     "federation with SAML; the common misconfigurations; and, where an application must hold passwords itself, slow salted hashing (Argon2id, scrypt, bcrypt, PBKDF2), though the first choice is to hand sign-in to an identity provider. <em>Outcome:</em> Choose the right flow for a web app, a mobile app, a service and a daemon, explain why, and say how any stored passwords are protected.")
sub1("Service principals, managed identities, workload identity federation, secret stores, rotation and the elimination of long-lived credentials. <em>Outcome:</em> Design a secretless access model for services and pipelines.",
     "Service principals, managed identities (building on P04-T06), workload identity federation, secret stores, rotation and the elimination of long-lived credentials; SSH keys and SSH certificates for administrator and machine access. <em>Outcome:</em> Design a secretless access model for services and pipelines, and a key or certificate model for SSH access.")

# D. Security principles, rewritten to sit in P04.1 after the cloud model.
sub1("<strong>Security principles.</strong> Confidentiality, integrity and availability; defence in depth; least privilege; zero trust; secure by design and by default. <em>Outcome:</em>",
     "<strong>Security principles.</strong> Confidentiality, integrity and availability; defence in depth; least privilege; zero trust; secure by design and by default; met here, straight after P04-T01's shared responsibility, so that every Azure build in this phase applies them and P05 can build on them. <em>Outcome:</em>")

# C. Data residency, rewritten to build on the P04 topics now before it.
sub1("<strong>Data residency and sovereignty.</strong> Where data is stored and processed, UK regions, replication and backup locations, provider support access,",
     "<strong>Data residency and sovereignty.</strong> Where data is stored and processed, UK regions (building on P04-T03), replication and backup locations (building on P04-T10, P04-T11 and P04-T13), provider support access,")
# C. Data platform architecture, rewritten to build on what precedes it in P08.
sub1("<strong>Data platform architecture.</strong> Lakehouse layers (raw, cleaned and curated),",
     "<strong>Data platform architecture.</strong> Building on P03-T06's analytics platforms and P08-T06's data patterns: lakehouse layers (raw, cleaned and curated),")

# Overlap fix: ERP/CRM transformation builds on SaaS selection, not repeats it.
sub1("<strong>ERP and CRM transformation.</strong> Business process mapping (BPMN at reading level), fit-gap against a platform's standard processes, configure against customise, data migration and cut-over for ERP and CRM replacements, and the integration and reporting estate a transformation must keep running.",
     "<strong>ERP and CRM transformation.</strong> P09-T07's fit-gap and configure-against-customise method applied to a whole platform replacement: business process mapping (BPMN at reading level), adopting the platform's standard processes and deciding what to do with the gaps that remain, data migration and cut-over using P08-T11's patterns, and the integration and reporting estate a transformation must keep running.")
sub1("<strong>SaaS selection and build against buy.</strong> Requirements-led selection, fit-gap analysis, configure against customise, exit plans and data portability.",
     "<strong>SaaS selection and build against buy.</strong> Requirements-led selection, fit-gap analysis, configure against customise, licensing models and lock-in at a first pass (ahead of P09-T16), exit plans and data portability.")
# Commercial topics now come in P16, after P11 and P14 meet them.
sub1("<strong>Integration platform selection.</strong> Selection criteria, licensing models, skills, lock-in, total cost and proof-of-concept design.",
     "<strong>Integration platform selection.</strong> P09-T07's selection method applied to integration platforms: selection criteria, licensing models, skills, lock-in, total cost and proof-of-concept design; public procurement rules at a first pass, ahead of P09-T13.")
sub1("procurement guidance for AI, and NHS guidance",
     "procurement guidance for AI (procurement itself at a first pass, ahead of P09-T13), and NHS guidance")

# A. Craft now precedes Security and Delivery: previews in Craft.
sub1("measurable NFRs for performance, availability, security, scalability, accessibility, operability and cost. <em>Outcome:</em>",
     "measurable NFRs for performance, availability, security, scalability, accessibility, operability and cost. Security and operability NFRs are met here at a first pass, ahead of P05 and P06, and accessibility ahead of P09-T09: this topic teaches how to state and test them, and those phases teach what good targets are. <em>Outcome:</em>")
sub1("Architectural runway, evolutionary architecture, fitness functions, just-enough design up front, working inside sprints.",
     "Architectural runway, evolutionary architecture, fitness functions (automated checks of an architectural quality, met here at a first pass; P06 builds the pipelines that run them), just-enough design up front, working inside sprints.")
sub1("deviations, readiness for service, and handover to operations. <em>Outcome:</em>",
     "deviations, and readiness for service and handover to operations at a first pass, ahead of P06-T11. <em>Outcome:</em>")
# Security now follows Craft: threat modelling starts from Craft's diagrams.
sub1("<strong>Threat modelling.</strong> Data-flow diagrams, trust boundaries,",
     "<strong>Threat modelling.</strong> Data-flow diagrams (drawn as in P07-T09), trust boundaries,")

# Pipelines are used from P02 (break-fix) and in Security before Delivery teaches
# them: introduce continuous integration where tests are first automated.
sub1("linting, formatting and type checking; why a test with no assertion proves nothing. <em>Outcome:</em> Add meaningful tests to a small program and run them automatically.",
     "linting, formatting and type checking; why a test with no assertion proves nothing; running tests automatically on every change in a continuous-integration pipeline, at a first pass ahead of P06. <em>Outcome:</em> Add meaningful tests to a small program and run them automatically.")

# ---------------------------------------------------------------- P03
a, b = section_bounds("phase-p03-data-fundamentals")
sec = t[a:b]
p_res, p_plat = topic_para("p03-t10"), topic_para("p03-t12")
sec = sub1(p_res, "", sec)
sec = sub1(p_plat, "", sec)
sec = sub1('<span class="chip k">12 topics</span>', '<span class="chip k">10 topics</span>', sec)
sec = sub1("How data is modelled, stored, moved, governed and protected,", "How data is modelled, stored, moved, governed and protected,", sec)
sec = sub1("Neither can be designed well by someone who does not understand data models, consistency, data quality, ownership and the law that governs personal data.",
           "Neither can be designed well by someone who does not understand data models, consistency, data quality, ownership and the law that governs personal data. Two data topics come later, once their foundations are in place: data residency in P04, after you have built cloud storage and backups, and data platform architecture in P08, after data patterns.", sec)
t = t[:a] + sec + t[b:]

# ---------------------------------------------------------------- P04
a, b = section_bounds("phase-p04-cloud-platforms")
sec = t[a:b]
p_prin = topic_para("p05-t01")
sec = sub1(topic_para("p04-t03"), topic_para("p04-t03") + p_prin, sec)
sec = sub1(topic_para("p04-t13"), topic_para("p04-t13") + p_res, sec)
sec = sub1('<h3 id="p04-1-what-a-cloud-is">P04.1 What a cloud is</h3>',
           '<h3 id="p04-1-what-a-cloud-is-and-how-it-is-secured">P04.1 What a cloud is and how it is secured</h3>', sec)
sec = sub1('<span class="chip k">22 topics</span>', '<span class="chip k">24 topics</span>', sec)
sec = sub1("Google Cloud is covered at awareness level so it can be mapped when met.</p>",
           "Google Cloud is covered at awareness level so it can be mapped when met. The security principles come first, in P04.1, so that every build applies them; data residency comes once you have built storage, databases and backups, so that every copy of the data can be located.</p>", sec)
sec = sub1("plus drill sets on: Service-selection drills (compute, storage, database, edge);",
           "plus drill sets on: \"which security principle?\" sets; Service-selection drills (compute, storage, database, edge);", sec)
sec = sub1("composite-availability calculations;", "composite-availability calculations; \"where does every copy of this data live?\" residency questions;", sec)
sec = sub1("<li>Send diagnostics to Log Analytics, write KQL queries and alerts, back up and restore.</li>",
           "<li>Send diagnostics to Log Analytics, write KQL queries and alerts, back up and restore, and record the region of every copy of the data, backups and replicas included.</li>", sec)
t = t[:a] + sec + t[b:]

# ---------------------------------------------------------------- P05 (Security, becomes P06)
a, b = section_bounds("phase-p05-security-and-identity-for-architects")
sec = t[a:b]
sec = sub1(p_prin, "", sec)
sec = sub1('<h3 id="p05-1-principles-and-identity">P05.1 Principles and identity</h3>', '<h3 id="p05-1-identity">P05.1 Identity</h3>', sec)
sec = sub1('<span class="chip k">11 topics</span>', '<span class="chip k">10 topics</span>', sec)
sec = sub1("so security and identity are taught here as design disciplines, ahead of either specialism.</p>",
           "so security and identity are taught here as design disciplines, ahead of either specialism. The phase builds on the security principles met in P05-T01 and on P07's method: threat models start from P07-T09's data-flow diagrams, and the controls they produce become P07-T05's security NFRs.</p>", sec)
sec = sub1("plus drill sets on: OAuth flow selection;", "plus drill sets on: OAuth flow selection; credential-storage questions (password hashing, SSH keys and certificates);", sec)
sec = sub1("<p><strong>Live Whiteboard.</strong> Warm-up, 20 minutes: draw how a customer, a contractor and a back-end service each prove who they are to the portal.</p>",
           "<p><strong>Live Whiteboard.</strong> 45 minutes: design sign-in and access for a housing association's tenant portal used by tenants, repair contractors and a back-office API; a suspected account takeover is injected at minute 25.</p>", sec)
t = t[:a] + sec + t[b:]

# ---------------------------------------------------------------- P06 (Delivery, becomes P07)
a, b = section_bounds("phase-p06-delivery-infrastructure-as-code-and-operations")
sec = t[a:b]
sec = sub1("This phase teaches those standards hands-on: pipelines, infrastructure as code, containers, observability, service levels and service management.</p>",
           "This phase teaches those standards hands-on: pipelines, infrastructure as code, containers, observability, service levels and service management. It turns the operability NFRs and readiness checks first met in P07 into pipelines, SLOs and handover evidence, and runs the fitness functions P07-T15 introduced.</p>", sec)
sec = sub1("<p><strong>Live Whiteboard.</strong> Warm-up, 20 minutes: draw how a code change reaches production at RVW.</p>",
           "<p><strong>Live Whiteboard.</strong> 45 minutes: design the delivery path for a council's planning-application service, from commit to production with its approvals and environments; a failed release is injected at minute 25.</p>", sec)
t = t[:a] + sec + t[b:]

# ---------------------------------------------------------------- P07 (Craft, becomes P05)
a, b = section_bounds("phase-p07-the-architect-s-craft")
sec = t[a:b]
sec = sub1("and steering a design through governance into delivery. From here on,",
           "and steering a design through governance into delivery. It comes straight after the foundations so that security, delivery and patterns are learned as design disciplines, with requirements, decisions and reviews already in hand; where a topic here touches security or operations, it does so at a first pass and names the phase that gives the depth. From here on,", sec)
t = t[:a] + sec + t[b:]

# ---------------------------------------------------------------- P08
a, b = section_bounds("phase-p08-architecture-patterns-and-distributed-systems")
sec = t[a:b]
sec = sub1(topic_para("p08-t06"), topic_para("p08-t06") + p_plat, sec)
sec = sub1('<h3 id="p08-2-distributed-systems">P08.2 Distributed systems</h3>',
           '<h3 id="p08-2-distributed-systems-and-data">P08.2 Distributed systems and data</h3>', sec)
sec = sub1('<span class="chip k">11 topics</span>', '<span class="chip k">12 topics</span>', sec)
sec = sub1("plus drill sets on: Pattern-selection drills;", "plus drill sets on: Pattern-selection drills; lakehouse-layer and data-product ownership questions;", sec)
sec = sub1("<li><strong>RVW-804 — Recovery strategy.</strong> RTO and RPO per service, the design for each, and the test plan.</li>",
           "<li><strong>RVW-804 — Recovery strategy.</strong> RTO and RPO per service, the design for each, and the test plan.</li><li><strong>RVW-805 — Leakage data platform.</strong> Lay out the leakage analytics platform with raw, cleaned and curated layers and its data products. Acceptance: every data product has an owner, a consumer and an access rule, and every layer has a residency and retention statement.</li>", sec)
sec = sub1("Commit RVW-801 to RVW-804 under", "Commit RVW-801 to RVW-805 under", sec)
t = t[:a] + sec + t[b:]

# ---------------------------------------------------------------- P09 split (B)
a9, b9 = section_bounds("phase-p09-the-enterprise-context")
P = {i: topic_para(f"p09-t{i:02d}") for i in list(range(1, 18))}
a16, b16 = section_bounds("phase-p16-architecture-leadership-and-interview-readiness")
Q = {i: topic_para(f"p16-t{i:02d}") for i in range(1, 9)}

p09 = (
    '<section class="sec" style="--h:300"><div class="sec-head"><div class="num">Phase 09</div>'
    '<h2 id="phase-p09-enterprise-platforms-and-sectors">Enterprise Platforms and Sectors</h2>'
    '<p class="tagline">The enterprise platforms and regulated sectors that every real solution sits inside</p>'
    '<div class="chips"><span class="chip k">11 topics</span><span class="chip">Requires: P08</span></div></div>'
    "<p>Real solutions are built around SAP, Salesforce, Dynamics, Workday and ServiceNow, and inside public-sector, health or utility regulation. "
    "Architects who know these platforms and sectors get hired; those who do not design things that cannot be integrated, assured or approved. "
    "This phase weights the three sectors the curriculum targets — public sector, health and utilities — and adds Islamic finance at awareness level as a permitted niche. "
    "Enterprise architecture and the commercial skills (procurement, business cases, bids and licensing) come in P16, once the integration and AI tracks have given them a whole landscape to work on; "
    "where a topic here touches them, it does so at a first pass.</p>\n\n"
    '<h3 id="p09-1-enterprise-platforms">P09.1 Enterprise platforms</h3>\n'
    + P[3] + P[4] + P[5] + P[6] + P[7] + P[17]
    + '<h3 id="p09-2-sectors">P09.2 Sectors</h3>\n'
    + P[8] + P[9] + P[10] + P[11] + P[12]
    + '<h3 id="p09-practice">P09 practice</h3>\n'
    "<p><strong>Questionbank &amp; Drill Pack.</strong> A question bank for every topic above, plus drill sets on: Platform integration-surface questions; fit-gap classification (configure, extend or change the process?); Service Standard and DTAC scenarios; WCAG 2.2 success-criterion questions; \"which regulator or framework applies?\" sets.</p>\n"
    "<p><strong>Guided labs</strong> <em>(the manual rep)</em></p><ol>"
    "<li>Create a Salesforce Developer Edition data model and call it through its REST and Bulk APIs.</li>"
    "<li>Explore SAP BTP and call an S/4HANA sample OData service.</li>"
    "<li>Set up Power Platform environments with a DLP policy.</li>"
    "<li>Map RVW's meter-to-bill process in BPMN and run a fit-gap against a SaaS billing product's standard process.</li>"
    "<li>Test a sample portal page against WCAG 2.2 AA with automated and manual checks.</li></ol>\n"
    "<p><strong>Unguided tickets</strong></p><ul>"
    "<li><strong>RVW-901 — Platform integration surfaces.</strong> For SAP S/4HANA, Salesforce, Workday and ServiceNow at RVW: the surfaces each exposes, which to use for each current flow, and the limits that apply. Acceptance: every current integration mapped to a supported surface, with clean core kept.</li>"
    "<li><strong>RVW-902 — Billing replacement.</strong> Fit-gap of the older SAP billing system's processes against a SaaS billing product and S/4HANA, with process, data-migration and integration workstreams. Acceptance: every gap classed as configure, extend or change the process, and a recommendation.</li>"
    "<li><strong>RVW-903 — Customer portal assurance.</strong> The accessibility (WCAG 2.2 AA) testing approach and the regulatory and resilience obligations the customer portal must evidence. Acceptance: every obligation has an owner, a test or evidence item, and a date.</li></ul>\n"
    "<p><strong>Broken Artefact Critique.</strong> A billing-replacement fit-gap and plan seeded with ten flaws: customisation where configuration would do, a gap with no owner, an extension that breaks clean core, governor limits ignored, no data-migration reconciliation, accessibility left to the end. 50 minutes.</p>\n"
    "<p><strong>Scenario Interrogation.</strong> Defend RVW-902 to a finance systems owner who wants to keep today's customisations and a head of customer service worried about billing errors at cut-over; defend RVW-903 to an accessibility lead and a compliance manager.</p>\n"
    "<p><strong>Live Whiteboard.</strong> 45 minutes: design a SaaS-first landscape for a mid-sized council replacing its housing system.</p>\n"
    "<p><strong>GBP FinOps Simulation.</strong> Five-year cost of RVW-902's options (configure the SaaS product, move billing into S/4HANA, or extend the current system), including licences at a first pass, run costs, data migration, skills and exit.</p>\n"
    '<blockquote class="exit"><div class="ctitle">Exit verification (3 hours, pass/fail)</div></blockquote><ul>'
    "<li>Map an enterprise platform's integration surfaces for a requirement</li>"
    "<li>Run a fit-gap for a supplied process and class every gap</li>"
    "<li>Name the standards and assurance a supplied public-sector or NHS solution needs before go-live</li>"
    "<li>The critique, scored to the phase threshold</li></ul>"
    "<p><strong>To pass:</strong> Correct integration surfaces, defensible gap decisions, the right assurance named, and the critique threshold met.</p>\n"
    "<p><strong>Capstone contribution.</strong> Commit RVW-901 to RVW-903 under <code>09-platforms/</code>.</p><hr></section>"
)

p16 = (
    '<section class="sec" style="--h:320"><div class="sec-head"><div class="num">Phase 16</div>'
    '<h2 id="phase-p16-enterprise-architecture-leadership-and-interview-readiness">Enterprise Architecture, Leadership and Interview Readiness</h2>'
    '<p class="tagline">Seeing the whole enterprise, making the commercial case, leading architecture work, and turning the portfolio into a job</p>'
    '<div class="chips"><span class="chip k">14 topics</span><span class="chip">Requires: P15</span></div></div>'
    "<p>Senior architects are hired for judgement, commercial sense and leadership as much as for design. "
    "This phase first steps up from one solution to the whole enterprise: capability maps, portfolios and roadmaps, then the procurement rules, business cases, bids and licences that decide what is bought and funded. "
    "These come last because each draws on the whole landscape the earlier phases built: the platforms and sectors of P09, the integration platform of P10–P11 and the AI programme of P12–P15. "
    "The phase then rounds out leadership, and turns sixteen phases of work into a portfolio, interview stories and practised performances for the formats UK employers use. "
    "It also positions the learner for the target market: public sector, health and utilities, Azure-first, with integration and sovereign AI as the edge.</p>\n\n"
    '<h3 id="p16-1-enterprise-architecture">P16.1 Enterprise architecture</h3>\n'
    + P[1] + P[2]
    + '<h3 id="p16-2-commercial">P16.2 Commercial</h3>\n'
    + P[13] + P[14] + P[15] + P[16]
    + '<h3 id="p16-3-leadership">P16.3 Leadership</h3>\n'
    + Q[1] + Q[2] + Q[3] + Q[4]
    + '<h3 id="p16-4-getting-hired">P16.4 Getting hired</h3>\n'
    + Q[5] + Q[6] + Q[7] + Q[8]
    + '<h3 id="p16-practice">P16 practice</h3>\n'
    "<p><strong>Questionbank &amp; Drill Pack.</strong> A question bank for every topic above, plus drill sets on: capability-map and TIME classification; procurement-route questions; five-case model sets; licensing comparisons; mixed spaced-repetition sets across all phases; interview-question rapid-fire.</p>\n"
    "<p><strong>Guided labs</strong> <em>(the manual rep)</em></p><ol>"
    "<li>Build RVW's capability map in an ArchiMate tool, with a lifecycle heat map.</li>"
    "<li>Build a five-year cost and benefit model with net present value for a stated investment.</li>"
    "<li>Record a ten-minute portfolio walk-through and review it against the rubric.</li>"
    "<li>Run three full mock interview loops: competency, system design and presentation.</li></ol>\n"
    "<p><strong>Unguided tickets</strong></p><ul>"
    "<li><strong>RVW-1601 — Landscape and capability map.</strong> All systems, owners, lifecycle status and capabilities served. Acceptance: a keep, replace or retire recommendation for every system.</li>"
    "<li><strong>RVW-1602 — Business case.</strong> A five-case business case for RVW's AI assistant programme (the work of P13–P15), with options, costs, benefits and benefits realisation.</li>"
    "<li><strong>RVW-1603 — Consultancy exercise.</strong> Respond to a mock tender from a fictional NHS trust for an integration service: solution, assumptions, risks and price.</li>"
    "<li><strong>RVW-1604 — Architecture strategy.</strong> RVW's two-year architecture strategy.</li>"
    "<li><strong>RVW-1605 — Final design authority.</strong> Present the complete portfolio to a mock design authority and act on its conditions.</li></ul>\n"
    "<p><strong>Broken Artefact Critique.</strong> Two critiques: a business case and tender response seeded with ten flaws (benefits double-counted, licence growth ignored, an exit cost missing, an assumption that contradicts the requirements), 50 minutes; and a peer's or a supplied portfolio piece seeded with presentation and reasoning flaws, 40 minutes.</p>\n"
    "<p><strong>Scenario Interrogation.</strong> Defend RVW-1602 to a finance director and a procurement lead; defend RVW-1603 to a trust's evaluation panel; then three full mock panel interviews on portfolio pieces, each with different personas.</p>\n"
    "<p><strong>Live Whiteboard.</strong> Three 60-minute system-design interviews drawn from public-sector, health and utility scenarios.</p>\n"
    "<p><strong>GBP FinOps Simulation.</strong> Five-year total cost of ownership for the options in RVW-1602, including licences, run costs, skills and exit; then a cost challenge in interview format: defend a design's cost to a finance panel in ten minutes.</p>\n"
    '<blockquote class="exit"><div class="ctitle">Exit verification (one day, pass/fail)</div></blockquote><ul>'
    "<li>Write the strategic and economic cases for a supplied scenario, and defend them in a Scenario Interrogation</li>"
    "<li>A full mock interview loop: competency, a 60-minute system design and a portfolio presentation with panel questions</li>"
    "<li>The critiques, scored to the phase threshold</li></ul>"
    "<p><strong>To pass:</strong> Sound, honest cases and a composed defence; rubric pass in all three interviews, judged against the standard of a mid-to-senior Solution Architect offer; and the critique threshold met.</p>\n"
    '<blockquote class="cert"><div class="ctitle">Certification target</div><p>TOGAF Enterprise Architecture Practitioner is optional after this phase.</p></blockquote>\n'
    "<p><strong>Capstone contribution.</strong> Commit RVW-1601 to RVW-1605 under <code>16-enterprise/</code>, then finish <code>rvw-architecture</code>: a README that leads to the best work, the decision register, the recordings and the interview stories.</p><hr></section>"
)
# Replace P16 first (later in the file), then P09.
t = t[:a16] + p16 + t[b16:]
t = t[:a9] + p09 + t[b9:]
for sid in ("phase-p09-the-enterprise-context", "phase-p16-architecture-leadership-and-interview-readiness"):
    new = {"phase-p09-the-enterprise-context": "phase-p09-enterprise-platforms-and-sectors",
           "phase-p16-architecture-leadership-and-interview-readiness": "phase-p16-enterprise-architecture-leadership-and-interview-readiness"}[sid]
    t = t.replace(sid, new)

# ---------------------------------------------------------------- the remap
TOPIC = {}
for n in range(1, 17):
    TOPIC[(5, n)] = (5, n)  # placeholder, overwritten below
TOPIC = {}
# P03
for n in range(1, 7):
    TOPIC[(3, n)] = (3, n)
TOPIC.update({(3, 11): (3, 7), (3, 7): (3, 8), (3, 8): (3, 9), (3, 9): (3, 10),
              (3, 10): (4, 15), (3, 12): (8, 7)})
# P04
for n in range(1, 4):
    TOPIC[(4, n)] = (4, n)
TOPIC[(5, 1)] = (4, 4)
for n in range(4, 14):
    TOPIC[(4, n)] = (4, n + 1)
for n in range(14, 23):
    TOPIC[(4, n)] = (4, n + 2)
# Security P05 -> P06
for n in range(2, 12):
    TOPIC[(5, n)] = (6, n - 1)
# Delivery P06 -> P07, Craft P07 -> P05
for n in range(1, 12):
    TOPIC[(6, n)] = (7, n)
for n in range(1, 17):
    TOPIC[(7, n)] = (5, n)
# P08
for n in range(1, 7):
    TOPIC[(8, n)] = (8, n)
for n in range(7, 12):
    TOPIC[(8, n)] = (8, n + 1)
# P09 and P16
p09_order = [3, 4, 5, 6, 7, 17, 8, 9, 10, 11, 12]
for i, old in enumerate(p09_order, 1):
    TOPIC[(9, old)] = (9, i)
for i, old in enumerate([1, 2, 13, 14, 15, 16], 1):
    TOPIC[(9, old)] = (16, i)
for n in range(1, 9):
    TOPIC[(16, n)] = (16, n + 6)
PHASE = {5: 6, 6: 7, 7: 5}
TICKET = {"5": "6", "6": "7", "7": "5"}
FOLDER = {"05-security": "06-security", "06-delivery": "07-delivery", "07-craft": "05-craft"}

# Protect the Granularity Review's first column (old v0.3 IDs, plain text).
ga, gb = section_bounds("appendix-granularity-review")
gsec = t[ga:gb]
gsec_p = re.sub(r"<tr><td>P(\d\d)-T(\d\d)</td>", lambda m: f"<tr><td>\x00{m.group(1)}\x01{m.group(2)}</td>", gsec)
t = t[:ga] + gsec_p + t[gb:]

RX = re.compile(
    r"(?P<topic>(?<![A-Za-z0-9])(?P<tp>[Pp])(?P<tph>\d\d)-(?P<tt>[Tt])(?P<tn>\d\d)(?![0-9]))"
    r"|(?P<ticket>RVW-(?P<tk>[567])(?P<tkn>\d\d)(?![0-9]))"
    r"|(?P<folder>(?<![0-9])(?:05-security|06-delivery|07-craft)/)"
    r"|(?P<phw>Phase 0(?P<phwn>[567])(?![0-9]))"
    r"|(?P<ph>(?<![A-Za-z0-9])(?P<php>[Pp])0(?P<phn>[567])(?![0-9])(?!-[Tt]\d))"
)
stats = {"topic": 0, "ticket": 0, "folder": 0, "phase": 0}


def repl(m):
    if m.group("topic"):
        key = (int(m.group("tph")), int(m.group("tn")))
        if key not in TOPIC:
            return m.group(0)
        np_, nn = TOPIC[key]
        stats["topic"] += 1
        return f"{m.group('tp')}{np_:02d}-{m.group('tt')}{nn:02d}"
    if m.group("ticket"):
        stats["ticket"] += 1
        return f"RVW-{TICKET[m.group('tk')]}{m.group('tkn')}"
    if m.group("folder"):
        stats["folder"] += 1
        return FOLDER[m.group(0)[:-1]] + "/"
    if m.group("phw"):
        stats["phase"] += 1
        return f"Phase 0{PHASE[int(m.group('phwn'))]}"
    stats["phase"] += 1
    return f"{m.group('php')}0{PHASE[int(m.group('phn'))]}"


# Only the visible document is remapped; the subdata JSON is regenerated below.
t = RX.sub(repl, t)
t = t.replace("\x00", "P").replace("\x01", "-T")
print("remap counts:", stats)

# ---------------------------------------------------------------- reorder sections (A)
def cut(h2id):
    global t
    a, b = section_bounds(h2id)
    block = t[a:b]
    t = t[:a] + t[b:]
    return block


craft = cut("phase-p05-the-architect-s-craft")
a, _ = section_bounds("phase-p06-security-and-identity-for-architects")
t = t[:a] + craft + t[a:]

# ---------------------------------------------------------------- post-remap manual edits
def in_section(h2id, old, new, count=1):
    global t
    a, b = section_bounds(h2id)
    t = t[:a] + sub1(old, new, t[a:b], count) + t[b:]


in_section("phase-p05-the-architect-s-craft", '<span class="chip">Requires: P01–P07</span>', '<span class="chip">Requires: P01–P04</span>')
in_section("phase-p06-security-and-identity-for-architects", '<span class="chip">Requires: P04</span>', '<span class="chip">Requires: P04, P05</span>')
in_section("phase-p07-delivery-infrastructure-as-code-and-operations", '<span class="chip">Requires: P04, P06</span>', '<span class="chip">Requires: P04–P06</span>')
in_section("phase-p08-architecture-patterns-and-distributed-systems", '<span class="chip">Requires: P05</span>', '<span class="chip">Requires: P05–P07</span>')

# Start Here: phases table.
rows = {
    5: '<tr><td><span class="pdot" style="--ph:88"></span>P05</td><td>The Architect\'s Craft</td><td>B · Architecture Core</td><td>TOGAF Enterprise Architecture Foundation</td></tr>',
    6: '<tr><td><span class="pdot" style="--ph:340"></span>P06</td><td>Security and Identity for Architects</td><td>B · Architecture Core</td><td>—</td></tr>',
    7: '<tr><td><span class="pdot" style="--ph:212"></span>P07</td><td>Delivery, Infrastructure as Code and Operations</td><td>B · Architecture Core</td><td>HashiCorp Terraform Associate (optional)</td></tr>',
}
m5 = re.search(r'<tr><td><span class="pdot" style="--ph:340"></span>P06</td>.*?</tr>\n<tr><td><span class="pdot" style="--ph:212"></span>P07</td>.*?</tr>\n<tr><td><span class="pdot" style="--ph:88"></span>P05</td>.*?</tr>', t)
assert m5, "phases table rows"
t = t[:m5.start()] + rows[5] + "\n" + rows[6] + "\n" + rows[7] + t[m5.end():]
m9 = re.search(r'(<tr><td><span class="pdot" style="--ph:300"></span>P09</td><td>)The Enterprise Context(</td>)', t)
assert m9
t = t[:m9.start()] + m9.group(1) + "Enterprise Platforms and Sectors" + m9.group(2) + t[m9.end():]
sub1("<td>Architecture Leadership and Interview Readiness</td><td>E · Convergence</td>",
     "<td>Enterprise Architecture, Leadership and Interview Readiness</td><td>E · Convergence</td>")
print("Part A labels:", len(re.findall(r"A · Foundations", t)))

sub1("<p><strong>The order is deliberate.</strong> Part A comes first so that you have built networks, software, data stores and cloud foundations with your own hands before you are asked to design them. Part B teaches the architect's method on top of that.",
     "<p><strong>The order is deliberate.</strong> Part A comes first so that you have built networks, software, data stores and cloud foundations with your own hands, and met the security principles every design rests on, before you are asked to design them. Part B opens with the architect's method (P05), so that security (P06), delivery (P07) and patterns (P08) are learned as design disciplines with requirements, decisions and reviews already in hand; P09 then places solutions inside enterprise platforms and regulated sectors.")
sub1("Part E then joins the two.</p>",
     "Part E then joins the two, and P16 finishes with enterprise architecture, commercial skills and leadership, which draw on the whole landscape built before them. Wherever a phase meets a concept before the topic that teaches it, the syllabus says so (\"at a first pass, ahead of …\") and the topic page introduces it at that depth.</p>")

# Certification table: TOGAF Foundation (P05) before Terraform (P07).
mt = re.search(r"<tr><td><strong>HashiCorp Terraform Associate</strong>.*?</tr>\n", t)
mg = re.search(r"<tr><td><strong>TOGAF Enterprise Architecture Foundation.*?</tr>\n", t)
assert mt and mg and mt.end() == mg.start(), "cert rows adjacent"
t = t[:mt.start()] + mg.group(0) + mt.group(0) + t[mg.end():]

# Phase lists and ranges the remap cannot get right on its own.
sub1("P01–P07 have shorter whiteboard warm-ups", "P01–P04 have shorter whiteboard warm-ups")
sub1("P01–P07 have 15–20 minute whiteboard warm-ups", "P01–P04 have 15–20 minute whiteboard warm-ups")
sub1("(P01–P07, P10, P11, P13–P15)", "(P01–P04, P06, P07, P10, P11, P13–P15)", count=2)
sub1("Certification preparation</strong> (P04, P07, P05, P08, P11, P13, P14, P16)", "Certification preparation</strong> (P04, P05, P07, P08, P11, P13, P14, P16)")
sub1("licences and total cost of ownership (P09)", "licences and total cost of ownership (P09, P16)")

# Capstone table in Start Here.
mc = re.search(r"<tr><td>P06</td><td>RVW's identity architecture.*?</tr>\n<tr><td>P07</td><td>A reference workload.*?</tr>\n<tr><td>P05</td><td>Architecture pack v1.*?</tr>\n", t, re.S)
assert mc, "capstone rows"
r6, r7, r5 = re.findall(r"<tr>.*?</tr>\n", mc.group(0))
t = t[:mc.start()] + r5 + r6 + r7 + t[mc.end():]
sub1("<td>P08</td><td>An event-driven redesign of the work-order flow, a resilience design and a strangler-pattern migration plan off the legacy scheduling system</td>",
     "<td>P08</td><td>An event-driven redesign of the work-order flow, a resilience design, a strangler-pattern migration plan off the legacy scheduling system and the leakage data platform</td>")
sub1("<td>P09</td><td>RVW's enterprise landscape and capability map, an options appraisal and a business case for the integration platform</td>",
     "<td>P09</td><td>RVW's platform integration surfaces, a fit-gap and plan for replacing the billing system, and the customer portal's accessibility and regulatory assurance plan</td>")
sub1("<td>P16</td><td>The finished portfolio, a recorded design authority presentation and a set of rehearsed interview stories</td>",
     "<td>P16</td><td>RVW's capability map, a business case for the AI programme, a tender response, the architecture strategy, and the finished portfolio with a recorded design authority presentation and a set of rehearsed interview stories</td>")

# Granularity Review note.
sub1("Old IDs below are those of version 0.3; new IDs link to the topic.</p>",
     "Old IDs below are those of version 0.3; new IDs link to the topic and follow the reordering of 10 December 2026, recorded in the build log.</p>")

# ---------------------------------------------------------------- Topic Index (regenerated)
ia, ib = section_bounds("appendix-topic-index")
isec = t[ia:ib]
row_by_id = {m.group(1): m.group(0) for m in re.finditer(r'<tr><td><a class="tlink" href="#(p\d\d-t\d\d)">.*?</tr>', isec)}
assert len(row_by_id) == 228, len(row_by_id)
order = re.findall(r'<p class="topic" id="(p\d\d-t\d\d)">', t)
assert len(order) == 228 and len(set(order)) == 228
blocks = []
for ph in range(1, 17):
    ids = [i for i in order if i.startswith(f"p{ph:02d}-")]
    assert ids == sorted(ids), (ph, ids)
    blocks.append(f'<h3 id="phase-p{ph:02d}">Phase P{ph:02d}</h3><div class="tw wide n1"><table><thead><tr><th>ID</th><th>File</th><th>Topic</th><th>Tier</th></tr></thead><tbody>'
                  + "".join(row_by_id[i] for i in ids) + "</tbody></table></div>")
first = isec.index('<h3 id="phase-p01">')
last = isec.rindex("</tbody></table></div>") + len("</tbody></table></div>")
isec = isec[:first] + "\n".join(blocks) + isec[last:]
t = t[:ia] + isec + t[ib:]

# ---------------------------------------------------------------- nav and subdata
secs = list(re.finditer(r'<section class="sec" style="--h:(\d+)"><div class="sec-head"><div class="num">Phase (\d\d)</div><h2 id="([^"]+)">([^<]+)</h2>', t))
assert [int(m.group(2)) for m in secs] == list(range(1, 17)), [m.group(2) for m in secs]
nav_a = t.index('<a href="#phase-p01')
nav_b = t.index('<a href="#end-of-the-curriculum-what-you-have-now"')
nav = "".join(f'<a href="#{m.group(3)}" data-id="{m.group(3)}" style="--h:{m.group(1)}"><span class="no">{m.group(2)}</span>{m.group(4)}</a>' for m in secs)
t = t[:nav_a] + nav + t[nav_b:]

sa = t.index('<script type="application/json" id="subdata">') + len('<script type="application/json" id="subdata">')
sb = t.index("</script>", sa)
old_sub = json.loads(t[sa:sb])
new_sub = {}
phase_keys = {m.group(3): m for m in secs}
for k, v in old_sub.items():
    if re.match(r"phase-p\d\d-", k):
        continue
    if k == "appendix-topic-index":
        v = dict(v)
        v["items"] = [[f"Phase P{p:02d}", f"phase-p{p:02d}"] for p in range(1, 17)]
    new_sub[k] = v
    if k == "content-build-specification":
        for m in secs:
            a, b = section_bounds(m.group(3))
            h3s = re.findall(r'<h3 id="([^"]+)">(.*?)</h3>', t[a:b])
            new_sub[m.group(3)] = {"h": int(m.group(1)), "label": f"Phase {m.group(2)}", "items": [[re.sub(r"<[^>]+>", "", txt), i] for i, txt in h3s]}
assert len(new_sub) == len(old_sub), (len(new_sub), len(old_sub))
t = t[:sa] + json.dumps(new_sub, ensure_ascii=False) + t[sb:]

# ---------------------------------------------------------------- hero
import html as _html
_c = t[t.index('<div class="content">'):t.index('<div class="foot">')]
words = len(_html.unescape(re.sub(r"<[^>]+>", " ", _c)).split())
sub1("Version 0.4 (draft) · 30 November 2026 · Phases P01–P16", "Version 0.5 (draft) · 10 December 2026 · Phases P01–P16")
sub1('<span class="pill"><b>26,538</b> words</span>', f'<span class="pill"><b>{words:,}</b> words</span>')
sub1('<span class="pill"><b>225</b> topics</span>', '<span class="pill"><b>228</b> topics</span>')
sub1('<span class="pill">Version <b>0.4</b> draft</span><span class="pill">Updated <b>30 November 2026</b></span>',
     '<span class="pill">Version <b>0.5</b> draft</span><span class="pill">Updated <b>10 December 2026</b></span>')
print("words in the content area:", words)

open(DST, "w", encoding="utf-8").write(t)
print("topics:", len(order), "bytes:", len(t.encode()))
