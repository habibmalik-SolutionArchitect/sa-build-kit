#!/usr/bin/env python3
"""Review fixes and second reorder of the syllabus (11 December 2026).

Stage 1: fixes from the independent review of the 10 December reorder.
Stage 2: content for the second reorder, written with current IDs.
Stage 3: one remap (tools/reorder2_map.py) of topic IDs, phase numbers,
         tickets and capstone folders; the Granularity Review's first column
         is protected.
Stage 4: section order, chips, Start Here tables, hero, closing section,
         Topic Index, navigation and sub-navigation.

Usage: python3 tools/apply_reorder_2026_12_11.py IN.html OUT.html
"""
import html as _html
import json
import re
import sys

sys.path.insert(0, "tools")
from reorder2_map import remap  # noqa: E402

SRC, DST = sys.argv[1], sys.argv[2]
t = open(SRC, encoding="utf-8").read()


def sub1(old, new, text=None, count=1):
    global t
    target = t if text is None else text
    n = target.count(old)
    assert n == count, f"expected {count} of {old[:90]!r}, found {n}"
    out = target.replace(old, new)
    if text is None:
        t = out
    return out


def bounds(h2id):
    h = t.index(f'<h2 id="{h2id}"')
    a = t.rindex('<section class="sec"', 0, h)
    b = t.index("</section>", h) + len("</section>")
    return a, b


def in_sec(h2prefix, old, new, count=1):
    global t
    m = re.search(r'<h2 id="(%s[^"]*)"' % re.escape(h2prefix), t)
    a, b = bounds(m.group(1))
    t = t[:a] + sub1(old, new, t[a:b], count) + t[b:]


def topic_para(tid):
    m = re.search(r'<p class="topic" id="%s">.*?</p>\n' % tid, t)
    assert m, tid
    return m.group(0)


# ======================================================================= stage 1
# C1 fitness functions get a real home in P07-T02.
sub1("GitHub Actions and Azure DevOps pipelines, environments and approvals, federated credentials to the cloud, reusable templates.",
     "GitHub Actions and Azure DevOps pipelines, environments and approvals, federated credentials to the cloud, reusable templates, and the fitness functions met in P05-T15 run as pipeline gates.")
sub1("with tests, scanning, an SBOM and federated deployment to Azure",
     "with tests, scanning, an SBOM, one architectural fitness function and federated deployment to Azure")
sub1("P07 builds the pipelines that run them", "P07-T02 runs them as pipeline gates")
# M1 roadmap and enterprise architect in the integration-architecture phase.
sub1("Approach, layers, standards and roadmap for RVW.",
     "Approach, layers, standards and a sequenced list of the first integrations to move (a first pass at roadmapping, taught in P15-T10).")
sub1("before an enterprise architect and a security architect",
     "before an enterprise architect (questions limited to how the integration layers serve RVW's systems; capability maps come in P16-T01) and a security architect")
# M2 Craft practice marked as first passes for security and operations.
sub1("risks and costs stated.",
     "risks and costs stated; the security and operations sections at a first pass, from P04-T04's principles and P05-T05's NFRs (RVW-601 and RVW-703 revisit them).")
sub1("before a mock design authority chair, security architect and finance partner",
     "before a mock design authority chair, security architect (questions limited to the security principles and security NFRs met so far) and finance partner")
sub1("two ADRs and an HLD", "two ADRs and an HLD whose security and operations sections are at a first pass")
# M3 pipeline ideas in Security marked.
sub1("and security testing in delivery.", "and security testing in delivery at a first pass (P07-T06 builds it into the pipeline).")
sub1("a secret in a pipeline variable", "a secret in a pipeline variable (pipelines as met in P02-T07)")
sub1("for services and pipelines",
     "for services and for the CI pipelines met in P02-T07 (P07-T02 covers federated pipeline credentials in depth)")
# M5 spend controls; M6 funded roadmap.
sub1("spend controls,", "spend controls (the business case they ask for is met here at a first pass; P16-T04 teaches it),")
sub1("dependencies and decision points.",
     "dependencies and decision points, with the cost and benefit of each stage at a first pass (P16-T04 turns them into a business case).")
sub1("A staged, funded roadmap", "A staged roadmap with the cost and benefit of each stage")
# M7 the five cases agree (the P16 exit is rebuilt in stage 2).
sub1("Write the economic and commercial cases for a technology investment.",
     "Write the strategic, economic and commercial cases for a technology investment.")
# M8 older unmarked dependencies.
sub1("Acceptance: decision record with cost and risk.",
     "Acceptance: a written recommendation with cost and risk (written as a decision record from P05-T08 onwards).")
sub1("Acceptance: options appraisal with a recommendation.", "Acceptance: a side-by-side comparison with a recommendation.")
sub1("with Azure Service Bus and a transactional outbox",
     "with Azure Service Bus (met here at a first pass; P11-T03 teaches it in depth) and a transactional outbox")
sub1("Redesign the work-order flow between Salesforce, SAP and the field system.",
     "Redesign the work-order flow between Salesforce, SAP and the field system, treating each as a black box that emits and accepts events (P11-T11 and P11-T12 add their real integration surfaces).")
sub1("how versioning works,", "how you would version it later (P10-T05 teaches versioning),")
sub1("in a context diagram", "in a simple context diagram (boxes and lines; P05-T09 teaches C4)")
# m1 P04-T04 position.
sub1("met here, straight after P04-T01's shared responsibility,", "met here, at the end of P04.1 and after P04-T01's shared responsibility,")
# m2 and m3 first-pass notes name topics.
sub1("at a first pass ahead of P07.", "at a first pass ahead of P07-T02.")
sub1("Security and operability NFRs are met here at a first pass, ahead of P06 and P07, and accessibility ahead of P09-T08: this topic teaches how to state and test them, and those phases teach what good targets are.",
     "Security, operability, performance and recovery NFRs are met here at a first pass, and accessibility ahead of P09-T08: this topic teaches how to state and test an NFR, and later topics teach what meets it (security controls from P06-T04's threat models onwards, service levels in P07-T10, performance in P08-T09 and recovery targets in P08-T10).")
# m4 other unmarked previews.
sub1("standards and patterns libraries; reference architectures", "standards and patterns libraries (patterns themselves in P08-T01); reference architectures")
sub1("a first look at API Management", "a first look at API Management (ahead of P10-T06 and P11-T01)")
# m5 P16 topics build on earlier first passes.
sub1("roadmapping replacements", "roadmapping replacements (building on P15-T10's roadmaps)")
sub1("Licensing models (per user, per core, consumption, enterprise agreements), supplier risk, lock-in and exit.",
     "Licensing models (per user, per core, consumption, enterprise agreements), supplier risk, lock-in and exit, building on the first passes in P11-T14 and P09-T05.")
sub1("tenders, evaluation criteria and the architect's role in them.",
     "tenders, evaluation criteria and the architect's role in them, building on the first passes in P11-T14 and P14-T15.")
# m6 residency links back to the law.
m = re.search(r'<p class="topic" id="p04-t15">.*?</p>', t)
para = m.group(0)
assert para.count("provider support access") == 1
newpara = para.replace("provider support access", "provider support access, and P03-T10's international transfer rules applied to each copy", 1)
t = t.replace(para, newpara)
# m7 Start Here.
sub1("Every topic is placed after the topics it depends on, and every prerequisite is named by its topic ID.",
     "Every topic is placed after the topics it depends on, or meets a concept at a first pass and names the later topic that teaches it; every prerequisite is named by its topic ID.")
# m9 P08 intro.
sub1("This phase teaches the pattern vocabulary and judgement that the two specialisms build on, and prepares for AZ-305.</p>",
     "This phase teaches the pattern vocabulary and judgement that the two specialisms build on, lays out data platforms (P08-T07) on P03's foundations, and prepares for AZ-305.</p>")
# m10 P09 FinOps first pass.
sub1("including licences at a first pass,", "including licences and total cost of ownership as met in P11-T14 (licensing in depth in P16-T06),")
# m11 P04 exit tests residency.
in_sec("phase-p04", "<li>Map the design to AWS on paper</li>",
       "<li>State the region of every copy of the design's data, backups and replicas included</li><li>Map the design to AWS on paper</li>")

# ======================================================================= stage 2
# SAP and Salesforce are met first in the integration-platforms phase.
sub1("SAP Integration Suite (Cloud Integration), OData, IDocs and SAP events, and connecting SAP to non-SAP platforms.",
     "What SAP S/4HANA is and its core modules at a first pass (P09-T01 covers the platform), then SAP Integration Suite (Cloud Integration), OData, IDocs, BAPIs and SAP events, and connecting SAP to non-SAP platforms.")
sub1("REST, Bulk and Composite APIs, Platform Events,",
     "Salesforce's data model and governor limits at a first pass (P09-T02 covers CRM platforms), then REST, Bulk and Composite APIs, Platform Events,")
sub1("Core modules, the clean-core principle, extension through SAP BTP, and the integration surfaces (OData, IDocs, BAPIs, events). <em>Outcome:</em> Design an extension or integration that keeps SAP's core clean.",
     "Core modules, the clean-core principle and extension through SAP BTP, building on the integration surfaces taught in P11-T11. <em>Outcome:</em> Design an extension that keeps SAP's core clean.")
sub1("Data models, platform capabilities, governor limits, and integration options (REST, Bulk, Platform Events, Change Data Capture, Dataverse).",
     "Data models, platform capabilities and governor limits; Dynamics 365 and Dataverse; building on P11-T12's Salesforce integration options.")
# Selection is taught first for integration platforms, then applied to SaaS (M4: TCO home).
sub1("<strong>Integration platform selection.</strong> P09-T05's selection method applied to integration platforms: selection criteria, licensing models, skills, lock-in, total cost and proof-of-concept design; public procurement rules at a first pass, ahead of P16-T03.",
     "<strong>Integration platform selection.</strong> Requirements-led selection applied to integration platforms: selection criteria, licensing models and lock-in, skills, total cost of ownership over the life of a contract (licences, run, migration, skills and exit) and proof-of-concept design; public procurement rules at a first pass, ahead of P16-T03, and licensing in depth in P16-T06.")
sub1("<strong>SaaS selection and build against buy.</strong> Requirements-led selection, fit-gap analysis, configure against customise, licensing models and lock-in at a first pass (ahead of P16-T06), exit plans and data portability.",
     "<strong>SaaS selection and build against buy.</strong> P11-T14's selection method and total cost of ownership applied to SaaS: requirements-led selection, fit-gap analysis, configure against customise, licensing models and lock-in (in depth in P16-T06), exit plans and data portability.")
# The integration-platforms intro says the platforms themselves come next.
sub1("covers SAP and Salesforce integration in practice,",
     "covers SAP and Salesforce integration in practice (meeting each platform at the depth integration needs; P09 covers the platforms themselves),")
# The integration-architecture whiteboard names SAP and Salesforce as black boxes.
sub1("replace nightly files between SAP, Salesforce and the field system with real-time integration;",
     "replace nightly files between SAP, Salesforce and the field system with real-time integration, treating each as a black box that sends and receives data (P11-T11 and P11-T12 add their surfaces);")
# Enterprise Platforms and Sectors now follows the integration phases.
a, b = bounds("phase-p09-enterprise-platforms-and-sectors")
s9 = t[a:b]
i = s9.index("<p>Real solutions are built around")
j = s9.index("</p>", i) + 4
s9 = s9[:i] + (
    "<p>Real solutions are built around SAP, Salesforce, Dynamics, Workday and ServiceNow, and inside public-sector, health or utility regulation. "
    "Architects who know these platforms and sectors get hired; those who do not design things that cannot be integrated, assured or approved. "
    "This phase comes after the integration phases (P10–P11), so each platform is met with its integration surfaces already understood, and the phase concentrates on the platforms themselves: "
    "clean core and extension, governor limits, low-code governance, fit-gap and transformation. "
    "It weights the three sectors the curriculum targets — public sector, health and utilities — and adds Islamic finance at awareness level as a permitted niche. "
    "Enterprise architecture and the commercial skills come in P16; where a topic here touches them, it does so at a first pass.</p>") + s9[j:]
s9 = sub1("<li>Create a Salesforce Developer Edition data model and call it through its REST and Bulk APIs.</li>",
          "<li>Extend a Salesforce Developer Edition data model with a custom object, a validation rule and a flow, and check the governor limits it uses.</li>", s9)
s9 = sub1("<li>Explore SAP BTP and call an S/4HANA sample OData service.</li>",
          "<li>Build a side-by-side extension on SAP BTP against an S/4HANA sample service, keeping the core clean.</li>", s9)
s9 = sub1("<strong>RVW-901 — Platform integration surfaces.</strong> For SAP S/4HANA, Salesforce, Workday and ServiceNow at RVW: the surfaces each exposes, which to use for each current flow, and the limits that apply.",
          "<strong>RVW-901 — Platform landscape.</strong> For SAP S/4HANA, Salesforce, Workday and ServiceNow at RVW: what each platform owns, how it is extended, which surface each current flow should use (building on RVW-1101's integration platform), and the limits that apply.", s9)
t = t[:a] + s9 + t[b:]
# RVW-1602 gets a first pass in P12.
sub1("prioritisation; when not to use AI; measuring success.",
     "prioritisation; when not to use AI; measuring success; and a one-page case for a use case (costs, benefits and risks) at a first pass, ahead of P16-T04.")
sub1("Feasibility for the top three, with data readiness and success measures.",
     "Feasibility for the top three, with data readiness and success measures, and a one-page case (costs, benefits and risks) for the top one.")
# TOGAF Foundation is sat after P16, not P05.
in_sec("phase-p05", '<blockquote class="cert"><div class="ctitle">Certification target</div><p>Sit TOGAF Enterprise Architecture Foundation after you pass.</p></blockquote>\n', "")
sub1("<td>P05</td><td>P05 teaches the TOGAF vocabulary and the Architecture Development Method in practice</td>",
     "<td>P16</td><td>P05 teaches the TOGAF vocabulary and the Architecture Development Method in practice; P16 adds the enterprise-level content the exam also covers (capability-based planning and the architecture landscape)</td>")
sub1("(December 2026 market audit); P05 teaches the knowledge", "(December 2026 market audit); P05 and P16 teach the knowledge")
sub1("P05 (Foundation), P16 (Practitioner)", "P16 (Foundation; Practitioner optional)")

# The old P16 splits into P16 and P17.
a16, b16 = bounds("phase-p16-enterprise-architecture-leadership-and-interview-readiness")
Q = {i: topic_para(f"p16-t{i:02d}") for i in range(1, 15)}
cert = '<blockquote class="cert"><div class="ctitle">Certification target</div><p>Sit TOGAF Enterprise Architecture Foundation after you pass. TOGAF Enterprise Architecture Practitioner is optional.</p></blockquote>\n'
p16 = (
    '<section class="sec" style="--h:320"><div class="sec-head"><div class="num">Phase 16</div>'
    '<h2 id="phase-p16-enterprise-architecture-and-commercial">Enterprise Architecture and Commercial</h2>'
    '<p class="tagline">Seeing the whole enterprise, setting its direction and making the commercial case</p>'
    '<div class="chips"><span class="chip k">7 topics</span><span class="chip">Requires: P15</span></div></div>'
    "<p>Senior architects are hired for judgement and commercial sense as much as for design. "
    "This phase steps up from one solution to the whole enterprise: capability maps, portfolios, rationalisation and architecture strategy, then the procurement rules, business cases, bids and licences that decide what is bought and funded. "
    "It comes after the integration, platform and AI work because each of these draws on that whole landscape, and it deepens the first passes met earlier: "
    "selection and total cost of ownership in P11-T14, procurement in P14-T15, the one-page case in P12-T09 and roadmaps in P15-T10.</p>\n\n"
    '<h3 id="p16-1-enterprise-architecture-and-strategy">P16.1 Enterprise architecture and strategy</h3>\n'
    + Q[1] + Q[2] + Q[9]
    + '<h3 id="p16-2-commercial">P16.2 Commercial</h3>\n'
    + Q[3] + Q[4] + Q[5] + Q[6]
    + '<h3 id="p16-practice">P16 practice</h3>\n'
    "<p><strong>Questionbank &amp; Drill Pack.</strong> A question bank for every topic above, plus drill sets on: capability-map and TIME classification; procurement-route questions; five-case model sets; licensing comparisons.</p>\n"
    "<p><strong>Guided labs</strong> <em>(the manual rep)</em></p><ol>"
    "<li>Build RVW's capability map in an ArchiMate tool, with a lifecycle heat map.</li>"
    "<li>Build a five-year cost and benefit model with net present value for a stated investment.</li>"
    "<li>Write the technical part of a tender and score three supplied responses against it.</li></ol>\n"
    "<p><strong>Unguided tickets</strong></p><ul>"
    "<li><strong>RVW-1601 — Landscape and capability map.</strong> All systems, owners, lifecycle status and capabilities served. Acceptance: a keep, replace or retire recommendation for every system.</li>"
    "<li><strong>RVW-1602 — Business case for the next funding stage.</strong> A five-case business case for taking RVW's AI assistants from pilot to full rollout, following RVW-1503's roadmap and building on RVW-1202's one-page case: options, costs, benefits and benefits realisation.</li>"
    "<li><strong>RVW-1603 — Consultancy exercise.</strong> Respond to a mock tender from a fictional NHS trust for an integration service: solution, assumptions, risks and price.</li>"
    "<li><strong>RVW-1604 — Architecture strategy.</strong> RVW's two-year architecture strategy, consistent with RVW-1601 and RVW-1503.</li></ul>\n"
    "<p><strong>Broken Artefact Critique.</strong> A business case and tender response seeded with ten flaws: benefits double-counted, licence growth ignored, an exit cost missing, an assumption that contradicts the requirements. 50 minutes.</p>\n"
    "<p><strong>Scenario Interrogation.</strong> Defend RVW-1602 to a finance director and a procurement lead; defend RVW-1603 to a trust's evaluation panel.</p>\n"
    "<p><strong>Live Whiteboard.</strong> 60 minutes: two councils are merging; map their combined capabilities, classify the main systems and sketch a three-stage roadmap; a funding cut is injected at minute 30.</p>\n"
    "<p><strong>GBP FinOps Simulation.</strong> Five-year total cost of ownership for the options in RVW-1602, including licences, run costs, skills and exit.</p>\n"
    '<blockquote class="exit"><div class="ctitle">Exit verification (one day, pass/fail)</div></blockquote><ul>'
    "<li>Classify a supplied application portfolio with TIME and recommend keep, replace or retire for each system</li>"
    "<li>Name the procurement route for one replacement and write its evaluation criteria</li>"
    "<li>Write the strategic, economic and commercial cases for a supplied scenario, and defend them in a Scenario Interrogation</li>"
    "<li>The critique, scored to the phase threshold</li></ul>"
    "<p><strong>To pass:</strong> Defensible portfolio decisions, a lawful and fair procurement route, sound and honest cases with a composed defence, and the critique threshold met.</p>\n"
    + cert +
    "<p><strong>Capstone contribution.</strong> Commit RVW-1601 to RVW-1604 under <code>16-enterprise/</code>.</p><hr></section>"
)
p17 = (
    '<section class="sec" style="--h:70"><div class="sec-head"><div class="num">Phase 17</div>'
    '<h2 id="phase-p17-leadership-and-getting-hired">Leadership and Getting Hired</h2>'
    '<p class="tagline">Leading architecture work, and turning the portfolio into a job</p>'
    '<div class="chips"><span class="chip k">7 topics</span><span class="chip">Requires: P16</span></div></div>'
    "<p>The last phase rounds out leadership — influence, running governance and consulting — and turns seventeen phases of work into a portfolio, interview stories and practised performances for the formats UK employers use. "
    "It also positions the learner for the target market: public sector, health and utilities, Azure-first, with integration and sovereign AI as the edge. "
    "Read P16-T14 on eligibility and clearance early, before the first applications.</p>\n\n"
    '<h3 id="p17-1-leadership">P17.1 Leadership</h3>\n'
    + Q[7] + Q[8] + Q[10]
    + '<h3 id="p17-2-getting-hired">P17.2 Getting hired</h3>\n'
    + Q[11] + Q[12] + Q[13] + Q[14]
    + '<h3 id="p17-practice">P17 practice</h3>\n'
    "<p><strong>Questionbank &amp; Drill Pack.</strong> A question bank for every topic above, plus drill sets on: mixed spaced-repetition sets across all phases; interview-question rapid-fire.</p>\n"
    "<p><strong>Guided labs</strong> <em>(the manual rep)</em></p><ol>"
    "<li>Record a ten-minute portfolio walk-through and review it against the rubric.</li>"
    "<li>Run three full mock interview loops: competency, system design and presentation.</li></ol>\n"
    "<p><strong>Unguided tickets</strong></p><ul>"
    "<li><strong>RVW-1701 — Final design authority.</strong> Present the complete portfolio to a mock design authority and act on its conditions.</li></ul>\n"
    "<p><strong>Broken Artefact Critique.</strong> A peer's or a supplied portfolio piece seeded with presentation and reasoning flaws. 40 minutes.</p>\n"
    "<p><strong>Scenario Interrogation.</strong> Three full mock panel interviews on portfolio pieces, each with different personas.</p>\n"
    "<p><strong>Live Whiteboard.</strong> Three 60-minute system-design interviews drawn from public-sector, health and utility scenarios.</p>\n"
    "<p><strong>GBP FinOps Simulation.</strong> A cost challenge in interview format: defend a design's cost to a finance panel in ten minutes.</p>\n"
    '<blockquote class="exit"><div class="ctitle">Exit verification (half day, pass/fail)</div></blockquote><ul>'
    "<li>A full mock interview loop: competency, a 60-minute system design and a portfolio presentation with panel questions</li>"
    "<li>The critique, scored to the phase threshold</li></ul>"
    "<p><strong>To pass:</strong> Rubric pass in all three interviews, judged against the standard of a mid-to-senior Solution Architect offer, and the critique threshold met.</p>\n"
    "<p><strong>Capstone contribution.</strong> Commit RVW-1701 under <code>17-portfolio/</code>, then finish <code>rvw-architecture</code>: a README that leads to the best work, the decision register, the recordings and the interview stories.</p><hr></section>"
)
t = t[:a16] + p16 + "\n" + p17 + t[b16:]

# ======================================================================= stage 3
ga, gb = bounds("appendix-granularity-review")
g = re.sub(r"<tr><td>P(\d\d)-T(\d\d)</td>", lambda m: f"<tr><td>\x00{m.group(1)}\x01{m.group(2)}</td>", t[ga:gb])
t = t[:ga] + g + t[gb:]
# Hide the new P16/P17 section ids and ticket numbers from the remap (already final).
stats = {}
t = remap(t, lowercase_phase=True, stats=stats)
t = t.replace("\x00", "P").replace("\x01", "-T")
print("remap:", stats)

# ======================================================================= stage 4
a, b = bounds("phase-p11-enterprise-platforms-and-sectors")
block = t[a:b]
t = t[:a] + t[b:]
a12, _ = bounds(re.search(r'<h2 id="(phase-p12[^"]*)"', t).group(1))
t = t[:a12] + block + "\n" + t[a12:]

in_sec("phase-p09-integration-architecture", '<span class="chip">Requires: P11</span>', '<span class="chip">Requires: P08</span>')
in_sec("phase-p11-enterprise-platforms-and-sectors", '<span class="chip">Requires: P08</span>', '<span class="chip">Requires: P10</span>')

# Phases table, rebuilt.
rows = [
    ("198", "P01", "Computing, Networks and the Web", "A · Foundations", "—"),
    ("262", "P02", "Software Engineering for Architects", "A · Foundations", "—"),
    ("36", "P03", "Data Fundamentals", "A · Foundations", "—"),
    ("152", "P04", "Cloud Platforms", "A · Foundations", "AZ-104 Azure Administrator; AWS Certified Solutions Architect – Associate (optional)"),
    ("88", "P05", "The Architect's Craft", "B · Architecture Core", "—"),
    ("340", "P06", "Security and Identity for Architects", "B · Architecture Core", "—"),
    ("212", "P07", "Delivery, Infrastructure as Code and Operations", "B · Architecture Core", "HashiCorp Terraform Associate (optional)"),
    ("18", "P08", "Architecture Patterns and Distributed Systems", "B · Architecture Core", "AZ-305 (completes Azure Solutions Architect Expert)"),
    ("172", "P09", "Integration Architecture", "C · Integration and Enterprise Platforms", "—"),
    ("230", "P10", "Integration Platforms", "C · Integration and Enterprise Platforms", "Salesforce Certified MuleSoft Developer (optional)"),
    ("300", "P11", "Enterprise Platforms and Sectors", "C · Integration and Enterprise Platforms", "—"),
    ("120", "P12", "AI and LLM Foundations for Architects", "D · AI Track", "—"),
    ("12", "P13", "Generative AI Solution Architecture", "D · AI Track", "AI-103 Azure AI Apps and Agents Developer Associate"),
    ("280", "P14", "Agentic AI, Copilots and AI Governance", "D · AI Track", "AB-100 Agentic AI Business Solutions Architect (expert; needs AI-103 first)"),
    ("52", "P15", "Agents Meet the Enterprise", "E · Convergence", "—"),
    ("320", "P16", "Enterprise Architecture and Commercial", "E · Convergence", "TOGAF Enterprise Architecture Foundation; Practitioner (optional)"),
    ("70", "P17", "Leadership and Getting Hired", "E · Convergence", "—"),
]
m = re.search(r'<tr><td><span class="pdot" style="--ph:198"></span>P01</td>.*?<tr><td><span class="pdot" style="--ph:320"></span>P16</td>.*?</tr>', t, re.S)
assert m
t = t[:m.start()] + "\n".join(f'<tr><td><span class="pdot" style="--ph:{h}"></span>{p}</td><td>{n}</td><td>{pt}</td><td>{c}</td></tr>' for h, p, n, pt, c in rows) + t[m.end():]

i = t.index("<p><strong>The order is deliberate.</strong>")
j = t.index("</p>", i) + 4
t = t[:i] + (
    "<p><strong>The order is deliberate.</strong> Part A comes first so that you have built networks, software, data stores and cloud foundations with your own hands, and met the security principles every design rests on, before you are asked to design them. "
    "Part B opens with the architect's method (P05), so that security (P06), delivery (P07) and patterns (P08) are learned as design disciplines with requirements, decisions and reviews already in hand. "
    "Part C teaches integration (P09–P10) before the enterprise platforms and regulated sectors it connects (P11), so each platform is met with its integration already understood. "
    "Integration comes before the AI track because AI solutions consume the APIs, events and identity patterns it teaches. "
    "Part E then joins the two: P15 lets agents act on the enterprise, P16 steps up to enterprise architecture, strategy and the commercial case, and P17 turns the whole portfolio into leadership and a job. "
    "Wherever a phase meets a concept before the topic that teaches it, the syllabus says so (\"at a first pass, ahead of …\") and the topic page introduces it at that depth.</p>") + t[j:]

# Certification table: TOGAF Foundation now sits with Practitioner after P16.
mg = re.search(r"<tr><td><strong>TOGAF Enterprise Architecture Foundation.*?</tr>\n", t)
row = mg.group(0)
t = t[:mg.start()] + t[mg.end():]
mp = re.search(r"<tr><td><strong>TOGAF Enterprise Architecture Practitioner", t)
t = t[:mp.start()] + row + t[mp.start():]
sub1("Certification preparation</strong> (P04, P05, P07, P08, P10, P13, P14, P16)", "Certification preparation</strong> (P04, P07, P08, P10, P13, P14, P16)")
n_after = t.count("After P16")
t = t.replace("After P16", "After P17")
print("After P16 -> After P17:", n_after)

# Capstone table.
mc = re.search(r"<tr><td>P11</td><td>RVW's platform integration surfaces.*?</tr>\n<tr><td>P09</td>.*?</tr>\n<tr><td>P10</td>.*?</tr>\n", t)
assert mc, "capstone rows"
r11, r9, r10 = re.findall(r"<tr>.*?</tr>\n", mc.group(0))
r11 = r11.replace("RVW's platform integration surfaces,", "RVW's platform landscape,")
t = t[:mc.start()] + r9 + r10 + r11 + t[mc.end():]
sub1("<td>P16</td><td>RVW's capability map, a business case for the AI programme, a tender response, the architecture strategy, and the finished portfolio with a recorded design authority presentation and a set of rehearsed interview stories</td></tr>",
     "<td>P16</td><td>RVW's capability map, the architecture strategy, a business case for the next stage of the AI programme and a tender response</td></tr>\n"
     "<tr><td>P17</td><td>The finished portfolio, a recorded design authority presentation and a set of rehearsed interview stories</td></tr>")
sub1("You will not complete sixteen disconnected exercises.", "You will not complete seventeen disconnected exercises.")
sub1("By the end of P16 it is a complete", "By the end of P17 it is a complete")

# Closing section (m8).
sub1("If you have passed all sixteen exit verifications, you can:", "If you have passed all seventeen exit verifications, you can:")
sub1("<td>Reason about compute, networks, software, data, security and delivery well enough to size, challenge and review any design built on them</td>",
     "<td>Reason about compute, networks, software, data and cloud foundations, and the security principles under them, well enough to size, challenge and review any design built on them</td>")
sub1("<tr><td><strong>Architecture</strong></td>",
     "<tr><td><strong>Security and delivery</strong></td><td>Design identity, threat-modelled controls, pipelines, infrastructure as code and service levels for a solution</td></tr>\n<tr><td><strong>Architecture</strong></td>")
sub1("<tr><td><strong>Credentials</strong></td>",
     "<tr><td><strong>Enterprise and commercial</strong></td><td>Build capability maps and an architecture strategy, write five-case business cases, run a procurement and price a bid</td></tr>\n<tr><td><strong>Credentials</strong></td>")
sub1("built across sixteen phases", "built across seventeen phases")

sub1("new IDs link to the topic and follow the reordering of 10 December 2026, recorded in the build log.",
     "new IDs link to the topic and follow the reorderings of 10 and 11 December 2026, recorded in the build log.")

# Topic Index, regenerated.
ia, ib = bounds("appendix-topic-index")
isec = t[ia:ib].replace("Topic Index (P01–P16)", "Topic Index (P01–P17)")
row_by_id = {mm.group(1): mm.group(0) for mm in re.finditer(r'<tr><td><a class="tlink" href="#(p\d\d-t\d\d)">.*?</tr>', isec)}
order = re.findall(r'<p class="topic" id="(p\d\d-t\d\d)">', t)
assert len(order) == 228 == len(set(order)) == len(row_by_id), (len(order), len(row_by_id))
blocks = []
for ph in range(1, 18):
    ids = [x for x in order if x.startswith(f"p{ph:02d}-")]
    assert ids == sorted(ids) and ids, (ph, ids)
    blocks.append(f'<h3 id="phase-p{ph:02d}">Phase P{ph:02d}</h3><div class="tw wide n1"><table><thead><tr><th>ID</th><th>File</th><th>Topic</th><th>Tier</th></tr></thead><tbody>'
                  + "".join(row_by_id[x] for x in ids) + "</tbody></table></div>")
first = isec.index('<h3 id="phase-p01">')
last = isec.rindex("</tbody></table></div>") + len("</tbody></table></div>")
isec = isec[:first] + "\n".join(blocks) + isec[last:]
t = t[:ia] + isec + t[ib:]
t = t.replace("Topic Index (P01–P16)", "Topic Index (P01–P17)")

# Navigation and sub-navigation.
secs = list(re.finditer(r'<section class="sec" style="--h:(\d+)"><div class="sec-head"><div class="num">Phase (\d\d)</div><h2 id="([^"]+)">([^<]+)</h2>', t))
assert [int(x.group(2)) for x in secs] == list(range(1, 18)), [x.group(2) for x in secs]
na = t.index('<a href="#phase-p01')
nb = t.index('<a href="#end-of-the-curriculum-what-you-have-now"')
t = t[:na] + "".join(f'<a href="#{x.group(3)}" data-id="{x.group(3)}" style="--h:{x.group(1)}"><span class="no">{x.group(2)}</span>{x.group(4)}</a>' for x in secs) + t[nb:]
sa = t.index('<script type="application/json" id="subdata">') + len('<script type="application/json" id="subdata">')
sb = t.index("</script>", sa)
old_sub = json.loads(t[sa:sb])
new_sub = {}
for k, v in old_sub.items():
    if re.match(r"phase-p\d\d-", k):
        continue
    if k == "appendix-topic-index":
        v = dict(v)
        v["items"] = [[f"Phase P{p:02d}", f"phase-p{p:02d}"] for p in range(1, 18)]
    new_sub[k] = v
    if k == "content-build-specification":
        for x in secs:
            a, b = bounds(x.group(3))
            h3s = re.findall(r'<h3 id="([^"]+)">(.*?)</h3>', t[a:b])
            new_sub[x.group(3)] = {"h": int(x.group(1)), "label": f"Phase {x.group(2)}", "items": [[re.sub(r"<[^>]+>", "", s), i] for i, s in h3s]}
assert len(new_sub) == len(old_sub) + 1
t = t[:sa] + json.dumps(new_sub, ensure_ascii=False) + t[sb:]

# Hero.
c = t[t.index('<div class="content">'):t.index('<div class="foot">')]
words = len(_html.unescape(re.sub(r"<[^>]+>", " ", c)).split())
sub1("Version 0.5 (draft) · 10 December 2026 · Phases P01–P16", "Version 0.6 (draft) · 11 December 2026 · Phases P01–P17")
t = re.sub(r'<span class="pill"><b>[\d,]+</b> words</span>', f'<span class="pill"><b>{words:,}</b> words</span>', t, count=1)
sub1('<span class="pill"><b>16</b> phases</span>', '<span class="pill"><b>17</b> phases</span>')
sub1('<span class="pill">Version <b>0.5</b> draft</span><span class="pill">Updated <b>10 December 2026</b></span>',
     '<span class="pill">Version <b>0.6</b> draft</span><span class="pill">Updated <b>11 December 2026</b></span>')
nfoot = t.count("Draft 0.5")
t = t.replace("Draft 0.5", "Draft 0.6")
print("footer Draft 0.5 -> 0.6:", nfoot, "| words:", words)

open(DST, "w", encoding="utf-8").write(t)
print("done; topics", len(order))
