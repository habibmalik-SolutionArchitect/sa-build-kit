"""Apply the P02-T03 register rows to volatile_facts.html. Each replacement must match once."""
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

# Existing rows: Python and Docker gain P02-T03 (capture c01 ran in python:3.15-slim on Engine 29.10.1)
rep('P01-T12; P01-T14; P01-T15; P02-T01</td><td>15 Dec 2026</td><td><a href="https://www.python.org/downloads/">',
    'P01-T12; P01-T14; P01-T15; P02-T01; P02-T03</td><td>15 Dec 2026</td><td><a href="https://www.python.org/downloads/">')
rep("P02-T01's and P02-T02's on 29.10.1 (15 Dec 2026)</td><td>Set-up; P01-T01; P01-T02; P01-T04; P01-T05; P01-T06; P01-T07; P01-T08; P01-T09; P01-T10; P01-T11; P01-T12; P01-T13; P01-T14; P01-T15; P02-T01; P02-T02</td>",
    "P02-T01's, P02-T02's and P02-T03's on 29.10.1 (15 Dec 2026)</td><td>Set-up; P01-T01; P01-T02; P01-T04; P01-T05; P01-T06; P01-T07; P01-T08; P01-T09; P01-T10; P01-T11; P01-T12; P01-T13; P01-T14; P01-T15; P02-T01; P02-T02; P02-T03</td>")

# New rows, Products and specifications (after GitHub branch protection)
new = row('Scrum Guide version',
          'The November 2020 Scrum Guide (Schwaber and Sutherland) is still the current official version. Team typically 10 or fewer; Sprints one month or less; timeboxes for a one-month Sprint: Sprint Planning 8 h, Daily Scrum 15 min, Sprint Review 4 h, Retrospective 3 h; commitments: Product Goal, Sprint Goal, Definition of Done. Community calls for a new version were being published in autumn 2026; none announced',
          'P02-T03', '15 Dec 2026',
          '<a href="https://scrumguides.org/scrum-guide.html">scrumguides.org: The 2020 Scrum Guide</a>',
          'Verified; recheck for a new version') + \
      row('Kanban Guide version',
          'The Kanban Guide (May 2025, Coleman and Vacanti; replaced the December 2020 edition). Three practices: defining and visualising the workflow, actively managing items, improving the workflow. Four flow measures: WIP, throughput, work item age, cycle time. A definition of workflow includes a service level expectation from historical cycle time. A community fork, the Open Guide to Kanban (v2025.7), also exists',
          'P02-T03', '15 Dec 2026',
          '<a href="https://kanbanguides.org/the-kanban-guide">kanbanguides.org: The Kanban Guide</a>',
          'Verified') + \
      row('SAFe versions and terms',
          'Scaled Agile no longer numbers releases; the last numbered version, SAFe 6.0, was released in March 2023. AI-Native SAFe released 23 June 2026 alongside the existing model, now Core SAFe (it "does not replace Core SAFe"); courseware dated by release, e.g. 2026.03. Agile Release Train typically 50–125 people; Planning Interval (PI, formerly Program Increment) typically 8–12 weeks; PI Planning typically two days',
          'P02-T03', '15 Dec 2026',
          '<a href="https://framework.scaledagile.com/blog/ai-native-safe-is-the-operating-model-for-the-ai-native-organization">Scaled Agile: AI-Native SAFe release</a>; <a href="https://scaledagileframework.com/PI-planning">SAFe: PI Planning</a>; <a href="https://support.scaledagile.com/en/articles/13835685-ai-empowered-safe-agilist-release-faqs">Scaled Agile: release FAQs</a>',
          'Verified; recheck (AI-Native SAFe in early access)')
after_row('GitHub branch protection (observed)', new)

# New row, Law, regulation and public-sector standards (after AI Playbook for the UK Government)
after_row('AI Playbook for the UK Government', row('GOV.UK Service Standard and service phases',
          '14-point Service Standard in force (points 7 agile ways of working, 9 secure service protecting privacy, 11 tools and technology, 12 open source code, 13 open standards and common components, 14 reliable service, among others). Phases: discovery, alpha, beta (private, public), live, then retirement; assessments at the end of alpha, before public beta and before live, often a condition of spend approval. 14 July 2026: GDS announced it will rework the standard into a "living system" for the whole lifecycle; early stage, no date given',
          'P02-T03', '15 Dec 2026',
          '<a href="https://www.gov.uk/service-manual/service-standard">GOV.UK: Service Standard</a>; <a href="https://www.gov.uk/service-manual/phases/live">GOV.UK Service Manual: phases</a>; <a href="https://www.civilserviceworld.com/news/article/gds-to-reinvent-service-standard-in-shift-from-a-static-assessment-to-living-system">Civil Service World, 14 Jul 2026</a>',
          'Verified; recheck for the reworked standard'))

rep('<span class="pill"><b>181</b> facts verified</span>', '<span class="pill"><b>185</b> facts verified</span>')
open(P, 'w', encoding='utf-8').write(s)
print('ok')
