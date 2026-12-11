# UK Architect Market Audit — December 2026

Audit date: 10 December 2026. This version replaces the two earlier drafts from the same day. It's built on a coded sample of 203 full adverts, against the 24 in the previous draft.

**Note on topic IDs:** the IDs in this report are those of Draft 0.5 as first issued. The syllabus was then reordered twice: on 10 December 2026 (Craft became P05, Security P06, Delivery P07; several topics moved between phases) and on 11 December 2026 as Draft 0.6 (integration became P09–P10 and enterprise platforms and sectors P11; enterprise architecture and the commercial topics became P16, and leadership and getting hired P17). The report is left as written; the build log entries "Spec change: syllabus reordered for coherent learning" and "Spec change: review fixes and second reorder (Draft 0.6)" give the mappings. For example, P05-T03 is now P06-T02, P09-T17 is now P11-T06, and P16-T03 is still P16-T03 (Architecture strategy).

**Purpose:** test the curriculum's specialism choices, and the route from Solution Architect to Enterprise Architect to Head of Architecture, against current UK demand.

**Learner profile:** 15 years in infrastructure (3 as lead, 2 on on-prem platforms), 2 years of client-facing integration design, SC-eligible, working outside London or remotely, aiming to contract with little ongoing study, income needed within 18+ months.

## 1. Questions

1. Which architect specialisms are in demand, especially outside London and remotely?
2. What does each specialism's advert ask for (skills, certifications, clearance, sector)?
3. How are demand, rates and key skills trending?
4. Which route leads to Enterprise Architect and Head of Architecture?
5. What would prove the current plan wrong?

## 2. Method and sample

| Source | What was collected | Sample | Reliability |
|---|---|---|---|
| **CWJobs, full adverts (main sample)** | Every live UK contract architect advert and the first 112 permanent ones, each read in full and coded on 13 fields: specialism, seniority, IR35, day rate, salary, clearance, sector, location, 24 skill areas, 9 certifications | 300 pages read. **191 unique IT architect adverts** after removing duplicates and non-IT titles (aircraft, chip design, systems engineering, test roles): **105 contract, 86 permanent** | Medium–high. One board, but a near-census of its contract adverts on the day |
| LinkedIn, full adverts | 12 adverts from an "architect" search | 12 | Low. LinkedIn personalised the results to your profile: 7 of 12 were integration roles. Kept separate as a cross-check |
| Civil Service Jobs | Every live IT architect vacancy: title, department, salary | 23 | Medium for central government; permanent only |
| NHS Jobs | Architect vacancies | 4 | Context only |
| ITJobsWatch | Advert counts and share of all IT adverts for 14 architect titles; three-year trends for 24 skills; top skills for 9 titles | Thousands of adverts per title, 6 months to 10 Dec 2026, against the same periods in 2025 and 2024 | High for direction and relative size |
| ContractorUK | Live Solutions Architect rates and IR35 split | 21–24 listings | Low; cross-check only |
| Leading indicators | Government framework notices, public-sector procurement trackers, Microsoft certification changes, the Cyber Security and Resilience Bill | Primary notices and trackers | Medium |

**How adverts were coded.** Each advert's full text was matched against keyword lists, for example "integration" = integration, APIs or middleware; "security" = zero trust, threat modelling, IAM, NCSC, ISO 27001, secure by design, security architecture or cyber. Shares are given with a 95% margin of error. Adverts listed as permanent but quoting a day rate or IR35 status were moved to contract.

**Limits.**
- Keyword coding catches mentions, not how central a skill is to the role.
- Sector tags are noisy; finance is over-tagged.
- CWJobs is one board. Its contract adverts overlap heavily with ContractorUK, which is run by recruiters from the same agencies.
- Indeed's contract filter returns mostly fixed-term roles and shows no counts.
- Advert counts measure demand, not hires. Rates are asking prices.

## 3. Findings

### 3.1 Which specialisms are in demand

**By job title, across the whole UK market (ITJobsWatch, share of all IT adverts, 6 months to 10 Dec 2026, same period 2025 in brackets):**

| Title | Contract share | Contract adverts | Contract median rate | Permanent share | Permanent median salary (UK / outside London) |
|---|---|---|---|---|---|
| Solutions Architect | 3.44% (2.63%) | 1,926 | £625 | 1.80% (1.36%) | £90,000 / £80,000 |
| Data Architect | 1.59% (0.89%) | 890 | £638 | 0.83% (0.56%) | £90,000 / £80,000 |
| Technical Architect | 1.27% (0.95%) | 712 | £620 | 0.78% (0.37%) | £81,267 / £80,000 |
| Security Architect | 1.11% (0.98%) | 624 | £600 | 0.71% (0.34%) | £85,000 / £80,000 |
| Enterprise Architect | 0.85% (0.69%) | 475 | £675 | 0.45% (0.37%) | £90,000 / £88,056 |
| Cloud Architect | 0.71% (0.45%) | 397 | £625 | 0.25% (0.27%) | £94,999 / £87,500 |
| AI Architect | 0.43% (0.22%) | 242 | £650 | 0.29% (0.043%) | £100,000 / £90,000 |
| Integration Architect | 0.33% (0.26%) | 187 | £600 | 0.084% (0.075%) | £95,000 / £80,000 |
| Head of Architecture | 0.041% (0.016%) | 23 | £875 | 0.087% (0.071%) | £120,000 / £100,000 |

ITJobsWatch's raw counts roughly doubled because its own sample doubled, so compare shares, not counts.

**By title, in the coded sample (CWJobs contract adverts):**

| Title group | All contract (n=105) | Outside London or remote (n=53) |
|---|---|---|
| Generic Solution / Technical Architect | 35% | 44% |
| Data | 17% | 8% |
| Security | 15% | 19% |
| Cloud and infrastructure | 11% | 11% |
| Enterprise applications (SAP, Salesforce, ServiceNow and similar) | 9% | 2% |
| Enterprise Architect | 5% | 9% |
| AI | 4% | 2% |
| Integration | 3% | 4% |

**Conclusion (high confidence):**
- Most contract work is advertised under generic Solution or Technical Architect titles.
- Data and Security are the two largest specialist titles. Outside London, Security is larger.
- AI and Integration are small as titles.

### 3.2 What the adverts ask for

Share of coded adverts mentioning each area, with 95% margins:

| Area | Contract (n=105) | Contract, outside London or remote (n=53) | Permanent (n=86) |
|---|---|---|---|
| Stakeholder management | 77% ±8 | 79% ±11 | 77% ±9 |
| **Integration** (APIs, middleware) | **55% ±10** | **57% ±13** | **64% ±10** |
| Data architecture | 38% ±9 | 26% ±12 | 30% ±10 |
| Migration and modernisation | 38% ±9 | 42% ±13 | 33% ±10 |
| Azure | 38% ±9 | 36% ±13 | 45% ±11 |
| AWS | 37% ±9 | 34% ±13 | 44% ±10 |
| Solution design documents (HLD/LLD) | 37% ±9 | 42% ±13 | 43% ±10 |
| **Security** | **34% ±9** | **42% ±13** | **22% ±9** |
| Roadmaps | 25% ±8 | 26% ±12 | 36% ±10 |
| Design authority and governance | 25% ±8 | 28% ±12 | 24% ±9 |
| Enterprise architecture | 23% ±8 | 26% ±12 | 26% ±9 |
| Infrastructure as code | 23% ±8 | 13% ±9 | 15% ±8 |
| Leading or mentoring others | 22% ±8 | 19% ±11 | 38% ±10 |
| TOGAF | 19% ±8 | 32% ±13 | 21% ±9 |
| ERP or CRM | 19% ±8 | 17% ±10 | 29% ±10 |
| Event-driven and messaging | 16% ±7 | 21% ±11 | 17% ±8 |
| **AI** | **16% ±7** | **13% ±9** | **38% ±10** |
| Coding languages | 13% ±7 | 11% ±9 | 15% ±8 |
| Presales or bids | 8% ±5 | 9% ±8 | 8% ±6 |
| API management products | 5% ±4 | 9% ±8 | 7% ±5 |
| iPaaS products (MuleSoft, Boomi, Logic Apps) | 2% ±3 | 4% ±5 | 9% ±6 |

**Conclusions:**
- **Integration is the most common technical requirement**, in over half of all architect adverts. It's asked for as a design capability. Specific products (API management, MuleSoft, Boomi) are rarely named. (High confidence.)
- **In your target market (contract, outside London or remote), security is asked for more than data**: 42% against 26%. Across all contracts the two are level (34% against 38%, within the margin of error). (Medium confidence.)
- **AI is a permanent-market skill.** It appears in 38% of permanent adverts but only 16% of contracts. (High confidence.)
- **Coding is rarely required** (13%). Infrastructure as code clusters in cloud adverts: 44% of them. (High confidence.)

### 3.3 Clearance, IR35, rates and certifications

| Measure | Contract | Contract outside London or remote | Permanent |
|---|---|---|---|
| Clearance required | **48%** (SC 39%, DV 9%) | **51%** (SC 40%, DV 11%) | 19% |
| Outside IR35, of adverts stating a status | 31% (15 of 48) | 27% (7 of 26) | – |
| Median day rate | £650 (n=45; middle half £600–£710) | £638 (n=20) | – |
| Median salary | – | – | £85,000 (n=35; middle half £70,000–£100,000) |
| CISSP named | 10% | 13% | 2% |
| TOGAF certification named | 1% | 2% | 3% |
| AZ-305 / Azure Solutions Architect Expert named | 1% | 0% | 2% |
| AWS certification named | 0% | 0% | 3% |

**Conclusions:**
- **Clearance matters far more than certifications for contracts.** Half of all contract adverts require it.
- **Certifications are rarely named.** TOGAF knowledge appears in 20% of adverts and 69% of Enterprise Architect adverts, but the TOGAF certificate in only 2%.
- **Outside IR35 is about one contract in three or fewer.**
- **The day rate is about £650 whatever the specialism.** This matches ITJobsWatch (£625) and ContractorUK (£613).

### 3.4 What each specialism's adverts ask for (coded sample)

| Title group | n | Integration | Security | Data | AI | Infrastructure as code | Roadmaps | Enterprise architecture | TOGAF | ERP/CRM | Leading others |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Generic Solution Architect | 58 | 55% | 21% | 22% | 26% | 16% | 31% | 21% | 26% | 22% | 19% |
| Data | 28 | 61% | 18% | 100% | 18% | 18% | 14% | 18% | 4% | 18% | 14% |
| Cloud and infrastructure | 25 | 48% | 32% | 24% | 24% | 44% | 36% | 16% | 32% | 12% | 36% |
| Security | 20 | 45% | 95% | 10% | 5% | 10% | 10% | 15% | 15% | 5% | 15% |
| Enterprise applications | 18 | 89% | 6% | 39% | 33% | 11% | 33% | 28% | 0% | 89% | 67% |
| Enterprise Architect | 13 | 92% | 15% | 23% | 31% | 8% | 85% | 77% | 69% | 15% | 23% |
| AI | 11 | 45% | 36% | 36% | 100% | 18% | 27% | 27% | 0% | 0% | 64% |

Read the smaller groups as indicative (±20–28 points).

**Conclusions:**
- **Integration appears in nearly every Enterprise Architect (92%) and enterprise-applications (89%) advert.** That makes integration the natural bridge to both.
- **Enterprise Architect adverts are about roadmaps (85%), enterprise architecture (77%), TOGAF (69%) and migration (62%).**

### 3.5 Trends in key skills (ITJobsWatch, contract share; same periods in 2024 → 2025 → 2026)

| Skill | 2024 | 2025 | 2026 | Direction |
|---|---|---|---|---|
| Integration patterns | 0.21% | 1.05% | 1.90% | ×9 in two years |
| Event-driven architecture | 0.32% | 0.68% | 1.73% | ×5 |
| API management | 0.43% | 0.66% | 0.55% | Flat |
| MuleSoft | 0.23% | 0.48% | 0.44% | Flat |
| Kafka | 2.13% | 2.43% | 2.07% | Flat |
| Data modelling | 3.75% | 4.67% | 5.30% | Rising |
| Data governance | 1.91% | 3.05% | 3.57% | Rising |
| Data architecture | 1.16% | 1.43% | 1.99% | Rising |
| Generative AI | 0.56% | 1.53% | 2.76% | ×5 |
| Retrieval-augmented generation | 0.11% | 0.57% | 1.16% | ×10 |
| Model Context Protocol | – | 0.19% | 0.40% | New, doubling |
| Security architecture | 0.78% | 0.88% | 1.56% | Rising |
| Zero trust | 0.32% | 0.81% | 1.18% | Rising |
| Threat modelling | 0.38% | 0.77% | 0.72% | Flat |
| CISSP | 1.09% | 1.45% | 1.14% | Flat/falling |
| Enterprise architecture | 0.73% | 1.45% | 2.37% | ×3 |
| Roadmaps | 4.50% | 5.28% | 6.83% | Rising |
| TOGAF | 0.86% | 1.19% | 1.12% | Flat |
| Azure | 15.13% | 15.61% | 14.90% | Flat, very large |
| Terraform | 4.61% | 5.97% | 5.46% | Flat |
| SC cleared | 12.92% | 16.21% | 17.84% | Rising |

Permanent shares for most skills fell over the same period. That probably reflects a broader mix of roles in ITJobsWatch's growing permanent sample, so contract trends are the better guide.

**Conclusions:**
- **Integration design (patterns, event-driven) is the fastest-growing area relevant to you.** Integration products are flat. That supports learning the patterns deeply and the products lightly.
- **Data governance and modelling, security architecture, zero trust, enterprise architecture and roadmaps are all rising.**
- **SC clearance is rising** as a share of all contract adverts.

### 3.6 Central government (Civil Service Jobs, 23 vacancies)

- **By title group:** Security Architect 8, Technical Architect 6, Data Architect 3, Solution Architect 3, Enterprise Architect 1, Salesforce 1, Principal Architect 1.
- **Salaries:** £44,000–£103,000.
- **Locations:** almost all outside London or open to it (Sheffield, Manchester, Leeds, Newcastle, Birmingham, Cardiff, Glasgow, Bristol).
- **What this shows:** security is the largest architect need in central government. Permanent civil-service pay sits well below private-market medians.

### 3.7 Leading indicators

- **Digital Outcomes and Specialists 7 (DOS 7)**, the main government route to buy digital teams and specialists, went live in 2026. It replaced Digital Outcomes 6 and Digital Specialists and Programmes, with an estimated value of £12 billion. Call-offs such as SC-cleared Digital and Data roles flow through it, so public-sector contracts keep coming through suppliers on this framework.
- **Public-sector procurement:** 976 digital and technology tender notices and 898 early market-engagement notices were published in the first half of 2026. 2026 was a record year for public-sector AI procurement.
- **The Cyber Security and Resilience Bill** is expected to receive Royal Assent in early 2027, followed by secondary legislation. That points to rising security and resilience work in essential services, including utilities.
- **Microsoft certifications:** the Power Platform and Dynamics Solution Architect Expert certifications retired in June 2026. AB-100 (Agentic AI Business Solutions Architect) is now positioned as the flagship expert certification. AZ-500 was replaced by SC-500. SC-100 has no retirement date. Microsoft is moving its architect credentials towards AI.
- **Contractor demand:** REC data showed UK IT contractor demand growing in July–September 2026, at its strongest since 2023.

## 4. Testing the current plan

| Claim | Verdict | Evidence | Confidence |
|---|---|---|---|
| Integration as the core | **Strongly supported** | Most common technical requirement (55–64%); fastest-growing skill area; in 92% of Enterprise Architect adverts | High |
| Integration as a job title to target | **Rejected** | 3% of coded contract titles; 0.33% of the market | High |
| Learn integration products deeply (MuleSoft) | **Rejected** | iPaaS products named in 2–9%; MuleSoft share flat | High |
| AI as a governance-level add-on, not the core | **Supported for contracting** | 16% of contract adverts against 38% of permanent; RAG and GenAI growing fast from a small base | High |
| Security and data as joint second specialisms | **Supported; security leads in your locations** | Outside London or remote: security 42%, data 26%; all contracts: level; central government: security largest | Medium |
| Cloud Architect as a low-upkeep title | **Rejected** | 44% of cloud adverts ask for infrastructure as code | Medium–high |
| SC clearance as a priority | **Strongly supported** | 48–51% of contract adverts; rising trend | High |
| Certifications as a priority | **Weakened** | Named in 0–13% of adverts; TOGAF certificate 2% | High |
| Outside-IR35 contracting | **A minority** | 27–31% of adverts that state a status | Medium |
| Head of Architecture as a contract role | **Rare** | 23 contract against 107 permanent adverts in six months | High |

## 5. Recommendation

**Positioning:** a Solution Architect with deep integration design skills, backed by security and data architecture at design level. Azure-literate and SC-cleared, aimed at public-sector, NHS and utilities programmes outside London or remote. Apply under generic Solution and Technical Architect titles.

**Your sector rules shrink the reachable market.** The curriculum's sector rules (S15) exclude defence and conventional interest-based banking, lending and insurance. In the coded sample, finance was tagged in 36% of adverts and defence in 8%. Both tags are noisy and finance is over-tagged, so treat these as upper bounds. Even so, a meaningful share of the market is outside your rules, and much DV-cleared work is defence. Two consequences:
- Public sector, health and utilities matter even more, because they are the largest permitted pools.
- Security-titled roles are less attractive than the raw numbers suggest, because many of them are in defence. Security at design level inside generic Solution Architect roles is unaffected.

These shares are measured on all adverts, not just permitted sectors. Re-cut the coded data by sector at the March re-audit.

**Priorities, in order of payoff:**
1. **SC clearance**, through your first public-sector contract. Half of contract adverts require it.
2. **Integration design** (patterns, events, API design and governance) at depth. Learn products lightly.
3. **Security architecture at design level.** It's asked for most in your target market.
4. **Data architecture at design level** (modelling, governance, quality). It's rising and on the route to Enterprise Architect.
5. **The architect's craft:** solution design documents, design authority, roadmaps, migration. These appear in 25–42% of adverts and dominate Enterprise Architect ones.
6. **AI** for governance and integration of AI, not building it.
7. **Certifications last.** AZ-104 and AZ-305 are still worth having for Azure credibility, but adverts rarely name them.

**Route upwards:** Solution Architect contracts → Lead Solution Architect, taking on design authority and roadmaps → Enterprise Architect contracts (£675 median) → Head of Architecture, most likely permanent or interim.

## 6. Curriculum changes re-derived from this evidence

| # | Change | Evidence |
|---|---|---|
| 1 | P13-T02 Retrieval design: Full → Working | AI in 16% of contract adverts; low-upkeep goal |
| 2 | P13-T14 LLMOps and evaluation in production: Full → Working | As above |
| 3 | P14-T06 Agent evaluation and observability: Full → Working | As above |
| 4 | Keep P13-T01 RAG architecture at Full | RAG share ×10 in two years; you'll be asked to design and govern it |
| 5 | P03-T01 Data modelling: Working → Full | Data modelling rising (3.75% → 5.30%); 38% of contracts mention data architecture |
| 6 | P03-T07 Master data, reference data and data quality: Working → Full | On the data-governance trend |
| 7 | P03-T08 Data governance and classification: Working → Full | Data governance rising (1.91% → 3.57%) |
| 8 | New P03 topic: analytical data modelling (dimensional and semantic models), Working | Data and BI architect adverts |
| 9 | New P03 topic: data platform architecture (lakehouse, data products, data mesh), Working | Data platform and Fabric architect adverts |
| 10 | P05-T03 Entra ID architecture: Working → Full | Security in 42% of contract adverts outside London |
| 11 | P05-T05 Threat modelling: Working → Full | As above |
| 12 | P05-T10 UK security frameworks: Working → Full; add the Cyber Security and Resilience Bill and risk acceptance to its scope | Bill expected early 2027; security architecture rising |
| 13 | P05-T09 Security monitoring and response: Awareness → Working | Security design authorities ask what logs a design emits |
| 14 | P04-T21 Migration strategies: Working → Full | Migration in 38–42% of contract adverts and 62% of Enterprise Architect adverts |
| 15 | New P09 topic: ERP and CRM transformation (process mapping, fit-gap, data migration), Working | ERP/CRM in 19–29% of adverts; enterprise-applications adverts 89% integration |
| 16 | P16-T03 Architecture strategy: Working → Full | Roadmaps rising (4.50% → 6.83%); 85% of Enterprise Architect adverts |
| 17 | P16-T08 Eligibility and clearance: Awareness → Working, studied before the first applications | Clearance in 48% of contract adverts |
| 18 | TOGAF Practitioner: **stays optional** (reversing my earlier advice to make it required) | TOGAF knowledge in 69% of Enterprise Architect adverts, but the certificate named in only 2% of all adverts. The P07 TOGAF content already covers the knowledge |
| 19 | MuleSoft Developer: required → optional | iPaaS products named in 2–9% of adverts; MuleSoft share flat |
| 20 | Rewrite the target profile and P16-T07 Market positioning to match section 5 | This audit |
| 21 | Add a specialism coverage table to the Coverage Matrix | Section 3.1 |

## 7. Next re-audit

Repeat in March 2027 using the same coding script, so results are comparable. Read pages one at a time with pauses. Compare ITJobsWatch shares, not counts. Check whether the Cyber Security and Resilience Bill has passed, and whether contract AI demand has caught up with permanent demand.

## Appendix: coded data

The raw coded adverts are saved alongside this report as `claude/market_audit_2026-12_coded_adverts.txt` (one line per advert: source, type, title, specialism, seniority, IR35, day rate, salary, clearance, sectors, location, skills, certifications, text length).
