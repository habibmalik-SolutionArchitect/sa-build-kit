# Independent review of P02-T01 to T05 (build plan §8 step 4)

15 December 2026. Repository `sa-build-kit` at `d8efa42` ("P02-T05: question bank (174 questions)"); the project's `build_log.md` was byte-identical to the repository copy.

**How it was run.** Six fresh general-purpose agents, not forks: one per topic (page and bank), and one cross-file (S16-style) check across the five. All six worked read-only from one shared brief. Their full reports are appended below, unedited. Every critical finding and a sample of the majors were then re-checked in this session before being accepted: by re-running Git, Python, PyYAML and Node, by searching the pages' text, or against the primary source (Oracle's licensing FAQ, the syllabus, `rvw_data_model.md`).

**Not run by reviewers:** the four T01 lab images were not rebuilt (the truststore file is not committed), and the T01 page was not rebuilt from its builder. The T02 lab was re-run on host Git 2.43, not 2.53 (Docker Hub pull rate limit), so the claim that 2.53 and 2.56 behave the same is unverified. The T02 filter-repo capture was not re-run. T03's capture was re-run on host Python, not in the container. The T05 reviewers had no Excel to hand, so the Excel display claim rests on Microsoft's documentation. Everything else was re-run: T04 and T05 in `python:3.15-slim` and `node:26-slim`, and every bank's keyboard run at 1440 px, at 390 px and with storage blocked.

## Totals

| Scope | Critical | Major | Minor |
|---|---|---|---|
| P02-T01 | 1 | 7 | 13 |
| P02-T02 | 3 | 7 | 16 |
| P02-T03 | 1 (→ major, see below) | 5 | 10 |
| P02-T04 | 3 | 8 | 10 |
| P02-T05 | 3 (C1+C2 one fix) | 6 | 15 |
| Cross-file | 0 | 10 | 17 |
| **Raw total** | **11** | **43** | **81** |

About ten cross-file findings duplicate topic findings (marked ⇄ below), so the distinct total is about 125.

**What holds up.** Every capture on all five pages matches its file byte for byte, and all five pages rebuild byte for byte from `labs/`. Every hash, price and calculation reproduces (T03's Little's law, T02's commit hashes, T01's Container Apps rates). Every Applied answer in every bank re-solves correctly. The A–D spreads, option lengths and anchors meet S8. Every link resolves, apart from the expected P02-T06 one. Word counts are all within the Working tier (4,299–5,213). Versions and dates are current: Java 25 and 27, .NET 10 and 11, Node.js 26, Python 3.15.3, Git 2.56.1, the Scrum Guide 2020, Cyber Essentials v3.3.

**What does not.** The failures cluster in three places:
1. Technical claims stated more strongly than the evidence supports, or simply wrong: the Oracle licence, the reflog window, `check-ignore`, YAML case, JavaScript integers, the float tail and uv's linking.
2. Lessons repeated within a page, across T01–T05, and against P01. Section 4 of the build plan forbids this explicitly.
3. RVW storyline facts that drift from `rvw_data_model.md`: hard daily-use limits, "held for review", an integer `reading_id`, `read_on`, and replacement counts.

## Critical: verified in this session

| ID | Where | Problem | Checked by |
|---|---|---|---|
| T01-C1 | §01, §05, §07 anti-pattern "Licence by default", §09, bank Q26, Q111 | The page says Oracle JDK needs a paid subscription for commercial use. That is false for Oracle JDK 25, which is under the No-Fee Terms and Conditions licence (NFTC) for commercial and production use until September 2028. A subscription applies only to old update lines (8, 11, 17.0.13+, 21 from October 2026). The £120,923 example is therefore wrong as stated. There is no register row for the licence terms. | Oracle Java SE Licensing FAQ and the JDK 25 downloads page |
| T02-C1 | §06 reset/reflog, bank Q46, register | "Kept for 90 days by default" is wrong for a commit lost to a reset, which is unreachable: `gc.reflogExpireUnreachable` defaults to 30 days. The 90 days applies to reachable entries. | git-scm config docs |
| T02-C2 | Failure card "tracked `.env`", bank Q110 | `git check-ignore -v .env` prints nothing (exit 1) once the file is tracked. You need `--no-index`. The capture itself is fine, because it runs before the file is tracked. | Re-run: rc=1, no output; with `--no-index` it prints the rule |
| T02-C3 | Failure card on a fix dropped in conflict resolution | Both "how to confirm" commands come back empty when the merge kept one side. `git log --full-history -p -- f` or `git show --remerge-diff` finds it. | Re-run: `show` 0 lines, `log -p` 0, `--full-history` 1 |
| T04-C1 | §04 bill example | The page says floats give "27.744300000000003". Direct evaluation prints `27.7443`, and summing day by day gives `27.744300000000013`. Use a real demonstration instead (the reviewer suggests `round(1.005, 2)` → `1.0`). | Re-run |
| T04-C2 | c06 marker 3, bank Q113 | Credits uv's warm-cache speed to linking. The lab set `UV_LINK_MODE=copy`, and the cache and project are on different file systems, so the files were copied. Fast because nothing was downloaded or unpacked again. | README build environment; reviewer's link-count test |
| T04-C3 | §01 "Start the lab", c05 | The printed `docker run` does not put `$HOME/.local/bin` on PATH, so `pip install --user uv && uv --version` gives "command not found" (exit 127). The build had that PATH set (README) and the page doesn't say so. Every uv step fails for a learner. | README; reviewer re-ran the exact command |
| T05-C1/C2 | c02 caption; misconception 1 | "MAX_SAFE_INTEGER … the largest whole number JavaScript can hold exactly" and "JavaScript rounds anything above 2^53" are both false. It is the largest N such that *every* integer up to N is exact; above it only some are. One fix covers both. | Node: `2**53+2` and `2**60` print exactly |
| T05-C3 | Failure card, register, bank Q37/Q50 | "yes, no, on, off, y and n, in any case": PyYAML leaves `y`, `n`, `Y`, `N`, `yEs` and `nO` as strings. Only lower, Title and UPPER spellings of yes/no/on/off (and true/false) are booleans. | PyYAML 6.0.3 re-run |

**Severity adjusted.** T03-C1 ("waterfall" was not Royce's word; earliest known use Bell and Thayer, 1976) is correct but is an attribution, not an operative fact. Treat it as major.

## Majors: grouped by what fixes them

**A. Repeated lessons (build plan §4 rule).** Rewrite on a new cause or cut:
- T01 `f-cold` repeats P01-T04's scale-from-zero scenario, including the £12.13 (T01-M1 ⇄ X-M1).
- T01's utilities scenario repeats P01-T01's "bigger VMs, no faster" lesson (X-M2).
- "Type hints are not checked at run time" is taught three times: T01 misconception, T04 misconception, T04 anti-pattern (X-M3, T04-M3/M4).
- T04's money misconception restates `f-float` (X-M4 ⇄ T04-M3).
- T04's insurance scenario repeats T01's unsupported-runtime audit (X-M7 ⇄ T04-M4).
- T05's Excel-resave lesson appears three times on the page (X-M5 ⇄ T05-M5).
- T05 misconception 1 restates `f-precision` (X-M6). Fixing T05-C1/C2 is a good moment to replace it.
- T03 misconception 2 restates the velocity card (T03-M5).

**B. RVW storyline against `rvw_data_model.md`.** Decide one source of truth and align:
- T02 uses hard `MAX_DAILY_LITRES` limits (40,000 / 50,000 / 75,000) and an "API reports m³ … Decimal" comment. The model flags use above 2,000 L/day and never rejects it, and keeps whole litres (T02-M5).
- T03's acceptance criterion "100 times the previous one … held for review" doesn't fit cumulative litres or "flag, don't hold", and has no When (T03-M2).
- T05 shows `reading_id` as an integer, where the model has UUIDv7 (T05-M3 ⇄ X-m3).
- T04 uses `read_on` for `read_at` (X-m5). T04 and T05 give different readings for RV22000001 (X-m4).
- T02 says 37 replacements a month; T03 says about 900 (X-m1).
- T01's decision record and T05 treat the 50,000-account sample as RVW's scale, against 1.9 million customers (T01-m12, X-m2).
- T04's project has no meter-replacement row, so a solution keyed on account rather than serial still passes (T04-M2).

**C. Wrong or overstated facts:**
- T01-M2: Cyber Essentials scope. Bespoke web-app code is out of scope, and the 14 days applies to critical and high fixes only.
- T01-M3: "every lab Dockerfile is multi-stage", but the Python one isn't.
- T01-M4: JIT and GC are blamed for latency without evidence; the logs show class loading.
- T01-M5: pins without hashes are called a lock file, and `pylock.toml` and pip-tools are omitted.
- T02-M1: `git pull` doesn't merge by default on diverged branches; modern Git stops.
- T02-M2: the HEAD reflog doesn't show a push; `git reflog show origin/main` does.
- T03-M1: the Kanban Guide requires WIP control and an SLE, but the page calls the SLE optional.
- T03-M3: threat modelling is P06-T04, not P04 (checked in the syllabus).
- T04-M1: `quantize` defaults to ROUND_HALF_EVEN, which isn't taught, and `usage.py` relies on it.
- T04-M5: `.python-version` is created by `uv init`, not `uv python pin` (the pin failed in the capture). Q107 has a fake `--lock` flag.
- T04-M6: c02 shows `sum()` of ten 0.1 = 1.0 with no comment (compensated summation in 3.12+). A loop still gives 0.9999999999999999.
- T05-M1: Excel's General format shows 8 digits in full; scientific notation starts at 12+. The `4.00123E+07` story needs a 12+ digit identifier or a different mechanism.
- T05-M2: "safe writer quotes anything ambiguous" fails across YAML 1.1 and 1.2 (ruamel writes `NO` unquoted).
- T05-M6: RFC 4180 means CRLF, so "RFC 4180 + LF" contradicts itself. `csv.writer` defaults to CRLF.

**D. Captures and disclosure (S14):**
- T02-M3: the page doesn't disclose the proxy's 403 on branch protection, the test commit that went straight to `main`, or the repair through PR 2, though c13 shows "Remove DEBUG = True pushed straight to main (#2)". Checked: the page mentions the proxy only as a build setting.
- T02-M4: c13 hides the `--amend` that creates `4658e48`.
- T05-M4: the trap scripts, `reading.schema.json` and `readings.xsd` are not on the page, so the learner can't reproduce the captures or do the project's "Prove it" step.

**E. Banks:**
- T01-M6: Q132 has two defensible answers.
- T02-M6: Q20, Q22 and Q38 reuse the page's numbers (S8).
- T02-M7: Q36 tests `UU`, which the page never shows.
- T03-M4: Q83 relies on rounding up, which the page never teaches.
- T04-M7 ⇄ X-M8: Q146 duplicates Q144 and reuses the page's figure, against what the log says.
- T01-M7: the worked decision record measures at 1 CPU but allocates 0.25 vCPU, breaking the page's own rule.

**F. Ownership and register:**
- X-M9: T02 says the secret scanner arrives in P02-T07, but it belongs to P07-T06.
- X-M10 and T04-M8: register "Used in" lists miss P02 topics; the Docker row's date is stale; rows are missing for Ruff, mypy, setuptools, the 3.14 end date, pip attestations and the Oracle licence.

## Build-log claims that no longer hold
- P02-T05 word count: logged 4,305, measured 4,299.
- P02-T01: 15 marker tables logged, 16 now.
- T04: the log says Q146's number differs from the page's; it doesn't.

Each needs a correction entry ("old" → "new"), not an edit.

## Carry-overs (build plan §1)

| Item | State |
|---|---|
| PAGE/KEY fault, P01 banks | Fixed, and logged 6 Dec; the plan still lists it as open, so update the plan |
| P01-T06 `c-plan` anchor | Exists; close it in the plan |
| P01 and P02 critique thresholds in the syllabus | Open |
| Managed-disk price row | Open |
| procps-ng upstream | Open; the register says 4.0.6, but 4.0.7 was released 12 Aug 2026 (reviewer's source) |
| Welsh toolkit priority | Open, not re-checked |
| AWS WAF 2027 fees | Open, not re-checked |
| Plan §5.1 still says `reading_m3` | Stale; the model has `register_litres` |

## Judgement calls for you
1. **T03-C1 severity:** major rather than critical (recommended).
2. **T05 Excel scenario:** change the identifier to 12+ digits (for example a 13-digit EAN barcode, which the retail scenario already has), or keep 8 digits and change the mechanism to leading-zero loss. Recommended: move the `E+` display to the barcode and keep the account-number trap as leading zeros.
3. **T02 GitHub slip:** disclose it on the page as what really happened (recommended, since S14 says to disclose), or re-run the PR captures cleanly with branch protection set by hand in the GitHub UI.
4. **RVW-203 flaw list:** the cross-file reviewer notes that the T02 and T04 review worked examples already use most of RVW-203's planned flaws, and three proposed break-fix scenarios now match page failure cards. Decide before building the phase outputs.
5. **Order of fixes:** do the nine criticals and groups A–B first, since they change bank questions too. Then re-run the bank checks and rebuild the pages from `labs/`.

---

# Appendix: reviewer reports (unedited)


---

## Review: P02-T01 Programs, languages and runtimes

Reviewer: fresh agent, 15 December 2026.

Files reviewed (SHA-256):
- `project/p02/p02-t01-programs-languages-and-runtimes.html`: 8140145b5df41786640f901c50010909b1365391822ef4aeecf7bffe7f5b2cf5
- `project/p02/p02-t01-programs-languages-and-runtimes-questions.html`: 56462beca4f64431201bce5a43a28afe217fdd2700b9ebe9c18c6aba9784a267
- `labs/p02-t01/` (cap/, lab/, build/calc.py, tools/measure.py, bank/), `volatile_facts.html` rows used by P02-T01, build-log entries "P02-T01 topic page", "Change: P02-T01 project built and run (Spring PetClinic)", "P02-T01 question bank", "Register rows for P02-T01".

Checks run:
- Every code block on the page compared line by line with its capture or lab source file, by script. All 19 blocks match (ADR-021 is labelled illustrative and has no capture).
- Every calculation recomputed: medians from `measure2.json`, ratios, Container Apps prices, Oracle pricing, scenario arithmetic, and all bank Applied questions.
- Web checks on Oracle JDK licensing (Oracle Java SE Licensing FAQ), Oracle pricing of 8 October 2026 (Oracle Java blog), Python 3.15.0 and 3.15.3 dates (python.org), .NET December 2026 servicing (.NET blog: 10.0.16 and 11.0.1, .NET 8 and 9 end of support 10 November 2026), Node.js release table (nodejs/Release), Cyber Essentials v3.3 requirements (NCSC PDF), `pip lock` (pip 26.3.1 docs), and .NET server and workstation GC (Microsoft Learn).
- Azure Retail Prices API for Container Apps in UK South.
- Spring PetClinic cloned; commit `3be767b`, its `pom.xml`, file layout, workflows and `application.properties` checked.
- .NET server GC tested in Docker at `--cpus=1` and `--cpus=2`.
- Compressed sizes of the base images read from registry manifests.
- Bank: Playwright keyboard run at 1440 px, at 390 px and with storage blocked. Page: rendered at 1440 px and 390 px. Anchor and link resolution, A–D spread, option lengths and duplicate options checked.
- `wordcount.py`: 5,213 words.
- P01 failure cards, scenarios and misconceptions grepped for repeats.

Checks not run:
- Rebuilding the four hello-meter images and re-measuring them. The build needs `sbuild.sh` and a truststore that is not committed.
- Rebuilding the page with `page.py`.
- Spring PetClinic build and run.
- The Java image's 34-jar count was not opened.

## Summary
1 critical, 7 major, 13 minor.

The page is carefully built. Captures match their files exactly, the measurements reproduce from `measure2.json`, and the volatile versions and dates (Java 25/27, .NET 10/11, Node.js 26, Python 3.15.3, Cyber Essentials v3.3, Oracle's 8 October 2026 pricing, Container Apps UK South rates) are correct today.

The one critical error is licensing. The page, and two bank explanations, say Oracle JDK needs a paid subscription for commercial use. The current Oracle JDK 25 is free for commercial production use under Oracle's No-Fee Terms and Conditions (NFTC) until September 2028.

The majors:
- The scale-from-zero failure card repeats P01-T04's "telemetry API that slept through the night" scenario.
- The page overstates the Cyber Essentials scope for application libraries.
- The page claims every lab Dockerfile uses separate build and runtime stages; the Python one does not.
- The JVM's first-request time is put down to JIT compilation, and its 99th percentile to garbage collection, without evidence.
- The lock-file facts for Python are weak.
- Bank Q132 has two defensible answers.
- The ADR applies a 1-CPU measurement to a 0.25 vCPU allocation, against the page's own rule.

## Findings

### C1 (critical) — Oracle JDK is free for commercial production use today (JDK 25, NFTC); the page teaches the opposite
- Where:
  - §01 "Runtimes and ecosystems", Java paragraph.
  - §05 step 5.
  - §07 anti-pattern "Licence by default".
  - §09 Cost.
  - Bank Q26 and Q111 explanations.
- Quoted:
  - §01: "Oracle's own build, Oracle JDK, needs a paid subscription for most commercial use (Section 09)."
  - §05: "OpenJDK builds such as Temurin are free; Oracle JDK is not."
  - §07: "Damage: Oracle JDK in commercial production needs a Java SE Universal Subscription … US$157,200, about £120,923 a year, for software it could have run free."
  - §09: "Oracle JDK on a 1,500-employee organisation costs about £120,923 a year, against nothing for an OpenJDK build."
  - Q26 E: "Oracle JDK needs a paid subscription for most commercial use."
  - Q111 E: "OpenJDK builds are free; Oracle JDK is not."
- Problem: Oracle JDK 25, the current LTS that the page recommends, is licensed under Oracle's No-Fee Terms and Conditions (NFTC), which permits free commercial and production use. A subscription is needed for:
  - Oracle JDK 8 and 11 updates;
  - Oracle JDK 17 from 17.0.13 (October 2024);
  - Oracle JDK 21 from 21.0.13 (October 2026);
  - JDK 25 after September 2028.

  So the trap is real, but it is a version-and-date trap, not "Oracle JDK is never free". A learner who repeats the page's line to a client with Oracle JDK 25 in production would be wrong. There is also no register row for the Oracle JDK licence terms, only for the subscription price.
- Evidence: Oracle Java SE Licensing FAQ (https://www.oracle.com/se/java/technologies/javase/jdk-faqs.html, fetched 15 Dec 2026):
  - JDK 25 is under NFTC "for All Users", which "permits free use for all users – even commercial and production use", with updates under NFTC "until September of 2028".
  - JDK 21 releases after September 2026 (21.0.13 and later) are under the OTN licence.
  - JDK 17 releases after September 2024 (17.0.13 and later) are under the OTN licence.
- Fix:
  - §01: "Oracle's own build, Oracle JDK, needs a paid subscription for most commercial use (Section 09)." → "Oracle's own build, Oracle JDK, is free for production use only under its current no-fee licence (Java 25 until September 2028); older Oracle JDK lines, such as 8, 11, and 17 and 21 updates after their free period, need a paid subscription for commercial use (Section 07)."
  - §05: "OpenJDK builds such as Temurin are free; Oracle JDK is not." → "OpenJDK builds such as Temurin are free; Oracle JDK is free only for its current LTS and only until a published date, after which updates need a subscription."
  - §07 Assumption → "Java is free, and the Oracle JDK that was free when installed stays free." Damage → "Oracle JDK updates for Java 8, 11, 17 (from 17.0.13) and 21 (from 21.0.13, October 2026) in commercial production need a Java SE Universal Subscription, priced on the whole organisation's employee count …"
  - §09: "Oracle JDK on a 1,500-employee organisation costs …" → "Oracle JDK 17 or 21 updates for a 1,500-employee organisation cost …"
  - Q26 E and Q111 E: reword to match.
  - Add a register row: "Oracle JDK licence terms: JDK 25 NFTC to Sept 2028; JDK 21 OTN from 21.0.13; JDK 17 OTN from 17.0.13", with source and check date.

### M1 (major) — Failure card "Callers time out when a Java service scales up from zero" repeats P01-T04's scenario
- Where: §06 card `f-cold`; bank Q115 and Q116.
- Quoted: "The platform runs no replicas while idle … A caller or gateway with a shorter timeout gives up first … Keep at least one replica running (in Container Apps, a minimum replica count of 1: about £12.13 a month idle at 0.5 vCPU and 1 GiB)."
- Problem: P01-T04's utilities scenario "The telemetry API that slept through the night" teaches the same lesson:
  - Container Apps scaled to zero;
  - the first request is slower than the caller's 5-second timeout;
  - the fix is a minimum replica of 0.5 vCPU and 1 GiB at £12.13 a month;
  - the lesson is "Check the callers' timeouts, and price the minimum replica".

  The only new angle on this card is that Java starts slowly, which §01 already teaches. This breaks plan §4 ("distinct … from P01's").
- Evidence: `project/p01/p01-t04-virtualisation-and-containers.html`, Section 11 "The telemetry API that slept through the night" ("costs about US$15.77 a month, £12.13, to remove the delay").
- Fix: replace the card with the failure that §03's own Expert frame describes but no card covers: "A Spring Boot service restarts in a loop at 0.5 vCPU". The liveness or startup probe's deadline is shorter than the CPU-starved start (about 2× the 1-CPU 4.5 s), so the platform kills it before it is ready. Confirm by comparing the "Started … in N seconds" line with the probe's initial delay and failure threshold. Fix with a startup probe sized from the measured start at the production allocation, or more CPU. Rewrite Q115 and Q116 to match. If the scale-from-zero point is kept, cut it to one sentence pointing to P01-T04.

### M2 (major) — Cyber Essentials scope overstated for application libraries
- Where: §02 first paragraph; §09 Compliance.
- Quoted:
  - §02: "the libraries that must be patched within the 14 days allowed by Cyber Essentials".
  - §09: "and a dependency that cannot be updated within 14 days is a finding too."
- Problem:
  - Cyber Essentials v3.3 puts "bespoke and custom components of web applications" out of scope. The libraries bundled into an organisation's own service are part of those bespoke components.
  - The 14-day rule applies only to fixes that the vendor rates critical or high-risk, that have a CVSS v3 score of 7 or more, or that come with no severity given. §02 reads as if every library update had a 14-day deadline.
  - The runtime installed on in-scope servers (Node.js 18 in the council scenario) is in scope, so that scenario stands.
- Evidence: NCSC, Cyber Essentials Requirements for IT Infrastructure v3.3 (https://www.ncsc.gov.uk/sites/default/files/2026-11/Cyber-Essentials-Requirements-for-IT-Infrastructure-v3-3.pdf): "Bespoke and custom components of web applications are out of scope"; the 14 days apply where the fix is "critical" or "high risk", CVSS v3 ≥ 7, or no severity is given.
- Fix:
  - §02: "the libraries that must be patched within the 14 days allowed by Cyber Essentials (…)" → "the runtime that must be patched within 14 days of a critical or high-risk fix under Cyber Essentials (…), and the libraries that need the same discipline even where the scheme does not reach them".
  - §09: "and a dependency that cannot be updated within 14 days is a finding too." → "Bespoke application code and its bundled libraries are outside the scheme's scope, so their patching needs its own rule, typically the same 14 days for critical and high-risk fixes, written into the organisation's policy (P07-T06)."
  - Check Q131's stem ("A critical fix for a library …"): change "library" to "runtime".

### M3 (major) — "as every Dockerfile in the lab does" is false: the Python image is single-stage and keeps pip
- Where: §07 anti-pattern "Ship the build tools", Fix. The build log makes the same claim ("Every Dockerfile has a build stage and a runtime-only stage").
- Quoted: "Fix: build in one stage and run in another, as every Dockerfile in the lab does".
- Problem: `labs/p02-t01/lab/python/Dockerfile` has one stage (`FROM python:3.15-slim` … `RUN pip install … -r requirements.txt` … `CMD ["uvicorn", …]`). pip, a package tool, ships in the running image, which is exactly the anti-pattern's damage ("puts compilers and package tools inside the running container"). The Java, .NET and Node.js Dockerfiles are two-stage.
- Evidence: `labs/p02-t01/lab/python/Dockerfile`, lines 1–8.
- Fix: "as the Java, .NET and Node.js Dockerfiles in the lab do (the Python one installs its wheels in a single stage, so pip stays in the image; a two-stage build with a virtual environment copied across would remove it)". Alternatively, rebuild the Python lab with two stages and re-measure.

### M4 (major) — First-request time put down to JIT compilation, and the JVM's 99th percentile to GC pauses, without evidence
- Where:
  - §01 "What a stack implies for hosting" paragraph.
  - §01 "Application performance and runtimes", Garbage collection.
  - Bank Q74 and Q85.
- Quoted:
  - "The first request after start shows warm-up: 215 ms on the JVM and 100 ms on .NET, both mostly JIT compilation".
  - "Pauses show up as slow requests at the high percentiles …: in the lab, the JVM's 99th-percentile request was 41 ms against a 2 ms median."
- Problem:
  - HotSpot compiles in background threads, so the JVM's first request is not waiting for the JIT. It is slow because of class loading, linking and initialisation of first-use code (Jackson, message converters, DispatcherServlet, which the lab log shows initialising on the first request), all running in the interpreter. §01's own definition is "the first requests run slowly, interpreted or lightly compiled", which is right; the hosting paragraph contradicts it.
  - Much of ASP.NET Core's shared framework is ReadyToRun-precompiled, so "mostly JIT" for .NET is also unverified.
  - The 41 ms 99th percentile came from a 4,000-request run straight after start, with no GC log. It is just as consistent with continued warm-up (JIT tiers and Tomcat thread-pool growth) as with GC pauses. .NET, also garbage-collected, had 3.46 ms.
- Evidence:
  - `labs/p02-t01/cap/measure2.json`: hello-java logs show "Initializing Spring DispatcherServlet 'dispatcherServlet'" on `nio-8080-exec-1` after "Started"; warm_p99_ms 40.8 (Java) against 3.46 (.NET).
  - `tools/measure.py`: no GC logging; load starts 2 s after the first answer.
- Fix:
  - "both mostly JIT compilation" → "the cost of running code for the first time: classes loaded and initialised, and code interpreted before the JIT has compiled it".
  - GC paragraph: "Pauses show up as slow requests at the high percentiles (P01-T15), not in the average. The lab's JVM had a 41 ms 99th percentile against a 2 ms median, but that run began two seconds after start, so warm-up and pauses cannot be told apart without a GC log (-Xlog:gc); measure before blaming either."
  - Q74: key "Running first-use code before it is loaded and compiled".
  - Q85 E: drop the 41 ms "evidence", or qualify it.

### M5 (major) — Python lock-file facts: pins without checksums called a lock file; the standard `pylock.toml` omitted
- Where: §01 "Libraries, package managers and lock files": definition, table row "Python", and the f-lock card Fix.
- Quoted:
  - Definition: "A lock file records the exact version of every direct and transitive dependency … with a checksum of each".
  - Table: "requirements.txt with exact pins, or uv.lock".
  - Manifest column: "pyproject.toml or requirements.in".
- Problem:
  1. The lab's `requirements.txt` has 14 `name==version` lines and no `--hash` entries, so by the page's own definition it is not a lock file. It gives repeatable versions but no integrity check.
  2. Python has a standard lock-file format, `pylock.toml` (PEP 751). pip 26.3, the pip in the lab's `python:3.15-slim` image (build log), can write it with `pip lock` (experimental) and install from it with `pip install -r pylock.toml`. The table omits it.
  3. `requirements.in` is a pip-tools convention (`pip-compile` turns it into `requirements.txt`), but pip-tools is never named, so the learner cannot see how the lab produced the pinned file. The build log does not say either.
- Evidence:
  - `labs/p02-t01/lab/python/requirements.txt` (14 lines, no hashes).
  - pip 26.3.1 docs, https://pip.pypa.io/en/stable/cli/pip_lock/: "It writes a pylock.toml file … EXPERIMENTAL … -r accepts … pylock.toml format".
  - PEP 751, https://peps.python.org/pep-0751/.
- Fix: table row → "Lock file: `requirements.txt` from `pip-compile --generate-hashes` (pip-tools), `uv.lock`, or the standard `pylock.toml` (PEP 751; `pip lock`, experimental in pip 26)". Add to the definition: "a requirements.txt with exact versions but no hashes pins versions without checking the files". Either regenerate the lab's file with hashes, or say on the page that it pins versions only.

### M6 (major) — Bank Q132 has two defensible answers
- Where: bank Q132 (`#security-cost`).
- Quoted: "What does Cyber Essentials require of software that is out of support?" Keyed B "Remove it from scope"; distractor C "Isolate it on its own network".
- Problem: Cyber Essentials allows unsupported software to be "removed from scope by using a sub-set that blocks all internet traffic", which is network isolation, so C is also right. The page's own wording is "removed when it becomes unsupported", not "removed from scope".
- Evidence: NCSC Cyber Essentials Requirements v3.3: "removed from devices when it becomes unsupported, or removed from scope by using a sub-set that blocks all internet traffic".
- Fix: key → "Remove it from in-scope devices"; C → "Keep it, if a support contract is planned".

### M7 (major) — The worked ADR breaks the page's own measurement rule
- Where: §04 ADR-021, Reasons line (marker 2) and its marker explanation.
- Quoted: "Measured start to first answer 0.58 s and 39 MiB: fits 0.25 vCPU and 0.5 GiB."
- Problem: 0.58 s was measured at 1 CPU. The page itself says start-up is CPU-bound, extrapolates ×4 for Java at 0.25 vCPU, and requires measuring "at the production CPU allocation" (f-cold Prevention; §08 step 6; bank Q130). The model ADR ties a 1-CPU figure to a 0.25 vCPU allocation. The marker then praises it: "Numbers from a test of your own service beat benchmarks".
- Evidence: page §01 lab note ("one CPU and 512 MiB"); f-cold Prevention; §04 sizing paragraph ("an extrapolation, not measured").
- Fix: "- Measured at 1 CPU: start 0.58 s, 39 MiB. Memory fits 0.5 GiB; start-up at 0.25 vCPU to be re-measured before go-live (expected under about 2.5 s if it scales like the Java run)." Add to Consequences: "Re-measure start-up at 0.25 vCPU."

### m1 (minor) — Node.js start median shown as 0.29 s and 0.30 s
- Where: §01 hosting table ("0.29 s"); "The four ecosystems compared" ("0.30 s"). The register and build log also say 0.30 s.
- Evidence: `measure2.json` hello-node start_median = 0.295. Python's `round(0.295, 2)` gives 0.29 (binary float).
- Fix: use one value everywhere. "0.30 s" in the hosting table matches the register.

### m2 (minor) — Displayed multiplications in §05 do not reproduce
- Where: §05 "Worked".
- Quoted: "24 × £21.23 = £509.43 … 24 × £42.45 = £1,018.86".
- Problem: 24 × 21.23 = 509.52, and 24 × 42.45 = 1,018.80. The shown totals come from unrounded rates (21.226, 42.452), so a learner checking by hand gets different figures.
- Fix: "24 × £21.226 = £509.43 … 24 × £42.452 = £1,018.86", or show the rounded products.

### m3 (minor) — PetClinic step 6 overstates the direct dependency count
- Where: §10 step 6 and capture "Steps 1 and 3–6" (`grep -c "<dependency>" pom.xml` → 23).
- Problem: 2 of the 23 matches are dependencies of `maven-checkstyle-plugin`, so the project has 21 direct dependencies. The step tells the learner to "Count and list the direct dependencies" with this command, so the stack card would record 23.
- Evidence: parsed `pom.xml` at `3be767b`: 21 entries under `<project><dependencies>`; 23 `<dependency>` elements in all; 2 under the checkstyle plugin.
- Fix: add a marker to the `23` line: "23 matches, two of them inside the Checkstyle plugin's own dependencies: 21 direct dependencies of the program".

### m4 (minor) — Capture labels in §10
- Problems:
  - The first capture is titled "Steps 1 and 3–6" but contains step 2's `ls`.
  - The note "The build and run below used the commands in steps 8 and 9" sits after the capture it refers to.
- Fix: "Steps 1–6"; "below" → "above".

### m5 (minor) — Third or fourth ecosystem?
- Where: §04 ADR ("adds a third ecosystem"); §05 Worked ("the bigger cost of a fourth ecosystem").
- Problem: with Python plus the integration team's .NET, Spring Boot would be the third ecosystem.
- Fix: §05 "a fourth ecosystem" → "a third ecosystem".

### m6 (minor) — Stack-sprawl arithmetic confuses services with months
- Where: §07 "Stack sprawl".
- Quoted: "RVW's 12 services would face 12 patch cycles a year in one ecosystem against 48 across four".
- Problem: the 12 comes from monthly patch releases, not from 12 services. As written, it reads as if the services caused it.
- Fix: "With monthly patch releases in each ecosystem, one ecosystem means 12 patch cycles a year across all of RVW's services; four mean 48, plus four annual runtime upgrades".

### m7 (minor) — The server GC marker does not hold for the lab's 1-CPU container
- Where: §01 .NET publish capture, marker 3.
- Quoted: "ASP.NET Core turns on the server garbage collector by default, which favours throughput and uses more memory".
- Problem: correct as configuration, but with one logical CPU .NET always uses the workstation collector. The lab's 18–33 MiB .NET figures, and any 0.25 or 0.5 vCPU Container Apps replica, ran workstation GC. This is a useful sizing fact that the page misses.
- Evidence:
  - Microsoft Learn, "Workstation and server garbage collection": "Workstation garbage collection is always used on a computer that has only one logical CPU, regardless of the configuration setting."
  - Reviewer test, `ServerGarbageCollection=true` on `dotnet/sdk:10.0`: `--cpus=1` prints `server=False`; `--cpus=2` prints `server=True`.
- Fix: append to marker 3: "With one CPU, as in this lab, .NET uses the workstation collector whatever this says."

### m8 (minor) — The port example could teach the wrong precedence
- Where: §04 marker 2 and §01 "How is it configured?".
- Problem:
  - §01 says "an environment variable can override the file".
  - §04 then shows a file setting (`Urls`) beating an environment variable (`ASPNETCORE_HTTP_PORTS`).
  - It wins because `URLS` is a different, higher-priority key, not because files beat the environment. A learner can draw the opposite rule.
- Fix: add to marker 2: "`Urls` wins because it is a different setting that ASP.NET Core ranks above `HTTP_PORTS`; an `ASPNETCORE_URLS` environment variable would still override the file."

### m9 (minor) — The `docker stats` capture comes from an undocumented run
- Where: §01 capture "Memory and threads of the four services after 2,000 requests each" (c09).
- Problem: the build log describes no 2,000-request run. Its figures differ from the table's 4,000-request run without comment: Java 134 MiB against 128.1; .NET 26.18 against 33.44.
- Fix: one line in the caption ("a separate run, so the figures differ from the table's"), and a log line saying how c09 was produced.

### m10 (minor) — First-use gaps
- OpenJDK: first appears in §05 step 5 unexplained. §01 says only "Many companies build the JVM". Add "the open-source Java code base, OpenJDK, from which Temurin and others are built" in §01.
- YAML: in the Maven marker 3, not expanded.
- `-Xmx` (f-oom): not glossed. Add "(the maximum heap size)".
- Management endpoint (§10 step 7): Spring Boot Actuator is not named or explained.
- Classpath Exception (§09): unexplained.

### m11 (minor) — Register "Used in" incomplete
- Where: `volatile_facts.html`, row "Azure Standard_D2s_v5, D4s_v5 and D8s_v5 prices".
- Problem: the row's "Used in" does not list P02-T01, though the health scenario uses its Windows premium (£0.1403 × 730 = £102.42; × 3 × 12 = £3,687). The arithmetic is correct.

### m12 (minor) — ADR scope uses the sample data size as RVW's customer base
- Where: ADR-021 Context.
- Quoted: "submit and query readings for 50,000 accounts".
- Problem: 50,000 is the lab's sample data set (`rvw_data_model.md`). RVW has 1.9 million customers (`rvw_estate.md`). A production ADR would state the real population.
- Fix: "for RVW's 1.9 million customers (the lab uses a 50,000-account sample); peak about 20 requests a second", or label the peak figure as an assumption.

### m13 (minor) — ReadyToRun described wrongly
- Where: §01 "Application performance", Warm-up.
- Quoted: "newer features that save the JIT's work between runs, such as Java's ahead-of-time cache and .NET's ReadyToRun compilation".
- Problem: ReadyToRun is build-time precompilation (since .NET Core 3.0), not work saved between runs, and not new. Java's AOT cache (JEP 483/515) does fit the description.
- Fix: "features that do some of the JIT's work in advance: Java's ahead-of-time cache, saved from a training run, and .NET's ReadyToRun, compiled at publish time".

### Bank minors (counted with m-findings above; listed for the builder)
- One testable point is tested twice in several pairs. Merge or re-point one of each:
  - Q15 and Q145 (Python compiles to bytecode);
  - Q68 and Q146 (TypeScript types erased at run time);
  - Q8 and Q74 (first requests slow because of JIT);
  - Q26 and Q111 (Oracle JDK not free).
- Q26, Q74, Q85, Q111 and Q132: see C1, M4 and M6.

## Judgement calls
- **f-oom against P01-T01's "Processes die under load: out of memory":**
  - P01-T01 already covers exit 137, the OOM killer, and "raise the heap setting".
  - P02-T01's lesson (heap is not process memory; size the heap as a share of the limit) is new enough to keep.
  - Recommendation: add a pointer to P01-T01 so it reads as a follow-on.
- **Multi-stage builds as an anti-pattern:** the plan defers "building images" to P07-T07. The anti-pattern teaches the multi-stage build itself. Recommendation: keep the damage (size and attack surface), and cut the Fix to one sentence pointing to P07-T07.
- **"Java is slow" misconception:** the lab evidence (Java 2.05 ms warm against Python's 1.81 ms) shows Java slightly slower, not fast. The "heavy computation" claim is unmeasured. Recommendation: state it as "warm requests within a fraction of a millisecond of the others", and mark the computation claim as general knowledge, not this lab's.
- **Worked example and f-port:** they share the "port in two places" lesson. This is acceptable because the card is the consequence the example predicts and links to.
- **Compressed base-image sizes:** registry manifests (amd64) read today give 357 and 98 MB for the .NET SDK and aspnet images, matching the page. For JDK, JRE, python and node-slim they give 151, 117, 54 and 90 MB, against the page's 156, 122, 56 and 92. These may be tag movements since the morning, or a different measuring method; unverified. The ratio claims (3.6 times, "at most 14 MB") are unaffected.

## Checked and fine
- **Captures:** all 18 capture-backed code blocks match `cap/` or `lab/` files line for line.
- **Markers:** marker tables match the lines they point at (Java PIDs 29, Python 2, Node.js 7; tree counts 14, 39, 0, 65 and 78).
- **Measurements:** start medians 0.576, 4.54, 0.416 and 0.295 s; first-request medians 14.9, 214.6, 100.3 and 7.5 ms; ratio 4.54/0.295 ≈ 15; Spring 3.395 against 1.768 s (≈ half); PetClinic 14.388 against 6.723 s (< half); 66,818,765 B ≈ 67 MB; MaxHeapSize 134,217,728 = 128 MiB = 25% of 512 MiB.
- **Java:**
  - class-file bytes `ca fe ba be 00 00 00 45` = version 69 = Java 25;
  - javap and dis explanations, `.pyc` naming, `invokedynamic` string concatenation;
  - Maven tree 40 `:jar:` lines (39 plus the root), 6 starters, 39 − 6 + 1 = 34.
- **Versions and dates:**
  - Python 3.15.0 on 9 Oct 2026, 3.15.3 on 8 Dec 2026, five-year support;
  - .NET 10.0.16 and 11.0.1 on 8 Dec 2026, .NET 8 and 9 end of support 10 Nov 2026, STS 24 months;
  - Node.js 26 Active LTS 28 Oct 2026, end of life 30 Apr 2029, Node.js 18 end of life April 2025;
  - Java 25 LTS and 27 non-LTS.
- **Prices:**
  - Oracle pricing (US$10,000 + US$147.20 per employee from 501 to 2,999; 1,500 → US$157,200; Q125 800 → US$54,160);
  - Cyber Essentials v3.3 from 27 April 2026 and its 14-day rule;
  - Container Apps UK South rates (Retail Prices API: vCPU active 0.000034, memory 0.000004, idle 0.000004);
  - all monthly figures US$27.59, 55.19, 110.38, 7.88, 15.77, 31.54 and their £ conversions.
- **Scenarios:** 672,000 frames, 1,344 s and 336 s; £3,687.
- **PetClinic facts:** commit `3be767b` of 2026-12-14, Spring Boot 4.2.0, `java.version` 17, file list, two profiles, `management.endpoints.web.exposure.include=*`, Maven and Gradle workflows, `4.0.0-SNAPSHOT` jar name.
- **Template:** sections 01–12 in order, ends at Common misconceptions, no build footer; 5,213 prose words; British English (no American spellings found).
- **Links:** every in-page anchor resolves; cross-referenced topic IDs match Draft 0.6 titles (P01-T01/T02/T03/T04/T12/T15, P02-T04/T05/T07/T09/T11, P04-T10/T11, P05-T08, P07-T06, P11-T01).
- **Data model:** account 40012345, `register_litres` 472345 → 472.345 m³, litres as integers.
- **Bank structure:** 149 questions (Recall 113, Applied 22, Judgement 14) matching the hero; A/B/C/D 38/37/37/37; no correct option longer than the longest distractor by more than 3 characters; no duplicate options; every anchor exists; PAGE and KEY name this topic.
- **Bank answers:** every Applied answer re-solved and correct (Q12, 17, 19, 22, 25, 28, 43, 50, 60, 72, 75, 79, 80, 83, 105, 106, 110, 122, 125, 131, 138, 142).
- **Bank keyboard run:** at 1440 px, 390 px and with storage blocked, 75/149 on alternating answers, no script errors, no horizontal scroll, 31 feedback links all to this page, storage note shown.
- **Page rendering:** at 1440 px and 390 px, no script errors and no horizontal scroll.

---

## Review: P02-T02 Git and collaborative development

Reviewer: fresh agent, 15 December 2026.

Files reviewed:
- `project/p02/p02-t02-git-and-collaborative-development.html` (SHA-256 `70f02dd1fb2a2cd4cff26b252947db15d6ad90351c6c3668637743fdb9b9862`, which matches the log's "70f02dd1…")
- `project/p02/p02-t02-git-and-collaborative-development-questions.html` (SHA-256 `6f52498a2f74937b5edcb711c7952ebc0d5e97ef4faa906c806cf9a1ef18f033`)
- `labs/p02-t02/` (all files), the `volatile_facts.html` rows for P02-T02, and the build-log entries at lines 1413–1522 of `build_log.md`.

Checks run:
- Page captures against `labs/p02-t02/cap/*.txt`: all 14 capture blocks match after removing tags and markers (c01 is split across two blocks, and they match together). `start.sh` and the Dockerfile on the page match `lab/` apart from the trailing newline.
- Ran `lab/capture.sh` again with host Git 2.43.0, outside Docker; copy and outputs are in `/home/claude/review/work/t02/rerun/`.
  - c03, c04, c05, c07, c09, c11 and c12 are byte-identical.
  - c01, c02, c06 and c08 differ only in the home path and the `\r`/ESC[K progress bytes.
  - c10 could not run because filter-repo is not on the host.
  - Every hash repeats, including `eff7ba7`, `71290de0…` (SHA-256), `9644aa7`, `aa7636b`, `95eb15d`, `71cfc05`, `605c1c0`, `b640180`, `1c60e52` and `32892b4`.
- Behaviour experiments with Git 2.43.0 in `/home/claude/review/work/t02/exp*`:
  - `check-ignore` on a tracked file;
  - `git show` and `git log -p` on a merge that took one side whole;
  - the HEAD reflog after a forced push;
  - `git pull` on diverged branches with no `pull.rebase` set;
  - `git rm --cached` seen from a second clone;
  - the size of a branch ref file.
- Recomputed in Python:
  - the epoch times 1797325200 and 1797327000, and that 15 Dec 2026 is a Tuesday;
  - 25 × US$4 and 25 × US$19 at 1.30 (monthly and yearly);
  - 1,500/20 = 75, and 52 × 200 MB = 10.4 GB;
  - 8 × 2 × 10 = 160;
  - bank Applied answers Q13, Q14, Q97, Q104, Q114, Q115, Q122 and Q123.
- Web, checked today:
  - Git 2.56.0 (28 Sep 2026) and 2.56.1;
  - 2.98.0-rc0 (30 Nov 2026, "antepenultimate release to prepare for … Git 3.0");
  - LWN's report of the plan (2.98 in December, then 2.99 LTS with 3.0 in April 2027);
  - git-scm BreakingChanges ("no planned release date" for 3.0; SHA-256, reftable and `main` defaults);
  - git-scm `git gc` (`gc.reflogExpire` 90 days, `gc.reflogExpireUnreachable` 30 days);
  - GitHub pricing (Team US$4) and github.com/security/plans (Secret Protection US$19).
- Scope against plan §6 and the syllabus entry. Template sections 01–12 in order, ending at Misconceptions, with no build footer. `tools/wordcount.py` gives 4,434, inside the Working tier.
- Bank:
  - JSON against `bank/questions.py` (identical);
  - counts 135 = 105/19/11; spread A34 B34 C34 D33;
  - no duplicate options, and no correct option more than 3 characters longer than the longest distractor;
  - every anchor resolves on the page.
- Playwright (Chromium), on copies:
  - the page at 1440 px and 390 px: no duplicate ids, no missing anchors, no horizontal scroll, no SVG overflow; the only error is the blocked fonts request;
  - the bank keyboard run at 1440 px, at 390 px and with storage blocked: 68/135 alternating, 33 links, all to the T02 page, no errors.

Checks not run:
- The lab in `ubuntu:26.04` with Git 2.53.0. Docker Hub returned 429 ("unauthenticated pull rate limit"), so no image could be pulled.
- The page's claim that "nothing shown here differs between" Git 2.53 and 2.56. This is **unverified**: I had no 2.53 or 2.56 binary.
- c10 (filter-repo).
- The GitHub captures c13 and c14 were not re-run, as instructed: no GitHub API calls were made.

## Summary
3 critical, 7 major, 16 minor.

The captures are genuine and reproduce hash for hash. The arithmetic, prices and Git release facts are right. The page covers every In item.

The serious problems are in the "how to confirm" advice and one default:
- The reflog's 90-day window is wrong for exactly the case the page teaches (a commit dropped by reset): it is 30 days. A bank question keys the wrong reason.
- Two failure cards give confirmation commands that print nothing in the failure state: `git check-ignore -v` on a tracked file, and `git show` / `git log -p` on a merge that dropped a fix. One bank question rests on the impossible premise.
- `git pull` is taught as merging by default. Modern Git stops with "Need to specify how to reconcile divergent branches".
- The f-force card says the HEAD reflog shows a push. It does not.
- The GitHub material is only partly disclosed:
  - c13 shows `8549f2c Remove DEBUG = True pushed straight to main (#2)` and a commit that appears from nowhere (hidden `--amend`), with no explanation;
  - the proxy refusal and the unreviewed direct push `114759c` from the first run are not mentioned on the page.
- The page's hard `MAX_DAILY_LITRES` limits and the review comment's "m³ … Decimal, as the data model says" contradict `rvw_data_model.md`.
- Two bank breaches: three Applied questions reuse the page's numbers (S8), and one tests `UU`, which the page never shows.

## Findings

### C1 (critical): The reflog window for a commit lost to reset is 30 days, not 90
- **Where:**
  - page §01 "Undoing: revert, reset and the reflog" (`#c-undo`);
  - bank Q46;
  - register row "Git lab tools and behaviour".
- **Quoted:**
  - page: "The reflog is a local, private record of every position HEAD has had, kept for 90 days by default, so a commit "lost" to a reset can be found and restored."
  - Q46: "A commit was dropped by reset 30 days ago. Can the reflog still find it, by default?", keyed "Yes, entries are kept for 90 days", explanation "The default is 90 days."
  - register: "Reflog entries expire after 90 days by default (gc.reflogExpire)".
- **Problem:** 90 days is `gc.reflogExpire`, which applies to entries still reachable from the tip. A commit dropped by `reset` is no longer reachable, so its entry falls under `gc.reflogExpireUnreachable`, which is 30 days. The page teaches a recovery window three times too long for the exact case it describes. Q46's keyed reason is false. Its stem sits exactly on the 30-day boundary, so "Yes" is at best accidental: expiry also depends on when `gc` runs.
- **Evidence:** https://git-scm.com/docs/git-gc says "gc.reflogExpireUnreachable … removes reflog entries older than this time and are not reachable from the current tip; defaults to 30 days". The page's own capture c07 is this case: `5496edf` is unreachable after `reset --hard HEAD~1`.
- **Fix:**
  - Page: "kept for 90 days by default, so a commit "lost" to a reset can be found and restored." → "kept by default for 90 days, but only 30 days for entries whose commits are no longer on any branch, which is the case for a commit "lost" to a reset; within that time it can be found and restored."
  - Q46: change the stem to "… dropped by reset 20 days ago …". Key: "Yes: unreachable entries are kept for 30 days". Distractor: "No, entries are kept for 7 days". Explanation: "gc.reflogExpireUnreachable defaults to 30 days; 90 days applies only to entries still on a branch."
  - Register: add "(30 days for unreachable entries, gc.reflogExpireUnreachable)".

### C2 (critical): `git check-ignore -v .env` prints nothing once `.env` is tracked
- **Where:**
  - page §06 failure card "A file listed in .gitignore keeps appearing in commits" (`#f-tracked`), "How to confirm";
  - bank Q110.
- **Quoted:**
  - card: "git ls-files .env prints the name, so Git is tracking it; git check-ignore -v .env confirms the rule exists."
  - Q110 stem: "git check-ignore -v .env prints a rule, yet git ls-files .env prints ".env". What is true?"
- **Problem:** By default `check-ignore` does not report tracked files, because they are not subject to exclude rules. In the failure state the card describes, the command prints nothing and exits 1. A learner following the card would conclude the rule is missing. Q110's premise (prints a rule *and* is tracked) cannot happen with the command as written. Capture c11 shows `check-ignore` working only because it was run *before* `git add -f`.
- **Evidence:** in `/home/claude/review/work/t02/exp`, with `.env` tracked:
  - `git check-ignore -v .env` printed nothing (exit 1);
  - `git check-ignore -v --no-index .env` printed `.gitignore:5:.env	.env` (exit 0).
  - The git-check-ignore manual documents `--no-index` for exactly this ("debug why a path became tracked").
- **Fix:**
  - Card: "git check-ignore -v .env confirms the rule exists." → "git check-ignore -v --no-index .env confirms the rule exists (without --no-index it says nothing about a tracked file)."
  - Q110 stem: "git check-ignore -v --no-index .env prints a rule, yet git ls-files .env prints ".env"…"

### C3 (critical): The f-resolve "How to confirm" commands do not show the dropped fix
- **Where:** page §06 "A merged change silently undoes someone else's fix" (`#f-resolve`).
- **Quoted:** "git log -p on the file shows the fix's lines added in one commit and absent after the merge commit; git show on the merge commit shows them removed."
- **Problem:** When a conflict is resolved by taking one side whole, the merge result is identical to that parent for the file:
  - `git show <merge>` uses a combined diff, which leaves out hunks that match either parent, so it shows **no** change.
  - `git log -p -- path` applies history simplification and follows only the matching parent, so the fix commit **does not appear at all**.
  - Both commands the card gives come back empty and point the investigator away from the cause.
- **Evidence:** in `/home/claude/review/work/t02/exp` (Git 2.43.0), a branch "Fix limit" changed 50000→45000, main changed 50000→60000, and the merge was resolved with `--ours`. Then:
  - `git show HEAD` printed only the header and "# Conflicts";
  - `git log -p -- rvw_tools/validate.py` listed "Other" and the first commit, without "Fix limit";
  - `git show --remerge-diff HEAD` showed the 45000 side being dropped.
- **Fix:** "git log -p on the file … shows them removed." → "git log --full-history -p -- <file> lists the fix's commit (plain git log -- <file> hides it, because the merge matches one parent); git show --remerge-diff on the merge commit (Git 2.36 and later), or git diff <merge>^2 <merge> -- <file>, shows the fix's lines removed. Plain git show on a merge shows nothing for a side taken whole."

### M1 (major): `git pull` does not merge by default when branches have diverged
- **Where:** page §01 "Working with a shared remote" (`#c-remote`); bank Q50 explanation.
- **Quoted:**
  - page: "git pull fetches and then combines the remote's work into your current branch, by merging or (with pull.rebase set, as in this lab) by rebasing your unpushed commits on top."
  - Q50 explanation: "By merge, or by rebase if pull.rebase is set."
- **Problem:** Since Git 2.33/2.34, if neither `pull.rebase` nor `pull.ff` is set and the branches have diverged, `git pull` stops with "fatal: Need to specify how to reconcile divergent branches." A learner on a fresh machine, outside the lab's `pull.rebase true`, will hit this at exactly the moment c08 teaches (a rejected push, then pull).
- **Evidence:** in `/home/claude/review/work/t02/exp/c3` with `pull.rebase` unset, `git pull` printed the hint block and "fatal: Need to specify how to reconcile divergent branches." (Git 2.43.0). Not re-checked on 2.53: unverified there, but the behaviour has not been reverted as far as I know.
- **Fix:** "… by merging or (with pull.rebase set, as in this lab) by rebasing your unpushed commits on top." → "… by rebasing your unpushed commits on top (pull.rebase true, as in this lab) or by merging (pull.rebase false). If your branch and the remote's have both moved and neither is set, Git stops and asks you to choose, so set it once with git config --global pull.rebase true." Update Q50's explanation to match.

### M2 (major): f-force says the HEAD reflog shows a push
- **Where:** page §06 "A colleague's commits disappear from main after a push" (`#f-force`), "How to confirm".
- **Quoted:** "git reflog in the force-pusher's clone shows the push; the remote's branch history jumps."
- **Problem:** `git reflog` (HEAD) records checkouts, commits and resets, not pushes. A push is recorded only in the remote-tracking ref's reflog. "The remote's branch history jumps" gives the investigator nothing to run.
- **Evidence:** in `/home/claude/review/work/t02/exp/c2`, after `git push --force`:
  - `git reflog` showed only "commit: b" and "clone";
  - `git reflog show origin/main` showed "refs/remotes/origin/main@{0}: update by push".
- **Fix:** "git reflog in the force-pusher's clone shows the push; the remote's branch history jumps." → "git reflog show origin/main in the force-pusher's clone shows "update by push" at the moment it happened; on GitHub, the repository's Activity view (and any open pull request) records a force push and the commit it replaced."

### M3 (major): The first GitHub run is only partly disclosed, and c13 shows an unexplained direct-push fix on main
- **Where:**
  - page §01 "Pull requests and code review", capture c13 and c14 marker 5;
  - §04 "Writing a pull request someone can review";
  - bank Q70.
- **Quoted:**
  - c13: "8549f2c Remove DEBUG = True pushed straight to main (#2)";
  - c14 marker 5: "Merged earlier the same morning, before main was protected, with no review at all. Nothing stopped it: without the rule, review is only a habit".
- **Problem:** The build log (entry "Change: P02-T02 real pull-request captures on GitHub") records what actually happened:
  - the session's proxy refused to set branch protection (HTTP 403);
  - the script carried on, so the test commit `114759c` "Quick fix straight to main" (adding `DEBUG = True`) went straight to `main`;
  - pull request 1 was squash-merged with no review;
  - `main` was then repaired by pull request 2.

  The page mentions none of this. A learner sees a commit titled "Remove DEBUG = True pushed straight to main" in the protected repository's history with no explanation. They also see PR 1's unreviewed merge presented as a deliberate demonstration. The marker and Q70's lesson are true, but the S14 "not executed / what went wrong" disclosure is missing. The README and build log are candid, but the page is not.
- **Evidence:** `build_log.md` lines 1490–1507; `labs/p02-t02/README.md`; `labs/p02-t02/cap/run1/`.
- **Fix:** add after the paragraph before c13: "The rule was meant to be in place before anything was pushed. From the build machine the API call that sets it was refused, so on the first run a test commit adding DEBUG = True went straight to main and pull request 1 merged without review; main was repaired through pull request 2 (8549f2c, seen below) rather than by rewriting history, and the owner then set the rule in Settings. Those slips are themselves the lesson of marker 5." Change c14 marker 5 to "…before the rule was in place (see above)…".

### M4 (major): c13 hides the commands that make its output possible
- **Where:** page capture c13 (from `cap/c13_protect.txt`, produced by `lab/github_rerun.sh`).
- **Quoted:** "asha $ git reset --hard origin/main / HEAD is now at 8549f2c … / asha $ git log --oneline -n 1 / 4658e48 Reword the last commit on main".
- **Problem:** `github_rerun.sh` runs `git commit -q --amend -m "Reword the last commit on main"` (and, earlier, the `echo 'DEBUG = True' … git commit` that makes `a145ec2`) outside `run`. The page therefore shows a reset to `8549f2c` followed by `git log` showing a different commit, `4658e48`, which no visible command could produce. The `a145ec2` commit also appears with no command and no content. Unlike c05, the header does not say steps were left out. A learner trying to make sense of it will either be confused or conclude that `reset --hard` rewrites commits.
- **Evidence:** `labs/p02-t02/lab/github_rerun.sh` lines 17 and 21; `cap/c13_protect.txt`.
- **Fix:** either print those two commands in the capture (re-run needed), or add to the c13 header "(the commits were made between the commands shown: a145ec2 adds DEBUG = True; 4658e48 is 8549f2c reworded with git commit --amend)" and extend marker 3/4 to say so.

### M5 (major): The validation rule and the review comment contradict `rvw_data_model.md`
- **Where:**
  - page §01 captures c01/c05 and the hands-on `start.sh` (`MAX_DAILY_LITRES = 50000` / `40000` / `75000`, `check_jump` returning a pass/fail bool);
  - §04 review table, row "-> float, / 1000";
  - §04 PR description.
- **Quoted:**
  - "Asha lowered RVW's daily consumption limit after a leakage review while Ben raised it for large commercial meters".
  - Review comment: "Readings are whole litres and the API reports m³ to three places; … Could this return Decimal, as the data model says?"
- **Problem:** `project/claude/rvw_data_model.md` contradicts both:
  - Validation rule 2 says: "Average use above 2,000 litres a day since the previous reading is accepted but flagged `unusual` for review. It is not rejected. Water use varies too widely for a hard limit to be safe."
  - API conventions say: "quantities in litres as integers; m³ only for display."
  - So the page's hard daily limit of 40,000–75,000 litres is the very design the data model rejects.
  - The comment's claims that "the API reports m³" and that returning `Decimal` is "as the data model says" are not what the model says. T04, T07 and T09 will implement rule 2, so the inconsistency will show.
  - Rule 1 also says "a replaced meter is a different serial", so a falling reading after replacement is a new meter's first reading rather than a `meter_replaced` flag. The PR's premise sits awkwardly with that.
- **Evidence:** `project/claude/rvw_data_model.md` lines 21, 29–30 and 45.
- **Fix:**
  - Either rename the constant to what the model has: `UNUSUAL_DAILY_LITRES = 2000`, with the conflict being 1,500 (domestic, after the leakage review) against 5,000 (commercial), and `check_jump` → `is_unusual`.
  - Or add a sentence saying this early rule predates RVW's agreed rule, which P02-T04 implements. Changing the constant changes every hash after c01, so the second option is cheaper.
  - Review comment: "… the API reports m³ to three places; … Could this return Decimal, as the data model says?" → "… RVW's data model keeps quantities as whole litres and shows m³ only for display, so a binary float here can print 0.30000000000000004. Could this return integer litres per day, or a Decimal, and leave formatting to the caller? (P02-T04 covers why.)"

### M6 (major): Three Applied questions reuse the page's own numbers (S8)
- **Where:** bank Q20, Q22 and Q38.
- **Quoted:**
  - Q20: "How many hexadecimal characters name a commit in a SHA-256 repository?" → 64. The page says "64 hexadecimal characters: 256 bits".
  - Q22: "How many bytes is the file Git writes when you create a branch?" → 41. The page says "(41 bytes …)" twice.
  - Q38: "Commit d649cca is rebased onto main …" uses the page's own `d649cca`→`95eb15d`.
- **Problem:** S8 and plan §4 say "Applied numbers differ from the page's". These are recall questions labelled Applied. The build log lists "64 hex characters for SHA-256. A 41-byte branch file" as Applied numbers that differ, but they are the page's numbers.
- **Evidence:** page text and bank JSON; build log line 1468.
- **Fix:**
  - Q20 → "A SHA-256 commit ID is shortened to 12 characters. How many bits of the hash does that show?" (48).
  - Q22 → relabel Recall, or ask "A repository has 30 local branches as loose files; about how many bytes do the branch files take?" (30 × 41 = 1,230).
  - Q38 → use invented hashes (for example `4e1a2b0`), or relabel Recall.

### M7 (major): Q36 tests `UU`, which the page never shows
- **Where:** bank Q36 (anchor `c-conflict`).
- **Quoted:** "git status --short shows "UU validate.py". What does it mean?" Explanation: "The project run showed UU during the conflict."
- **Problem:**
  - `UU` does not appear on the page (grep count 0). The conflict capture c05 uses the long `git status` ("both modified:").
  - "The project run" refers to `lab/project/project_run.sh`, a build artefact the learner never sees.
  - The anchor does not teach the point, which breaks the brief's bank check 2.
- **Evidence:** `grep -o UU p02-t02-…html | wc -l` → 0.
- **Fix:** either add to c05 marker 2 "(git status --short shows the same as UU validate.py: unmerged, changed on both sides)", or rewrite Q36 around "both modified:".

### m1 (minor): Wrong section in the PR cross-reference
- **Where:** §04 "Writing a pull request someone can review".
- **Quoted:** "This one was opened on GitHub as pull request 1 in the real repository (<a href="#c-pr">Section 03</a>)."
- **Problem:** `#c-pr` is in Section 01.
- **Fix:** "Section 03" → "Pull requests and code review, Section 01".

### m2 (minor): The Git 3.0 sentence leaves out 2.99 LTS and does not say where the plan comes from
- **Where:** §01, after c02.
- **Quoted:** "Git 3.0, planned for spring 2027 after a 2.98 release in December 2026, makes SHA-256 the default".
- **Problem:**
  - LWN (https://lwn.net/Articles/1094575/) reports that 2.99 LTS and 3.0 ship together in April 2027. The register row says the same, but the page reads as if 3.0 follows 2.98 directly.
  - git-scm's BreakingChanges still says "There is no planned release date for this breaking version yet" and that the switch depends on forges being ready.
- **Fix:** "… planned for spring 2027 (alongside a long-term-support 2.99) after a 2.98 release in December 2026, according to the plan agreed by Git's developers; Git's own documentation still gives no date …".

### m3 (minor): "41 bytes" is true only for loose ref files
- **Where:** §01 "Branches and HEAD"; misconception 3; Q22.
- **Problem:**
  - After `git gc` or a clone, refs are kept in `packed-refs`.
  - Git 3.0 (named on the same page) makes reftable the default, where there is no per-branch file at all.
  - Verified 41 bytes for a loose ref (`wc -c .git/refs/heads/main`).
- **Fix:** "(41 bytes: …)" → "(with Git's current default storage, a 41-byte file: …; Git 3.0's reftable stores refs differently, but a branch is still only a pointer)".

### m4 (minor): The `.gitattributes` pattern credited to P01-T02 is not the one P01-T02 shows
- **Where:** §01 "What should not be in a repository".
- **Quoted:** "P01-T02 showed why * text=auto eol=lf stops Windows line endings breaking Linux scripts".
- **Problem:** P01-T02's failure-card prevention uses `*.sh text eol=lf`. The reference-not-repeat approach is right, but the attribution is wrong, and `text=auto` is not explained anywhere. Q (`c-ignore`) "What does "* text=auto eol=lf" … do?" depends on it.
- **Fix:** "P01-T02 showed why line endings must be fixed (*.sh text eol=lf there); rvw-tools carries the wider * text=auto eol=lf, which applies the same rule to every file Git detects as text, from its first commit."

### m5 (minor): The f-tracked fix deletes colleagues' `.env` when they pull
- **Where:** §06 `#f-tracked`, "Fix".
- **Quoted:** "git rm --cached .env stops tracking it without deleting your copy, then commit."
- **Problem:** When others pull that commit, Git removes `.env` from *their* working trees.
- **Evidence:** in `/home/claude/review/work/t02/exp2`, clone b had `.env` before the pull and not after it.
- **Fix:** add "Warn the team first: when they pull this commit Git deletes their .env, so they should copy it aside (or recreate it from .env.example)."

### m6 (minor): The "(fetch first)" refusal comes from the pusher's Git, not the remote
- **Where:** c08 marker 2; §01 "The remote accepts a push only if it is a fast-forward …".
- **Quoted:** "The remote refused it, and Git's hint says what to do".
- **Problem:** `! [rejected] … (fetch first)` is decided by the client, which lacks the remote's new commit; nothing was sent. c13's `! [remote rejected]` is the server refusing. Pointing out the contrast would teach something useful.
- **Fix:** "The remote refused it" → "Git refused to send it, because main on the remote held a commit Ben did not have (compare [remote rejected] in the GitHub capture, where the server itself refuses)".

### m7 (minor): Other captures leave out `git add` and the edits without saying so
- **Where:**
  - c04: `git commit -m "Add contribution guide"` creates CONTRIBUTING.md with no `git add` shown;
  - c06: `git commit -m "Add a CSV reader"` creates `reader.py` the same way;
  - c03 and c07: the edits behind `commit -am` are not shown.
- **Problem:** A learner copying c04 or c06 gets "nothing added to commit". c05's header discloses its hidden edit; the others do not.
- **Fix:** add "(files were created or edited between the commands shown)" to the headers of c03, c04, c06 and c07.

### m8 (minor): The review comment refers to `.env` handling the README does not have
- **Where:** §04 review table, TOKEN row.
- **Quoted:** "add .env handling as in the README".
- **Problem:** The README has only the title, a description and Usage.
- **Fix:** "add .env handling as in the README" → "keep any local value in .env, which .gitignore already excludes".

### m9 (minor): `ort` is described as if it were specific to Git 2.53
- **Where:** §01 "Three-way merges".
- **Quoted:** "Git 2.53's merge strategy is called ort".
- **Fix:** → "Git's default merge strategy (since 2.34) is called ort".

### m10 (minor): Cyber Essentials is not explained, and its register row does not list this page
- **Where:** §09 Compliance.
- **Problem:** "Cyber Essentials" has no gloss on this page. The register row "Cyber Essentials requirements v3.3" lists P01-T03, T07, T08 and P02-T01, not P02-T02.
- **Fix:** "Cyber Essentials (the UK government-backed baseline security certification) requires …", and add P02-T02 to the row's Used in.

### m11 (minor): The `for-each-ref` command shows order but not age
- **Where:** §08 "How long do branches live?".
- **Quoted:** "git for-each-ref --sort=committerdate refs/remotes".
- **Fix:** → `git for-each-ref --sort=committerdate --format='%(committerdate:relative) %(refname:short)' refs/remotes`.

### m12 (minor): Capital letter after a semicolon
- **Where:** §01 "Pull requests and code review".
- **Quoted:** "(no direct pushes to main, at least one approval, checks must pass); The captures below".
- **Fix:** "; The captures" → ". The captures".

### m13 (minor): Q51 has a second defensible answer
- **Where:** bank Q51.
- **Quoted:** "When does a remote accept a push?", keyed "When it is a fast-forward of what it has", with the distractor "When the pusher has write access".
- **Problem:** Write access is also a necessary condition, so a learner can defend it.
- **Fix:** distractor → "When the pushed branch has fewer commits than the remote's".

### m14 (minor): The progress-line rendering does not follow the stated rule
- **Where:** c06 and c08 ("Rebasing (1/1)" then "Successfully rebased…").
- **Problem:** The capture files hold `Rebasing (1/1)\rSuccessfully…`. The README says carriage returns are rendered as "text after the last `\r`", which would hide "Rebasing (1/1)", but the page shows both lines. c10 follows yet another convention.
- **Fix:** harmless, but state one rule and apply it to all three captures.

### m15 (minor): The image name suggests GitLab
- **Where:** §10.
- **Quoted:** "docker build -t gitlab-p02 .".
- **Problem:** The page names GitLab as a product two sections earlier.
- **Fix:** → `git-lab-p02` or `p02-git`.

### m16 (minor): The plan statement leaves out GitHub Pro for personal accounts
- **Where:** §09 Cost.
- **Quoted:** "required reviews and protected branches on private repositories need GitHub Team".
- **Problem:** The register row itself says "(or Pro for personal accounts)".
- **Fix:** add "(GitHub Pro for a personal account)".

## Judgement calls
- **Branch protection detail against plan §6 "Defer: branch protection detail (P07)".** The page now lists the specific settings (dismiss stale approvals, no admin bypass, force pushes off) and shows the API JSON. The captures are valuable. Recommendation: keep them, and keep the "P07 sets them up properly" pointer. Do not add rulesets or required status checks here.
- **"SHA-1 is no longer considered safe against a determined attacker".** True. Git has used hardened SHA-1 with collision detection since 2.13, so an architect might over-read the risk. Optionally add "(Git already detects the known collision attack)".
- **`--force-with-lease` as the safe force.** Editors and IDEs that fetch in the background update `origin/main` and defeat the lease. `--force-if-includes` (Git 2.30) closes that gap. Worth a clause in the f-force prevention.
- **The owner's GitHub account name** (`habibmalik-SolutionArchitect`) appears in every c13/c14 command and URL. It is the owner's own public repository, but consider whether a learner-facing page should carry a personal account name.
- **The utilities scenario's regulator.** Raw-water reservoir *safety* sits with the Environment Agency (Reservoirs Act 1975); the DWI covers drinking-water quality and sufficiency events. If this is a treated-water service reservoir, say so ("service reservoir level alarm") so the regulator fits.
- **Classic branch protection against rulesets.** GitHub now steers new set-ups towards rulesets. One clause ("or a ruleset, GitHub's newer form of the same controls") would age better.

## Checked and fine
- **Captures:** all 14 page capture blocks match their capture files. Every marker number has a table row, and the rows describe the marked lines correctly (16 tables).
- **Hashes:** all repeat on an independent re-run (Git 2.43.0): `eff7ba7`, the trees and blobs, `b3530bc`, `9644aa7`, `aa7636b`, `d649cca`→`95eb15d`, `01705ec`/`71cfc05`/`5496edf`, `5de48ab`/`605c1c0`/`151cfbd`/`b640180`, `1c60e52`/`32892b4`, the SHA-256 `71290de0…`, `7a5b527`. "Parsed 17 commits" matches the 17 commits on main before the rewrite. `start.sh` reproduces `eff7ba7`.
- **Arithmetic:**
  - 1797325200 = 15 Dec 2026 09:00 UTC (a Tuesday); 1797327000 = 09:30;
  - 25 × US$4 = US$100 ≈ £76.92 a month (£923 a year); 25 × US$19 = US$475 ≈ £365.38 (£4,385 a year);
  - 75 lines a minute; 10.4 GB; 16 and 160 changes; 49 days = 7 weeks;
  - bank Q13 (8), Q14, Q97, Q104 (180), Q114 (80), Q115 (15.6 GB), Q122 (£123.08), Q123 (£584.62).
- **Current facts:**
  - Git 2.56.0 (28 Sep 2026) and 2.56.1 is the latest final release; 2.98.0 is in release candidates on 15 Dec;
  - the 2.98 → 2.99 LTS + 3.0 (April 2027) plan (LWN); 3.0's SHA-256, reftable and `main` defaults;
  - GitHub Team US$4; Secret Protection US$19 per active committer; push protection free on public repositories;
  - protected branches on private repositories need a paid plan;
  - Ubuntu 26.04.1 LTS as the lab base, with Git 2.53.0 from the archive (as registered).
- **Git behaviour:**
  - `--force-with-lease` "(stale info)"; the filter-repo origin removal; the pickaxe; `git grep` on current files only;
  - two dots against three dots; revert of a merge and re-merge (the health scenario matches git-scm's "revert-a-faulty-merge");
  - GitHub 422 on self-approval and 405 on merge without approval (from the captures).
- **Secrets teaching:** revoke and replace first, then check use, then decide on rewriting, then prevent. The page states plainly what a rewrite cannot reach (other clones, build servers, the host).
- **Scope:** every plan §6 In item and every syllabus item is covered (repositories, commits, object model, fast-forward and three-way merges, conflicts, rebase against merge, revert against reset, PRs and review, trunk-based development, `.gitignore`, secrets in history, a `.gitattributes` reference to P01-T02). CI/CD, signing, the secret store and the first automated check are deferred with correct IDs (P07, P07-T06, P04-T11, P02-T07). Prerequisite links resolve.
- **Template:** sections 01–12 in order, ending at Misconceptions, with no build footer. 4,434 prose words. British English throughout. Sectors (health, public sector, utilities) are permitted. No real secrets: the tokens are fabricated (`rvwk_live_…`).
- **Distinctness:** failure cards, anti-patterns, scenarios and misconceptions are distinct within the page and from P01 (P01-T02's line-endings card, P01-T03's and P01-T13's rotation points).
- **Bank:**
  - 135 = 105/19/11, as in the hero and the log;
  - spread A34 B34 C34 D33;
  - no duplicate options; no correct option over-long;
  - all anchors resolve; JSON identical to `bank/questions.py`;
  - keyboard runs pass at 1440 px, at 390 px and with storage blocked.
- **Page render:** at 1440 px and 390 px, no duplicate ids, no unresolved anchors or sub-navigation ids, no horizontal scroll, no SVG text overflow.

---

## Review: P02-T03 Delivery lifecycles and agile working

Reviewer: fresh agent, 15 December 2026. Repository read-only; copies under `/home/claude/review/work/t03/`.

Files reviewed (SHA-256):
- `project/p02/p02-t03-delivery-lifecycles-and-agile-working.html`: `c09ef253b68005270ec15acbcdd99e063dd316a67df2e6fc6141824ec0a57171` (matches the log)
- `project/p02/p02-t03-delivery-lifecycles-and-agile-working-questions.html`: `ab4d02b73e4def8dd8ce5c35da7213ccd5a439b2846fb9f9e61ff44f0c8dc5c2`
- `labs/p02-t03/` (README, `lab/`, `cap/c01_flow.txt`, `bank/questions.py`, `bank/bank_test.py`, `register/apply_register.py`)
- `build_log.md`, entries at lines 1523–1592 (topic page, register rows, question bank)
- Context files: `volatile_facts.html` (the four new rows, plus the Python and Docker rows), `claude/p02_build_plan.md` §4 and §6, the `sa_curriculum.html` P02-T03 entry, `claude/rvw_data_model.md`, `claude/rvw_estate.md`, the P02-T02 page, and P01 (searched for repeats).

Checks run:
- `tools/wordcount.py`: 4,881 prose words, inside the Working tier.
- `flow.py` re-run on a copy of `board.csv` (host CPython 3.13): output identical to `c01_flow.txt` apart from the `--version` line. `gen_board.py` regenerates `board.csv` byte for byte (SHA-256 `d7faa730…`).
- Capture c01 on the page, with markers stripped and HTML unescaped, compared with `cap/c01_flow.txt`: identical.
- Little's law conditions recomputed from `board.csv` in Python.
- Every page link and anchor resolved. Topic IDs checked against the syllabus.
- Bank: JSON parsed; counts, A–D spread, option lengths, duplicates and anchors checked; every Applied question re-solved.
- Keyboard runs (`bank_test.py`, copied) at 1440 px, at 390 px and with storage blocked: 89 / 178 alternating, 33 links all to the T03 page, no script errors, no horizontal scroll.
- Page rendered in headless Chromium at 1440 px and 390 px: no errors, no page-level horizontal scroll.
- Web checks, 15 December 2026: scrum.org; kanbanguides.org (history page and the guide); Scaled Agile (AI-Native SAFe blog, two release-FAQ articles, the PI Planning and ART pages); GOV.UK Service Standard and the service-assessment pages; the GDS blog of 2 July 2026; Civil Service World, 14 July 2026; Wikipedia on Royce and the waterfall model; python.org downloads.

Checks not run:
- Re-running c01 inside `python:3.15-slim`: Docker Hub returned `429 Too Many Requests`. I used the host Python instead; the script's output does not depend on the version.
- Visual inspection of the two SVG diagrams beyond the text they contain.

## Summary
1 critical, 5 major, 10 minor.

The page is accurate on almost everything the brief flagged:
- Scrum Guide 2020 accountabilities, events, timeboxes, artefacts and commitments;
- the Kanban Guide's date, practices and four measures;
- Little's law arithmetic and the capture;
- INVEST and Given/When/Then;
- SAFe terms and versioning, including AI-Native and Core SAFe;
- the GOV.UK phases, assessments and the 14 points;
- every cost figure.

The capture matches its file and rebuilds from the seeded data. The bank is mechanically clean, and its keyboard runs pass.

The findings:
- **Critical:** the page credits Royce with the word "waterfall", which his paper never uses.
- **Major:**
  - the page undersells the Kanban Guide's definition of workflow, presenting the service level expectation as optional and leaving out WIP control;
  - one Security acceptance-criteria example contradicts the canonical data model;
  - threat modelling is pointed at P04, but P06-T04 teaches it;
  - one Applied question (Q83) has a contestable key;
  - one misconception restates the velocity failure card.
- **Minor:** one internal number slip ("Two days of the spike"), two near-duplicate distractor pairs, a missing back-reference to P01-T01's Little's law, and some small wording and register-date issues.

## Findings

### C1 (critical): "waterfall" was not Royce's word
- **Where:** page §01, "Waterfall and its gates", first paragraph.
- **Quoted:** "The name comes from a 1970 paper by Winston Royce, which, often forgotten, described the pure sequence as risky and recommended feedback between the steps."
- **Problem:** Royce's paper never uses the word "waterfall". The model is attributed to his paper, but the name came later; the earliest known use is Bell and Thayer, 1976. A learner would repeat this false attribution. The build log repeats it in its scope line, "(Royce, 1970)". The bank's Q7 explanation is worded correctly ("often cited as the origin of waterfall").
- **Evidence:** Wikipedia, Winston W. Royce: Royce proposed several approaches "though never using the term waterfall"; the earliest use "may have been in a 1976 paper by Bell and Thayer". The Waterfall model article says the same. https://en.wikipedia.org/wiki/Winston_W._Royce, https://en.wikipedia.org/wiki/Waterfall_model
- **Fix:** "The name comes from a 1970 paper by Winston Royce, which, often forgotten, described the pure sequence as risky" → "The model is usually traced to a 1970 paper by Winston Royce, which never uses the word "waterfall" (the name came later) and, often forgotten, described the pure sequence as risky".

### M1 (major): Kanban definition of workflow is incomplete, and the SLE is presented as optional
- **Where:** page §01, Kanban, first paragraph and the paragraph after the measures list.
- **Quoted:**
  - "The team writes down its definition of workflow: what an item is, when it counts as started and finished, the states between, and the policies for moving between them."
  - "A team can also publish a service level expectation (SLE)…"
- **Problem:** The Kanban Guide (May 2025) says members "must create their DoW using all of the following elements". There are six: work item units, start and finish points, defined states, **WIP control**, flow policies and **an SLE**. The page leaves out WIP control (it teaches WIP limits separately, so that part is mostly a matter of order). It also makes the SLE sound optional. The register row for this guide says correctly that the DoW "includes a service level expectation", so the page and its own register disagree. The bank's Q40 explanation ("Also the states, the WIP controls and the policies") is right, but the page it cites does not teach it.
- **Evidence:** https://kanbanguides.org/the-kanban-guide/ (v2025.5, fetched 15 December 2026).
- **Fix:**
  - "…the states between, and the policies for moving between them." → "…the states between, how WIP will be controlled, the policies for moving between states, and a service level expectation."
  - "A team can also publish a service level expectation (SLE), such as…" → "The definition of workflow also includes a service level expectation (SLE), such as…"

### M2 (major): Security acceptance-criteria example contradicts the RVW data model
- **Where:** page §09, Security.
- **Quoted:** "Given a reading 100 times the previous one, Then it is held for review"
- **Problems:**
  - Readings are cumulative registers in litres (`register_litres`). "100 times the previous one" would compare two cumulative readings, which says nothing about use.
  - Data model rule 2 says high use (more than 2,000 litres a day since the previous reading) is "accepted but flagged `unusual` for review. It is not rejected." "Held for review" contradicts that.
  - The example has no When, so it does not follow the Given/When/Then form the page has just taught.
  - It is a validation rule, not an abuse case.
  - The build log says "the leak-alert example and the stories are consistent with `rvw_data_model.md`", and this example is not.
- **Evidence:** `project/claude/rvw_data_model.md` lines 21, 29 and 30.
- **Fix:** replace with a true abuse case in full Given/When/Then form, for example: "Given I am signed in as the customer for account 40012345, When I submit a reading for a meter that is not on my account, Then it is refused and the attempt is logged". Or keep a volume case consistent with the model: "Given the previous reading was 472,345 litres 30 days ago, When a reading of 572,345 litres is submitted, Then it is accepted and flagged unusual for review".

### M3 (major): threat modelling points at the wrong topic
- **Where:**
  - page §09: "threat modelling a new interface (working out how it could be attacked, P04)";
  - build log line 1537 (Defer list): "threat modelling (P04)".
- **Problem:** The syllabus teaches threat modelling in P06-T04 (Full), not P04.
- **Evidence:** `sa_curriculum.html`: "P06-T04 Full Threat modelling." No P04 topic covers it.
- **Fix:** "P04" → "P06-T04" on the page. A correction entry in the build log.

### M4 (major): bank Q83 has a contestable key
- **Where:** bank Q83 (Applied, `c-estimation`).
- **Quoted:** "The reference story is 3 points. A new one looks about twice as big, with more uncertainty. Which size fits the 1, 2, 3, 5, 8, 13 scale best?" Key: 8. Explanation: "About 6, rounded up for uncertainty."
- **Problem:** The page never teaches a rule to round up for uncertainty. It says only that the gaps widen as uncertainty grows. Twice 3 is 6, which is closer to 5 than to 8, so 5 (a distractor) is defensible. The keyed answer is not clearly the only correct option.
- **Fix:** either change the stem so that one answer is forced ("about two and a half times as big…" → 8, or "a little under twice as big…" → 5), or add the rule to page §01 Estimation: "when a size falls between two numbers, teams usually pick the larger, because the uncertainty is the reason it does not fit".

### M5 (major): a misconception restates the velocity failure card
- **Where:** page §12, misconception 2 ("Story points measure how long something takes"), against §06 card 1 ("Velocity keeps rising, but no more reaches users") and §01 Estimation.
- **Quoted:** "Converting them to hours, or comparing teams by them, turns them into a target and inflates them."
- **Problem:** This sentence is the failure card's mechanism ("Points became a target, compared across teams… sizes the same work larger"), and it also appears in §01. The brief counts a misconception that restates a failure card as a finding. The bank tests the same point four times (Q81, Q84, Q141 and Q178).
- **Fix:** keep the belief, and make the reality about what points really are: "They are a team's relative size, mixing effort, complexity and uncertainty: a 5 for one person may take a day and for another a week, and an uncertain 3 may take longer than a well-understood 5. Duration comes from the team's throughput, not from the points." Drop the inflation sentence.

### m1 (minor): "Two days of the spike" contradicts the spike's own timebox
- **Where:** page §04, last line of "Framing a spike and an enabler".
- **Quoted:** "Two days of the spike cost far less than a sprint…"
- **Problem:** The spike block says "Timebox: 3 days, 2 developers", and §09 says "two developers for three days, costs £3,300".
- **Fix:** "Two days of the spike" → "Three days of the spike".

### m2 (minor): Little's law reintroduced with no back-reference to P01-T01
- **Where:** page §01, "Little's law: why limiting work in progress shortens delivery".
- **Quoted:** "In 1961 John Little proved a relationship…"
- **Problem:** P01-T01 already teaches Little's law (queue depth and IOPS, with a hands-on check). The application to flow here is new, but the page presents the law as new, with no pointer back.
- **Fix:** add "(met in P01-T01 for disk queues)" after "a relationship".

### m3 (minor): Service Standard point 9 not in its current wording
- **Where:** page §01, Public sector.
- **Quoted:** "9 (create a secure service that protects users' privacy)"
- **Problem:** The current title is "Create a secure service which protects users' privacy". The brief asks for the current wording.
- **Evidence:** https://www.gov.uk/service-manual/service-standard (fetched 15 December 2026).
- **Fix:** "that" → "which".

### m4 (minor): the Scrum timebox sentence implies the Daily Scrum shrinks too
- **Where:** page §01, Scrum, events paragraph.
- **Quoted:** "each with a maximum length (a timebox) for a one-month sprint, shorter for shorter sprints."
- **Problem:** Shorter sprints shorten Planning, Review and Retrospective. The Daily Scrum is 15 minutes whatever the sprint length.
- **Fix:** "…shorter for shorter sprints" → "…the planning, review and retrospective timeboxes are usually shorter for shorter sprints".

### m5 (minor): the throughput figure 6.2 is 6.25 rounded half-to-even
- **Where:** page §01, capture c01, marker 2 ("50 items finished in 8 weeks: about 6 a week"), and the arithmetic in §04 (6.2 × 2, 30 ÷ 6.2).
- **Problem:** 50 ÷ 8 = 6.25 exactly. Python's `:.1f` prints 6.2 (round-half-to-even on an exact binary value), where schoolbook rounding gives 6.3. A learner who checks with a calculator will be puzzled. The conclusions are unchanged: 25.14 ÷ 6.25 = 4.02 weeks, and 6.25 × 2 = 12.5.
- **Evidence:** Python recomputation: throughput 6.25, WIP 25.142857, L/λ 4.0229.
- **Fix:** add to marker 2: "50 ÷ 8 = 6.25 exactly; Python prints it as 6.2". Alternatively, print with two decimals and re-capture.

### m6 (minor): near-duplicate distractors in two questions
- **Where:**
  - Q21: "Everyone on the team except the testers and designers" / "Everyone except testers and designers";
  - Q96: "The path a change takes from development to production" / "The path from development to production".
- **Problem:** In each pair, two distractors say the same thing, so both questions effectively have three options. This is not caught by the exact-duplicate check.
- **Fix:** replace one distractor in each pair. For example, Q21: "Only people with 'developer' in their job title". Q96: "The budget set aside for technical debt".

### m7 (minor): overlapping questions in the bank
- **Where:** Q118 and Q138 (Kanban suits requests of varied size); Q37 and Q114 (cycle time against lead time); Q81, Q84, Q141 and Q178 (points become a target).
- **Problem:** The S8 rule is one question per testable point.
- **Fix:** drop or reword Q138, Q114 and one of Q84 or Q178.

### m8 (minor): register dates for the two announcements
- **Where:** `volatile_facts.html`, rows "GOV.UK Service Standard and service phases" and "SAFe versions and terms".
- **Quoted:**
  - "14 July 2026: GDS announced it will rework the standard…"
  - "AI-Native SAFe released 23 June 2026"
- **Problems:**
  - The GDS announcement is the GDS blog post of 2 July 2026. 14 July is the date of the Civil Service World report.
  - Scaled Agile's post says AI-Native SAFe was unveiled on 16 June 2026. The blog post is dated 23 June.
  - The page's "July 2026" and "June 2026" are both correct.
- **Evidence:**
  - https://gds.blog.gov.uk/2026/07/02/evolving-the-service-standard-for-the-future-of-public-services/
  - https://www.civilserviceworld.com/news/article/gds-to-reinvent-service-standard-in-shift-from-a-static-assessment-to-living-system (dated 14 July 2026)
  - https://framework.scaledagile.com/blog/ai-native-safe-is-the-operating-model-for-the-ai-native-organization
- **Fix:**
  - "14 July 2026: GDS announced" → "2 July 2026 (GDS blog; reported by Civil Service World 14 July): GDS announced". Add the GDS blog as a source.
  - "released 23 June 2026" → "unveiled 16 June 2026 (blog 23 June)".

### m9 (minor): SAFe's team cadence called "sprints"
- **Where:** page §01, the "Lifecycles compared" table, SAFe column.
- **Quoted:** "The Planning Interval (8–12 weeks), then sprints"
- **Problem:** SAFe's team timebox is the **iteration**. Since the page names SAFe terms at Awareness level (ART, PI, RTE), the learner should meet the term a train actually uses.
- **Fix:** "then sprints" → "then iterations (SAFe's word for sprints)". Similarly, "within teams' sprints" → "within teams' iterations".

### m10 (minor): RVW consistency and first-use gaps
- **Meter replacements across T02 and T03:** P02-T02's pull request says "37 replacements last month went to manual review", while T03 §04 says engineers "replace about 900 meters a month" and every new meter's first readings "are rejected". These can be reconciled, but read side by side they disagree. Fix in T03: "…until then, the new meter's first readings are rejected as impossibly low" → "…until then, a new meter's first reading can be rejected as impossibly low and sent to manual review". Or drop the 900.
- **"As the billing system, I want…" (§04 story 2):** a system as the user contradicts the page's own definition ("something a user needs, written from their point of view"). Fix: "As a billing officer, I want a replaced meter's first reading accepted…, so that the customer is not sent an estimate".
- **First use, no gloss:** "Product Goal" (§01, Scrum artefacts) and "Product Management" (the comparison table's SAFe roles). Suggested glosses: "a Product Goal (the long-term objective the backlog works towards)" and "Product Management (who owns the train's backlog of features)".

## Judgement calls
- **Little's law conditions.** The page states only "stable" and "averages over a period". I recommend adding one sentence of the practical conditions: items arriving at about the rate they leave, WIP about the same at the start and end of the window, the same units throughout, and items that start eventually finishing. The lab data meets them: 48 arrivals against 50 departures, and WIP 27 at the start of the window and 24 at the end. Stating them would let marker 5's "edge of the window" explanation rest on something the learner has been told.
- **The "small groups don't need SAFe" lesson appears three times:** §01 ("a team of 30 does not need a train"), the §05 worked decision (24 people), and the §07 "Framework first" anti-pattern (30 people). These are distinct in form, but the anti-pattern's group size (30) is almost the same as §01's. I recommend a different angle for the anti-pattern, such as a 120-person group adopting the full portfolio layer before its trains run well, or at least a different size.
- **D4 project and the data model.** Step 4's suggested exceptions include "a reading far too high". Under the data model that reading is *accepted and flagged unusual*, not rejected. Point learners to `rvw_data_model.md`'s validation rules in step 1, so that their Then clauses match the system they will build in T09.
- **Leak-alert scenario 2** (new meter, lower first reading, no alert). Under the data model, a replacement has a new serial and is never treated as a wrap, so no "jump" could arise in the first place. The scenario still works as a teaching example. Consider changing the When to "When the old meter's last reading and the new meter's first are both on my account", to make clear why an alert might wrongly fire.
- **Scrum Guide Expansion Pack.** Bank Q16 uses "The 2025 Expansion Pack" as a distractor, but the page never mentions it. One clause on the page ("community additions such as the 2025 Scrum Guide Expansion Pack are not the official guide") would make the distractor fair and protect the learner from a common confusion.

## Checked and fine
- **Scrum.** The November 2020 guide is still current. A scrum.org post of 2 October 2026 calls 2020 "the latest version", and no new version has been announced.
- **Scrum Guide content.** Accountabilities (Product Owner, Developers, Scrum Master), team typically 10 or fewer, Sprint of one month or less, the Sprint containing the other events, timeboxes 8 h, 15 min, 4 h and 3 h, artefacts and commitments (Product Goal, Sprint Goal, Definition of Done), and story points, user stories and the DoR not being in the guide.
- **Kanban.** The Kanban Guide May 2025 (v2025.5) is the latest. Its three practices and four measures (WIP, throughput, cycle time, work item age) are quoted correctly, and lead time is correctly described as a common addition outside the guide.
- **Little's law.** 1961, John Little, and the formula and its rearrangement. 25.1 ÷ 6.2 = 4.0; 29.3 days = 4.2 weeks; 6.2 × 2 = 12.4, so a limit of 12; 30 ÷ 6.2 = 4.8. Work item ages 41, 38 and 37 days are correct for 29 November.
- **Capture c01.** Byte match with its file; the 85th percentile of 48 days reproduces; the data is disclosed as illustrative on the page and in the log.
- **Stories.** INVEST (Bill Wake, 2003), story form, splitting patterns, Given/When/Then and BDD.
- **Definitions of done and ready.** The DoD as the Increment's commitment, and the DoR not in the guide.
- **Estimation.** Story points, planning poker and velocity, the description of their abuse, and the throughput forecast.
- **SAFe.** ART typically 50–125 (SAFe ART page); PI planning two days, every 8–12 weeks, led by the RTE (SAFe PI Planning page); the role name System Architect.
- **SAFe versioning.** No version numbers any more, courseware dated "2026.03", 6.0 released March 2023, and AI-Native SAFe alongside Core SAFe in June 2026 (Scaled Agile release FAQs and blog).
- **GOV.UK.** The phases discovery, alpha, private and public beta, live and retirement; assessments at the end of alpha, before public beta and before live; 14 points, with points 7, 11, 12, 13 and 14 correctly named; the July 2026 "living system" announcement with no date given; spend control can make an assessment a condition.
- **Costs and people-time.** 8 × £550 × 10 = £44,000; 2 × 3 × £550 = £3,300; 100 × 2 × £550 = £110,000; 24 × 3 = 72 person-hours; 30 × 2 = 60 person-days. The day rate is labelled illustrative.
- **Python.** Python 3.15.3 (8 December 2026) agrees with python.org.
- **Template and length.** Sections 01–12 in order, ending at Common misconceptions, with no build footer; 4,881 words. Prerequisite P02-T02. Every link and anchor resolves. P02-T07, P07-T06, P05-T15 and the P05 pointer for ADRs are correct.
- **Scope.** Every "In" item in plan §6 and the syllabus entry is covered. Nothing from P05 governance or ITIL is taught.
- **D4 project.** 45 minutes (the step times sum to 45), £0, five stories, INVEST table, Given/When/Then, DoD, relative sizing with a reference of 2, `docs/stories.md` through a pull request. It matches the plan, and it is disclosed as not executed.
- **Bank mechanics.**
  - Counts: 178 questions (R147, A19, J12), matching the hero.
  - Answer spread: A45, B45, C44, D44.
  - Options: no correct option longer than the longest distractor by more than 3 characters; no exact duplicates.
  - Anchors: all 33 exist on the page.
  - Applied questions: every one re-solved (Q42, Q43, Q49–Q52, Q82, Q95, Q129, Q132, Q139, Q143, Q152, Q162, Q163 and others), and every key correct apart from M4. Applied numbers differ from the page's.
  - Keyboard runs: pass at 1440 px, at 390 px and with storage blocked.
- **Distinctness.** No P01 or P02-T01/T02 page repeats the failure cards, anti-patterns, scenarios or misconceptions; the only overlap is P01-T01's Little's law (m2).

---

## Review: P02-T04 Python fundamentals

Reviewer: fresh agent, 15 December 2026. Read-only on the repository (`git status` clean). All runs were done on copies under `/home/claude/review/work/t04/`.

Files reviewed (SHA-256, first 16 hex characters):
- `project/p02/p02-t04-python-fundamentals.html`: d2fd79045b60f010…
- `project/p02/p02-t04-python-fundamentals-questions.html`: 483a13ca379b161a…
- `labs/p02-t04/lab/money.py`: 6dfb621460501e33…
- `labs/p02-t04/lab/tour.py`: 1e0a42b16fbcf450…
- `labs/p02-t04/lab/capture.sh`: 4cb188bd8187a68a…
- `labs/p02-t04/lab/rvw-tools/rvw_tools/usage.py`: 650c6c6ce444967a…
- `labs/p02-t04/key/rvw_tools/check.py`: 7fcee034ff6400cc…
- `labs/p02-t04/bank/questions.py`: f447ada00f1d7753…
- `project/volatile_facts.html`: aa50086d1acb6687…
- `project/claude/rvw_data_model.md`: 8a1e7d1fb81499be…
- Also read: build log entries for P02-T04 (lines 1594–1670), build plan §5–§6, the curriculum's P02.2 entry and S8.

**Checks run**
- Re-ran `lab/capture.sh` in `python:3.15-slim` (digest b70a7fb3…, uid 1001, `UV_LINK_MODE=copy`, network on). Captures c01–c05 reproduce byte for byte, apart from uv's timing lines. c06 differs only in its timings (10.98 s, 1.05 s, 0.13 s).
- Compared every page code block with its capture or source file after removing the markers: c01–c07, `usage.py`, `pyproject.toml` and `readings_sample.csv` all match exactly.
- Recomputed every worked figure in Python 3.15.3.
- Ran the hands-on project's steps (venv, `pip install -e .`, the key on the sample file, on the first three rows, on a missing file and on a meter-replacement file).
- Ran the learner's start command exactly as printed.
- Checked uv link-mode behaviour (inode link counts), the `uv init` flags and how tabulate formats a Decimal.
- Ran Ruff's default rules on a mutable default argument.
- Checked live sources: PyPI JSON (pip 26.3/26.3.1 and their provenance, uv 0.13.15, pip-tools 7.7.0, tabulate 0.10.0), the python.org release API (3.15.3 and 3.14.11, both 8 Dec 2026), the pip 25.1 and 26.1 announcements, and NCSC's Cyber Essentials v3.3 requirements PDF.
- Ran `tools/wordcount.py` (4,330 words).
- Checked that links and anchors resolve, the bank's A–D spread, option lengths and duplicates, and that bank anchors exist on the page.
- Ran the lab's `render.py` (1440 px and 390 px) and `bank_test.py` (keyboard runs at 1440 px, at 390 px and with storage blocked): no errors, no horizontal scroll, 186 answered.

**Checks not run**
- A visual inspection of the diagram. Only the script checks were run.
- A full first-use audit of every option inside every capture. I sampled them (see m4).

## Summary
3 critical, 8 major, 10 minor.

**Strengths:**
- The page is solid and well built. Every capture matches its file and reproduces.
- The usage tool and the project key behave exactly as shown.
- D3 is honoured: venv and pip are the main path, uv is taught in full and a comparison table is included.
- Most arithmetic is right.

**Critical problems:**
- **C1:** The bill example states a float result that Python does not produce.
- **C2:** The warm-cache uv result is explained by hard-linking, but the lab forces copy mode. The bank keys the same wrong reason.
- **C3:** The learner's start command does not put `~/.local/bin` on `PATH`, so `pip install --user uv && uv --version` fails with "command not found". The uv capture cannot be followed as printed.

**Major problems:**
- Decimal's default banker's rounding (ROUND_HALF_EVEN) is never taught, and `usage.py` itself relies on that unstated default.
- The meter-replacement rule is missing from the project, and its sample data cannot catch a solution that gets it wrong.
- Two misconceptions restate items on the same page.
- One scenario and one misconception repeat P02-T01.
- The `.python-version` explanation contradicts its own capture.
- The `sum()` line in c02 is left unexplained and undercuts the lesson.
- Two bank questions test the same point.
- There are gaps in the register.

## Findings

### C1 (critical): The float result in the bill example is wrong
- **Where:** page §04, "Calculating a charge exactly" (`ex-bill`), the paragraph after the table.
- **Quoted:** "With floats, the same sum is 27.744300000000003 before rounding"
- **Problem:** Python does not produce that value. Every natural way of writing this calculation in floats prints `27.7443`. The page tells the learner something false about the output and presents it as fact.
- **Evidence:** In `python:3.15-slim`:
  - `9.000*2.0417+30*0.3123` gives `27.7443`.
  - `2.0417*9+0.3123*30` gives `27.7443`.
  - `18.3753+9.369` gives `27.7443`.
  - Only an accumulating loop differs: adding 0.3123 thirty times onto 9×2.0417 gives `27.744300000000013`, and adding the daily charges first gives `27.74430000000001`.
  - The build log (line 1607) records only the Decimal figures. Nothing in `labs/p02-t04/` computes the float value.
- **Fix:** "With floats, the same sum is 27.744300000000003 before rounding: harmless here, but a value that sits exactly on a half-penny can round the wrong way" → "With floats this sum happens to print as 27.7443, but adding the 30 daily standing charges one by one gives 27.74430000000001, and a value that should sit exactly on a half-penny can land on the wrong side of it: `round(1.005, 2)` is 1.0, because the float nearest 1.005 is slightly below it, while `Decimal("1.005").quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)` is 1.01." I verified these values. Add the line to `money.py` and capture it if you want it shown as output.

### C2 (critical): The warm-cache uv speed is explained by hard links, but the lab copies
- **Where:**
  - Page §01, `c-uv`, c06 marker 3.
  - Bank Q113.
- **Quoted:**
  - Page: "uv, warm cache | Under a quarter of a second: uv links packages from its cache instead of copying them again"
  - Q113: "Why was uv fastest of all on the warm run?" is keyed "It links packages from its cache".
- **Problem:** The capture was taken with `UV_LINK_MODE=copy`. The README and the page's own start command set it, and its stated purpose is to stop the "failed to hardlink" warning. The project (`/work/speed` on a bind mount) and the cache (`/tmp/learner/.cache`) are also on different file systems, where hard links are impossible anyway. So the warm run *copied* the files. It was fast because nothing was downloaded, built or unpacked again. The explanation and the keyed answer are both false for this capture.
- **Evidence:**
  - In the image with uv 0.13.15, without `UV_LINK_MODE` on one file system, the stat link count of `site-packages/tabulate/__init__.py` is 2 (hard link).
  - With `UV_LINK_MODE=copy` the count is 1 (copy).
  - `uv help pip install`: "--link-mode … copy: Copy packages from the source into the destination … [env: UV_LINK_MODE=]". It also says: "Defaults to `clone` (also known as Copy-on-Write) on macOS and Linux".
- **Fix:**
  - Page: → "Under a quarter of a second: the packages were already downloaded and unpacked in uv's cache, so uv only had to place them in `.venv`. It normally clones or hard-links them; in this lab it copied them (`UV_LINK_MODE=copy`) and was still this fast."
  - Q113 correct option: → "Its cache already holds the unpacked packages".
  - Add the warm-cache row of the comparison table as needed.

### C3 (critical): The learner's start command cannot run the uv capture
- **Where:** page §01, `c-lab`, "Start the lab", and c05's first command.
- **Quoted:**
  - Start command: `docker run --rm -it --user "$(id -u):$(id -g)" -e HOME=/tmp/me -e UV_LINK_MODE=copy -v "$PWD:/work" -w /work python:3.15-slim bash`
  - c05: `$ pip install --user -q uv==0.13.15 && uv --version`
- **Problem:** `pip install --user` puts `uv` in `$HOME/.local/bin`, which is not on `PATH` in `python:3.15-slim`. A learner following the page gets `uv: command not found`, and every uv step after it fails. The build used a different `PATH`: the README says "`PATH` including `$HOME/.local/bin`". The page does not disclose that; it discloses only the proxy.
- **Evidence:** I ran the page's exact start command and then the c05 command. Output: `PATH=/usr/local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin`, then `bash: line 1: uv: command not found`, exit 127.
- **Fix:** Add `-e PATH=/tmp/me/.local/bin:/usr/local/bin:/usr/bin:/bin` to the start command and gloss it in the sentence that follows: "PATH adds the folder where `pip install --user` puts commands such as uv". Alternatively, change c05 to `python3 -m uv`. Also mention that, without `PIP_DISABLE_PIP_VERSION_CHECK=1`, the learner will see pip's "A new release of pip is available: 26.3 -> 26.3.1" notice.

### M1 (major): Half-up against banker's rounding is not taught, and `usage.py` breaks the page's own rule
- **Where:**
  - Page §01 `c-decimal` (c02 marker 5 and the "practical rule" paragraph).
  - `usage.py` line `return (Decimal(used) / days).quantize(Decimal("0.1"))` and marker 6.
  - §04 `ex-bill`.
- **Quoted:**
  - "Round once, at a stated point, with a stated rule."
  - Marker 6: "The result is rounded to a tenth of a litre".
- **Problem:**
  - The page never says that `Decimal.quantize` without `rounding=` uses the context default, ROUND_HALF_EVEN (banker's rounding). Banker's rounding is mentioned only for float `round()`, in the supplier table.
  - The page's own `usage.py` calls `quantize` with no rule, so it silently uses banker's rounding. That is exactly what the page tells the learner not to do.
  - Neither example shows the two rules disagreeing. In c02, 64.31355 rounds to 64.31 under both rules; in §04, 27.7443 rounds to 27.74 under both. The learner never sees why naming the rule matters.
  - The brief and the plan ("one stated rounding rule") make this central to the Decimal section.
- **Evidence:** `getcontext().rounding` gives `ROUND_HALF_EVEN`. `Decimal("0.125").quantize(Decimal("0.01"))` gives `0.12`, while with `rounding=ROUND_HALF_UP` it gives `0.13`. Both roundings of 64.3135500 give 64.31.
- **Fix:**
  - In `usage.py`, use `.quantize(Decimal("0.1"), rounding=ROUND_HALF_UP)` and import `ROUND_HALF_UP`, or say explicitly that the default is acceptable for a display average. Then recapture c03–c05; the outputs do not change.
  - Add to the "practical rule" paragraph: "`quantize` without `rounding=` uses the decimal context's default, ROUND_HALF_EVEN ('banker's rounding': a 5 rounds to the even neighbour, so 0.125 → 0.12 and 0.135 → 0.14). Tariffs usually say half up (0.125 → 0.13). Always pass the rule."
  - Add one `money.py` line that shows both rules on a half-penny value.

### M2 (major): The meter-replacement rule is missing from the project, and the sample cannot catch a wrong solution
- **Where:** page §10, the rule list; `readings_sample.csv`; c07.
- **Quoted:** "a reading is not lower than the previous valid reading for the same meter. (Ignore register wrap-around for v0.)"
- **Problem:**
  - `rvw_data_model.md` rule 1 says "A replaced meter is a different serial, so it never counts as a wrap", and "A replacement starts a new register at 0". Plan §5.1 states the rule as "no reading lower than the last, unless the meter has been replaced".
  - The page never mentions replacement. The sample has no account with two meters, so a learner who tracks "previous reading" by `account_number` (a natural slip, since the bill is per account) gets exactly the expected output. That learner would then reject every first reading after a meter swap in production.
- **Evidence:**
  - The key (`check.py`) tracks by serial and passes a replacement row: account 40012346 reading 118,200 on RV22000001, then 350 on RV26000009, gives "all 2 rows valid", exit 0.
  - Changing the dictionary key to the account number would still reproduce c07 exactly, because no sample row exercises the rule.
- **Fix:**
  - Add after the rule: "A replaced meter has a new serial and starts again near 0; compare each reading only with earlier readings of the same `meter_serial`, never of the same account."
  - Add a valid replacement row to the sample, e.g. `40012346,RV26000009,350,2026-12-01T10:00:00Z`, re-run the key and recapture c07. The expected text becomes "6 of 11 rows invalid".
  - Add one bank question on it.

### M3 (major): Two misconceptions restate items on the same page
- **Where:** §12 misconceptions 3 and 4, against §06 `f-float` and §07 "Hints as checks".
- **Quoted:**
  - Misconception 3: "Floats are fine for money if you round at the end." Reality: "values that should sit exactly on a rounding boundary can fall either side of it".
  - Card `f-float`: "The report sums charges as floats and rounds at the end … values that should land exactly on a half-penny land just above or below it".
  - Misconception 4: "Type hints make Python check types when the program runs."
  - Anti-pattern: "Assumption: the function is annotated register_litres: int, so bad data cannot reach it. … Python does not check hints at run time."
- **Problem:** Each pair teaches the same lesson in near-identical words. The brief (§6) treats this as a finding.
- **Fix:** Replace both misconceptions with new ones from untested ground on the page. Candidates:
  - "`pip freeze` lists only what my code imports". Reality: it lists every installed package, including indirect ones and tools.
  - "`is` and `==` are interchangeable for strings and numbers". Reality: `is` tests identity; small-value caching makes it appear to work.
  - "Activating a venv is needed for it to work". Reality: calling `.venv/bin/python` directly is enough; activation only changes `PATH`.
  - "A uv project needs uv to install". This one is already covered by misconception 5, so avoid it.

### M4 (major): A scenario and a misconception repeat P02-T01
- **Where:**
  - §11 Insurance scenario, "The audit finding nobody planned for", and §03's first question.
  - §12 misconception 4.
- **Quoted:**
  - T04: "the jobs ran on a Python version that had reached its end of support … The audit recorded unsupported software". Lesson: "a Python version is a dependency with an end date".
  - T04 §03: "Which Python version does it run on, and until when is that supported?"
- **Problem:**
  - P02-T01 already teaches this. Its §02 has "an inherited portal on a runtime that went out of support last month and now fails an assessment". Its §03 asks "What runtime and version does this need, and until when is that version supported?" Its council scenario has "the council's Cyber Essentials assessment flagged the unsupported runtime".
  - P02-T01's misconception "TypeScript's types protect the program while it runs. Reality: Types are checked by tsc and then erased" is the same lesson as T04's misconception 4.
  - The build log says the local-government scenario was swapped for distinctness, but the insurance scenario keeps the lesson of the scenario it replaced.
- **Evidence:** text extracted from `project/p02/p02-t01-programs-languages-and-runtimes.html` (§02, §03, the "Public sector" scenario and misconceptions).
- **Fix:**
  - Give the insurance scenario a different lesson. For example, the upgrade was blocked because its dependencies were pinned without a lock or tests, so nobody knew which of the four library changes broke the jobs. Lesson: pinned versions without tests and a lock file turn a routine upgrade into an investigation.
  - Or replace the scenario with a Decimal or rounding case from another sector.
  - Make §03's first question point back to P02-T01 rather than restating it.

### M5 (major): The `.python-version` explanation contradicts its capture
- **Where:**
  - Page §01 `c-uv`, c05 marker 4.
  - Bank Q107.
- **Quoted:**
  - Marker 4: ".python-version | The Python version the project uses, set by uv python pin"
  - Q107: "What sets .python-version in a uv project?" is keyed "uv python pin".
- **Problem:** In c05, `.python-version` exists before any pin: `uv init` created it. The later `uv python pin 3.14` failed and changed nothing. The learner is told the opposite of what the capture shows.
- **Evidence:**
  - `uv init x` in uv 0.13.15 creates `x/.python-version` containing `3.15`.
  - `uv init --help` lists `--no-pin-python  Do not create a .python-version file for the project`.
  - Q107's distractor `uv init --lock` is not a valid flag: uv prints an error and points to `--help`.
- **Fix:**
  - Marker 4 → "Written by `uv init` (here 3.15, the interpreter it found); `uv python pin` changes it".
  - Q107 → stem "Which command wrote .python-version in the capture?", key "uv init", distractors "uv add", "uv lock", "uv run".

### M6 (major): The `sum()` line in c02 is unexplained and undercuts the float lesson
- **Where:** page §01 `c-decimal`, c02, line 3 (no marker).
- **Quoted:** "float  sum of ten 0.1  = 1.0"
- **Problem:**
  - The capture shows a float sum coming out exactly right, with no comment. A learner can reasonably conclude that the errors cancel out.
  - It comes out right because `sum()` has used compensated (Neumaier) summation for floats since Python 3.12. A plain loop, which is the pattern of the supplier script in §04, gives 0.9999999999999999.
  - The line therefore contradicts the section's message unless it is explained.
- **Evidence:** In Python 3.15.3, the loop `t=0.0; for _ in range(10): t=t+0.1` gives `0.9999999999999999`, while `sum([0.1]*10)` gives `1.0`.
- **Fix:**
  - Add a loop line to `money.py`: `float  ten 0.1 in a loop = 0.9999999999999999`.
  - Add a marker: "`sum()` has corrected float rounding since Python 3.12, so it gets 1.0; a loop that adds one value at a time, as most code does, does not. Do not rely on either for money."

### M7 (major): Two bank questions test the same point, and one reuses the page's numbers
- **Where:** bank Q144 and Q146 (§05 `decision`).
- **Quoted:**
  - Q144: "Until when is Python 3.15 supported?" is keyed "October 2031".
  - Q146: "A version supported for five years is released in October 2026. When does support end?" is keyed "October 2031".
- **Problem:** The two questions test the same point with the same figure, which breaks S8's "no question that restates another". Q146 is labelled Applied but uses the page's own numbers (3.15, October 2026, October 2031), which breaks S8 and plan §4 ("Applied numbers differ from the page's").
- **Fix:** Change Q146 to: "Python 3.16 is due in October 2027 with five years of support. A service starts on it in March 2028; how many years of fixes remain?" Key "About 4½ years (to October 2032)". Distractors: "5 years", "About 3½ years", "About 5½ years".

### M8 (major): The register is missing rows and has stale details
- **Where:** `volatile_facts.html`, and the page facts in §01, §05, §09 and §12.
- **Problems:**
  - **Cyber Essentials:** the row's "Used in" is "P01-T03; P01-T07; P01-T08; P02-T01". P02-T04 is missing, although §09 cites the scheme with "(register)" and bank Q170 tests it.
  - **Python 3.14:** §05 says "3.14 until October 2030", but the Python row gives no 3.14 end date. It says only "3.14 in bugfix".
  - **Ruff:** a product named in §01 ("Ruff, also from Astral, … is common in new projects", and bank Q74) has no row.
  - **mypy and setuptools:** both are named (setuptools with a version range, `setuptools>=80`) and neither has a row. PyPI has setuptools 84.2.1 today.
  - **pylock.toml:** the "pip and pip-tools" row says "26.1 (April 2026) added experimental support for reading and installing lock files". It omits that experimental writing of `pylock.toml` (`pip lock`) arrived in pip 25.1 in April 2025. See m1.
  - **pip attestations:** the claim "pip 26.3 is one" (§09, an attestation) is correct but has no row. PyPI's simple API lists provenance for `pip-26.3-py3-none-any.whl`.
- **Fix:**
  - Add P02-T04 to the Cyber Essentials row's "Used in".
  - Add "3.14 supported to October 2030" to the Python row.
  - Add a "Python code-quality tools" row: Ruff 0.17.7 (checked in the lab image today, default rules include B006 and E722), mypy (current version) and setuptools 84.2.1.
  - Add "pip 26.3 files carry PyPI provenance attestations" to the pip row.
  - Correct the `pylock.toml` history as in m1.

### m1 (minor): The date for pip's `pylock.toml` support is wrong
- **Where:**
  - Page §01 `c-venv`.
  - Bank Q98 explanation.
  - The register's pip row.
- **Quoted:**
  - Page: "pylock.toml, which pip began to support experimentally in 2026".
  - Q98: "pip began experimental support in 2026."
- **Problem:** pip 25.1 (April 2025) added the experimental `pip lock` command, which writes `pylock.toml`. pip 26.1 (26 April 2026) added experimental support for installing from it with `-r`.
- **Evidence:**
  - sichard.ca, "What's new in pip 25.1": "The `pip lock` command has been added to create a `pylock.toml` … The command is experimental … Installing from a lockfile is unsupported".
  - discuss.python.org, pip 26.1 announcement: "experimental support for pylock.toml files as a requirements source".
- **Fix:** → "which pip can write experimentally (`pip lock`, since pip 25.1 in 2025) and, since pip 26.1 in April 2026, install from".

### m2 (minor): "Exactly" overstates what Decimal does
- **Where:** page §01, c02 marker 3.
- **Quoted:** "The decimal module does arithmetic in base 10, exactly"
- **Problem:** Decimal works to the context precision (28 significant digits by default), and division still rounds. For example, `Decimal(1)/3` is not exact. `usage.py` divides.
- **Fix:** → "does arithmetic in base 10, so values such as 1.10 are held exactly; division can still need rounding (to 28 significant digits by default), which is why a rule is stated".

### m3 (minor): Naive against aware: "raises an error" is only half true
- **Where:**
  - Page §01, the dates paragraph.
  - Bank Q30.
- **Quoted:** "Mixing naive and aware values raises an error"
- **Problem:** Ordering comparisons and subtraction raise `TypeError`, but `==` silently returns `False`, which is a subtle bug source.
- **Evidence:** `aware == naive` gives `False`, while `aware < naive` raises "TypeError: can't compare offset-naive and offset-aware datetimes".
- **Fix:** → "Ordering or subtracting naive and aware values raises an error, a useful warning; testing them for equality does not: it is simply False."
- **Q30:** change the stem to "…orders (<) a naive and an aware datetime?"

### m4 (minor): First-use gaps in reading order
- **Where:** §01.
- **Problems:**
  - "pip 26.3 included" (the lab paragraph) comes before pip is defined in `c-venv`.
  - "stops a uv warning" uses uv before it is introduced in `c-uv`.
  - "Ruff, also from Astral" (`c-style`) comes before Astral is introduced ("uv, from the company Astral", `c-uv`), so "also" refers back to nothing.
  - In captures, these are not glossed: `uv_build` (c05 `pyproject.toml`), `sdist` (`uv.lock` line), `--no-project` and `uv python list --only-installed` (c05), `uv venv`, `uv cache clean` and `time` (c06).
  - "standard library" (`usage.py` marker 1) is not glossed.
- **Fix:**
  - Gloss pip and uv in the lab paragraph: "pip, Python's package installer; uv, a faster alternative explained later in this section".
  - Move "from Astral, which also makes uv (below)" into the Ruff sentence.
  - Add short glosses to the c05 and c06 marker tables.

### m5 (minor): The display path sends Decimal through float and breaks the data model's 3-decimal display rule
- **Where:** `usage.py`, the `tabulate(rows…)` call; c03, c04 and c05 output "To    2026-12-01          560".
- **Problem:**
  - `rvw_data_model.md` says registers are "Shown to customers as m³ to 3 decimal places".
  - `Decimal(560000)/1000` is `Decimal('560')`.
  - tabulate's default number formatting also converts Decimals to float. `tabulate([[Decimal("560.000"), Decimal("472.3450000000000001")]])` prints `560  472.345`, so even a correctly quantized value loses its places and digits.
  - The page's "never float" message is therefore undermined in its own example, though harmlessly.
- **Fix:** Format before tabulating, e.g. `f"{Decimal(litres) / 1000:.3f}"`, or pass `disable_numparse=True` with string values. Recapture so the output shows "560.000".

### m6 (minor): c02's charge line has no stated inputs and does not show a rounding difference
- **Where:** §01, c02 lines "Charge = 64.3135500" and "Charge, rounded to 1p = 64.31".
- **Problem:** The page never shows `money.py`'s source or says the line is £2.0417 × 31.500 m³, so the learner cannot read the line. Rounding 64.31355 gives 64.31 under half up and under half even alike, so the "stated rule" shows nothing. See M1.
- **Fix:** Label the line in `money.py` ("Charge 31.500 m³ × £2.0417 =") or explain it in marker 5. Pair this with M1's half-penny line.

### m7 (minor): The comparison table drops `--require-hashes`
- **Where:** §01, comparison table, "What a pipeline needs".
- **Quoted:** "Python, then pip install -r requirements.txt"
- **Problem:** The paragraph above prescribes `.venv/bin/pip install --require-hashes -r requirements.txt`, so the table understates the pip routine it compares.
- **Fix:** → "Python, then `pip install --require-hashes -r requirements.txt` in a venv".

### m8 (minor): The sample readings disagree with the data model's sample data
- **Where:** §01 (`usage.py` runs) and §10 `readings_sample.csv`: "40012345,RV23104567,472345,2026-11-01T08:10:00Z".
- **Problem:** `rvw_data_model.md` defines account 40012345's 40th reading, 472,345 litres, as part of the series from 31 January 2023, 30 days apart. That puts it on 15 April 2026, the end of the sample. The page dates the same register value 1 November 2026. Volumes are consistent at 300 litres a day; the dates are not.
- **Evidence:** `date(2023,1,31) + timedelta(days=39*30)` gives `2026-04-15`, and `100000+12345+9000*40` gives `472345`.
- **Fix:** Either note that the project's file is a separate small sample, not the generated data set, or shift the dates to 2026-03-16, 2026-04-15 and 2026-05-15.

### m9 (minor): c03 hides a warning the learner will see
- **Where:** §01 c03, `pip install -e . 2>&1 | tail -n 1`; §10, step 1 (`pip install -e .`).
- **Problem:** The learner who runs `pip install -e .` without `| tail` sees setuptools' "BuildBackendWarning: Editable installation … Please be careful with folders in your working directory with the same name as your package" block. The page never mentions it, and a learner may think the install failed.
- **Evidence:** reproduced in the image.
- **Fix:** Add to c03 marker 4: "pip also prints a setuptools warning about editable installs; it is harmless here".

### m10 (minor): The wording on P02-T11 overstates what it builds
- **Where:** §02.
- **Quoted:** "AI roles in particular expect a working prototype from a candidate (P02-T11 builds one)"
- **Problem:** The syllabus outcome for P02-T11 is "Produce a feature with an assistant and a review record", which is not a standalone prototype.
- **Fix:** → "(P02-T11 adds a feature to rvw-tools with an assistant)".

## Judgement calls
- **Bank layer mix:** Recall 150, Applied 23, Judgement 13 (81% Recall). S8 sets no fixed split, and P02-T01 to T05 are similar (76–82%). It would still help to turn a few Recall items that only check capture trivia into Applied ones, for example Q01, Q04, Q148 and "how should the speed capture be treated". Candidates: reading `uv.lock` or `pip freeze` output, or predicting an exit code.
- **Higher-education scenario against P02-T01's `f-lock` card:** both teach "unrecorded dependencies make a result unreproducible". The scenario adds people and handover, so I would keep it, but sharpen its lesson towards "a second person who has run it".
- **Cyber Essentials wording:** "requires software, including language runtimes, to be supported" is right in substance. NCSC v3.3 defines software to include "interpreters … scripts, libraries". I recommend saying "interpreters and libraries", because the unsupported-library half is the more common real failure and fits §09's upgrade point.
- **The uv alternative in the project:** "(With uv instead: uv sync creates the venv, and uv run replaces activation.)" meets "the labs give both command sets" only thinly. One line with the exact commands (`uv sync`, `uv run python -m rvw_tools.check readings_sample.csv`) would satisfy D3 more clearly.
- **"Summarises it":** plan §5.2 says T04's tool "validates it and summarises it". The v0 summary is a count of invalid rows. That is acceptable, but the plan's wording could be aligned.

## Checked and fine
- **Captures:**
  - c01–c07 match their capture files exactly (markers removed, HTML unescaped).
  - `usage.py`, `pyproject.toml` and `readings_sample.csv` on the page equal the lab files.
  - Re-running `capture.sh` reproduces c01–c05 except uv's timings, and c06 apart from its timings.
  - Marker rows were checked against their lines.
- **Arithmetic:**
  - 9.000 × 2.0417 = 18.3753; 30 × 0.3123 = 9.3690; total 27.7443 → £27.74; rounding each line first gives 18.38 + 9.37 = £27.75.
  - 1.9 m × £0.01 = £19,000.
  - 2.0417 × 31.500 = 64.3135500 → 64.31.
  - (560,000 − 472,345)/30 = 2,921.8.
  - 14.46 − 2.02 = 12.44 s; 120 × 12.5 s = 25 min a day; × 250 days ≈ 104 h.
  - Bank applied items: Q130/131 (£15.02 against £15.01), 4 m³ × £2 = £8, 500,000 × 1p ≈ £5,000, 80 × 10 s ≈ 13 min, 2,500.0 litres a day with a WARNING, reversed dates give exit 1, `"RV23104567"[2:4]`, `len("m²".encode())` = 3, `add(x, seen=[])` returns [1, 2], 12.345 rounded half up = 12.35, `4*0.1` = 0.4.
- **Python behaviour:**
  - `fromisoformat` accepts a trailing Z.
  - `argparse` exits with 2 on wrong usage.
  - `logging` writes to stderr by default.
  - A dataclass's repr appears in the `--verbose` output.
  - `round()` on floats rounds half to even.
  - Ruff's default rules flag a mutable default (B006) and a bare `except:` (E722).
- **uv facts:**
  - `uv python pin` refuses a version outside `requires-python`.
  - uv prefers the Python it manages over the system's (the rvw-tools run chose 3.14.11).
  - `uv sync --locked`, `uv export` and `uv run` syncing first are all described correctly.
- **Current facts (live checks):**
  - Python 3.15.3 and 3.14.11, both 8 December 2026; 3.15 supported to October 2031 and 3.14 to October 2030 (five years).
  - Debian 13.8 and pip 26.3 in the image.
  - pip 26.3.1 on PyPI (10 December 2026).
  - uv 0.13.15 (12 December 2026).
  - pip-tools 7.7.0.
  - tabulate 0.10.0, uploaded 4 March 2026.
- **Hands-on project:**
  - The key reproduces c07 exactly (6 of 10 invalid, exit 1; first three rows valid, exit 0; missing file, exit 2).
  - The line numbers and rule checks match `rvw_data_model.md` (8-digit account starting with 4, RV and 8 digits, integer 0–99,999,999, UTC with Z, not in the future, not lower than the previous reading).
  - `pip install -e .` works with a `docs/` folder present, as left by P02-T03's project.
- **Scope:** every "In" item of plan §6 and the syllabus's P02-T04 entry is present, except the meter-replacement nuance (M2) and the half-even point (M1). "Defer" items are given as pointers only: testing (T07), HTTP (T06), formats (T05), validation library (T09), supply chain (P07-T06), observability (P07-T09).
- **Template and cross-references:**
  - Sections 01–12 are in order, the page ends at Common misconceptions, and there is no build footer.
  - 4,330 prose words, within the Working tier.
  - Prerequisites P02-T01, P01-T02 and P01-T03, and the page links resolve.
  - The cross-reference IDs exist in the curriculum: P01-T04, P01-T12, P01-T13, P02-T02 (the same-day reviewer comment exists), P04-T11 (Key Vault), P07-T06 and P07-T09.
- **Bank:**
  - 186 questions; the hero counts match the JSON (150/23/13).
  - The A–D spread is 47/47/46/46.
  - No correct option is longer than the longest distractor by more than 3 characters; there are no duplicate options or duplicate stems.
  - Every anchor exists on the page.
  - Keyboard runs pass at 1440 px, at 390 px and with storage blocked (93/186 when alternating answers, no errors, no horizontal scroll).
  - Apart from Q30, Q98, Q107, Q113 and Q146, every keyed answer I re-solved is correct and the only correct option.
- **Rendering:** the page renders at 1440 px and 390 px with no duplicate ids, no missing anchors and no horizontal scroll. The only console error is the blocked font request.

---

## Review: P02-T05 Data formats

Reviewer: fresh agent, 15 December 2026.

**Files reviewed (SHA-256)**
- `project/p02/p02-t05-data-formats.html`: `5220ab875e2ff55481d45ac148eb36bac6d0790002cb25212e36bf6277897ce6`
- `project/p02/p02-t05-data-formats-questions.html`: `148d7ed9391dcde96eedf41b6339143fb9e2ecfaabc735e6fb6e16d058044b00`
- `labs/p02-t05/` (lab, cap, key, bank, register)
- `build_log.md`: the P02-T05 entries at lines 1671, 1723 and 1735
- The `volatile_facts.html` rows for P02-T05

**Checks run**
- **Captures re-run.** All ten captures (c00 to c09) were re-run on copies under `/home/claude/review/work/t05/`:
  - `capture.sh` ran in `python:3.15-slim` as uid 1001.
  - `capture_node.sh` ran in `node:26-slim`, then `capture_bigint_py.sh`.
  - `run_key.sh` and `sizes.sh` were also run.
  - Docker Hub returned 429 (rate limit), so the official images were pulled through `mirror.gcr.io/library/…`.
  - All ten captures match the repository files byte for byte.
- **Page against capture files.** Each `<pre>` block on the page, with markers stripped and HTML unescaped, was compared with its capture file. All 10 match. The project's `readings.csv` block matches `key/readings.csv`, apart from the final newline.
- **Extra probes in the lab image** (PyYAML 6.0.5, ruamel.yaml 0.19.1, lxml 6.2.1, Python 3.15.3):
  - YAML boolean spellings and their case forms
  - `yaml.load` with no Loader, and FullLoader against `yaml.Loader`
  - what ruamel.yaml writes when it dumps `NO` and `off`
  - whether PyYAML re-emits anchors
  - Python `json` reading `NaN` and very long integers
  - the default line ending of `csv.writer`
- **Node.js v26.15.0 probes:**
  - `JSON.parse` on NaN
  - 9007199254740994, …995, 2^54+1 and 2^60
  - `Number.isSafeInteger(2**53)`
  - the reviver's `context.source`
- **Tools:**
  - `tools/wordcount.py` gives 4,299 prose words.
  - The bank's JSON was checked for counts, A–D spread, anchors, option lengths and duplicates.
  - The bank was compared with `bank/questions.py`.
  - `bank/bank_test.py` (Playwright) ran at 1440 px, at 390 px and with storage blocked: 87/174 with alternating answers, no errors, no horizontal scroll, 30 links, all to the P02-T05 page.
- **Web sources:**
  - PyPI JSON for all five libraries
  - json-schema.org/specification
  - the IETF datatracker
  - lxml's 5.0.0 changelog
  - Snyk's entry for CVE-2026-41066
  - Microsoft Support: Set automatic data conversions; Keeping leading zeros and large numbers; Reset a number to the General format
  - GOV.UK API technical and data standards
  - OWASP's CSV Injection page

**Checks not run**
- No real Excel was available, so the Excel behaviour rests on Microsoft's documentation only.
- The page's visual rendering was not inspected, apart from the bank test run.

## Summary

3 critical, 6 major, 15 minor.

The lab is solid: every capture reproduces exactly, the arithmetic is right, and the bank works. The problems are in the prose around the captures:
- **Critical:**
  - The caption for `Number.MAX_SAFE_INTEGER` is false.
  - The misconception "JavaScript rounds anything above 2^53" is false.
  - The page, the register and the bank all say PyYAML reads `y`/`n` as booleans "in any case". It does not.
- **Major:**
  - The 8-digit account numbers shown as `4.00123E+07` do not match Excel's documented General format.
  - "a safe writer quotes anything that would be read back as another type" fails across YAML versions. ruamel.yaml writes `country: NO` unquoted.
  - A numeric `reading_id` contradicts the data model, which makes it a UUID.
  - The trap scripts and the schema files the project needs are not on the page.
  - The Excel lesson appears three times, and misconception 1 restates failure card `f-precision`.
  - The partner CSV specification says "RFC 4180" and "LF" together, but RFC 4180 uses CRLF.

## Findings

### C1 (critical): MAX_SAFE_INTEGER is not "the largest whole number JavaScript can hold exactly"
- Where: §01, capture c02, marker 2.
- Quoted: "The last number printed is the largest whole number JavaScript can hold exactly".
- Problem:
  - `Number.MAX_SAFE_INTEGER` (2^53−1) is the largest n for which n and every smaller integer are exactly representable.
  - Larger integers can still be held exactly. 2^53 itself is exact: it is the very value Node printed on the same line (9007199254740992). Every even number up to 2^54 is exact, and 2^60 is exact.
  - The caption contradicts its own capture.
- Evidence (Node v26.15.0 in `node:26-slim`):
  - `JSON.parse("9007199254740994")` → `9007199254740994`, exact.
  - `JSON.parse("1152921504606846976") === 2**60` → `true`.
  - `Number.isSafeInteger(2**53)` → `false`.
- Fix: "The last number printed is `Number.MAX_SAFE_INTEGER`, 2^53 − 1: the largest whole number below which every whole number can be held exactly. Above it, some integers are skipped, so a value can silently become its neighbour."

### C2 (critical): "JavaScript rounds anything above 2^53"
- Where: §12, misconception 1, Reality.
- Quoted: "Python keeps large integers exactly; JavaScript rounds anything above 2^53."
- Problem:
  - False as stated. Above 2^53 JavaScript holds every even integer up to 2^54 exactly, every fourth integer after that, and so on.
  - Only values that are not representable are rounded.
  - The bank teaches the correct version in its Q30 explanation ("Above 2⁵³ only even numbers are held"), so the page and the bank disagree.
- Evidence: Node returned 9007199254740994 unchanged, and 9007199254740995 became …996 (see the C1 commands).
- Fix: "…JavaScript cannot hold every integer above 2^53, so many of them are silently rounded to a neighbour."

### C3 (critical): PyYAML does not read `y`/`n` as booleans, and does not accept "any case"
- Where:
  - §06, card `f-norway`: "YAML 1.1 parsers, including PyYAML, read as booleans: yes, no, on, off, y and n, in any case."
  - §01, c03 marker 1: "yes, no, on, off, y and n are booleans too".
  - Register row "YAML specification and Python parsers": "(any case)".
  - Bank Q50 explanation: "Yes is a YAML 1.1 boolean, in any case."
  - Bank Q37 explanation: "Also yes, no, on, y and n."
- Problem:
  - PyYAML's implicit resolver recognises only the lower-case, Title-case and UPPER-case spellings of yes/no/true/false/on/off.
  - It does not recognise `y`, `n`, `Y` or `N` at all, and mixed case such as `yEs` or `nO` stays a string.
  - The YAML 1.1 bool type also lists `y|Y|yes|Yes|YES…`: it allows only those three case forms, never "any case". So "any case" is wrong under every reading.
  - The failure card names PyYAML explicitly, so its statement is wrong for the library the page uses.
- Evidence (lab image, `yaml.safe_load('k: '+v)`):
  - `y`, `n`, `Y`, `N` → `'y'`, `'n'`, `'Y'`, `'N'`, all strings.
  - `yEs`, `nO`, `oN` → strings.
  - `yes`, `Yes`, `YES`, `No`, `OFF`, `Off` → booleans.
- Fix:
  - `f-norway`: "…read as booleans: yes, no, true, false, on and off, in lower case, Title case or UPPER case (the YAML 1.1 specification adds y and n, though PyYAML does not)."
  - c03 marker 1: "yes, no, on and off (in lower, Title or UPPER case) are booleans too."
  - Register row: replace "(any case)" with "(lower, Title or UPPER case; PyYAML does not treat y/n as booleans)".
  - Q50 explanation: "Yes is a YAML 1.1 boolean (lower, Title or UPPER case)."
  - Q37 explanation: "Also yes, no and on."

### M1 (major): 8-digit account numbers do not appear as `4.00123E+07` under Excel's General format
- Where:
  - §04, "Diagnosing a broken partner feed", step 1: "40012345 in yesterday's file and 4.00123E+07 in a handful of today's rows".
  - §06, card `f-zeros`: "identifiers like 40012345 appear without padding, or as 4.00123E+07".
  - Bank Q133, keyed '4.00123E+07'.
- Problem:
  - Microsoft documents that "The General number format also uses scientific (exponential) notation for large numbers (12 or more digits)".
  - An 8-digit value such as 40012345 stays 40012345 in a default column. The symptom shown therefore does not follow from the cause given.
  - The 15-digit truncation applies only to numbers with more than 15 digits.
  - The plausible Excel symptoms for this data are lost leading zeros on the partner's 10-digit padded form (0040012345 → 40012345), or scientific notation on identifiers of 12 or more digits.
  - Unverified: whether a narrow column changes what a CSV save writes. No Excel was available.
- Evidence: <https://support.microsoft.com/en-us/excel/reset-a-number-to-the-general-format> (fetched 15 Dec 2026).
- Fix:
  - §04 step 1: use the padded partner form, "shows 0040012345 in yesterday's file and 40012345 in a handful of today's rows".
  - Alternatively, use a 12-digit or longer reference, such as a 13-digit payment reference shown as 5.01235E+12.
  - Make `f-zeros` and Q133 match. Q133's keyed answer becomes "40012345 where the agreed form is 0040012345", or a 12-digit or longer example.
  - The pattern check `^4[0-9]{7}$` in step 2 must then change to the padded pattern.

### M2 (major): "a library's safe writer … quotes anything that would otherwise be read back as another type" fails across YAML versions
- Where:
  - §01, "Converting between formats": "Into YAML, use a library's safe writer, which quotes anything that would otherwise be read back as another type."
  - The c03 follow-up: "write it with a library that quotes for you".
- Problem:
  - A writer quotes only what its own YAML version would mis-read.
  - ruamel.yaml (YAML 1.2) writes `NO` and `off` unquoted.
  - PyYAML (1.1), the most-used reader, then reads them as `False`.
  - This is the Norway problem arriving through a converter. It is exactly the cross-tool case an architect needs to know, and the page implies the opposite.
- Evidence (lab image):
  - `YAML().dump({'country':'NO','on':'off',…})` → `country: NO` / `on: off`, both unquoted.
  - `YAML(typ='safe').dump({'country':'NO'})` → `{…, country: NO}`.
  - PyYAML's `safe_dump` → `country: 'NO'`.
- Fix: append "…as judged by that library's own YAML version. A YAML 1.2 writer such as ruamel.yaml leaves NO and off unquoted, and a 1.1 reader such as PyYAML then turns them into booleans, so agree which YAML version both sides use, or quote every string."

### M3 (major): a numeric `reading_id` contradicts the RVW data model
- Where:
  - §01, c01: `"reading_id": 9007199254740993`.
  - §01, c02: `big.json`.
  - §06, card `f-precision`: "A customer portal shows reading IDs… The API sends 64-bit identifiers as JSON numbers."
  - The bank's Q22 and Q145 area.
- Problem: `rvw_data_model.md` defines `reading_id` as "UUID, version 7 | Server-assigned… (`uuid.uuid7()`)", which is a string. The page shows RVW's own readings API (P02-T09) sending a numeric `reading_id`. The data model rules this out, and later topics will contradict it.
- Evidence: `project/claude/rvw_data_model.md`, the Reading table, first row.
- Fix: rename the field in c01 and c02 to something outside RVW's model, for example `"partner_ref": 9007199254740993`, "a billing partner's 64-bit reference", and re-run the captures. Reword `f-precision` as a partner's or legacy system's identifiers, not RVW's reading IDs.

### M4 (major): the scripts and files behind the captures, and the files the project needs, are not on the page
- Where:
  - Every capture in §01 runs a script that is not shown: `json_traps.py`, `yaml_traps.py`, `site.yaml`, `yaml_anchor.yaml`, `yaml_unsafe.py`, `xml_ns.py`, `readings.xml`, `xml_xxe.py`, `xxe.xml`, `csv_traps.py`, `partner.csv` (this one is shown via `cat`), `schemas.py`, `reading.schema.json`, `readings.xsd`, `readings_bad.xml`.
  - §10 step 4: "matching the lab's readings.xsd".
  - §10 "Prove it": "validate each JSON record against the lab's reading.schema.json and the XML against readings.xsd".
- Problem:
  - The Working tier calls for "Worked examples you could reproduce, plus the in-page project" (sa_curriculum S5 table).
  - The learner has only the page; `labs/` lives in the build kit. They can neither reproduce the traps nor complete the project's proof step, which depends on two files they never see.
  - P02-T04's page shows its code (12 code blocks).
- Evidence: page `<pre>` inventory (11 blocks: 10 captures plus `readings.csv`), and `grep` for `xs:schema` or `"$schema"` in the page finds 0 matches.
- Fix:
  - At minimum, add `reading.schema.json` and `readings.xsd` as copyable code blocks in §10, or in §01 next to c07.
  - Preferably add the YAML sample (`site.yaml`, `yaml_anchor.yaml`), `xxe.xml` and `readings.xml` beside their captures.

### M5 (major): repeated lessons on the page
- Where and quoted:
  - (a) §04, "Diagnosing a broken partner feed": spreadsheet resave, scientific notation, "never resaved from a spreadsheet".
  - (b) §06, `f-zeros`, "Some accounts stop matching after a file was 'just checked'": the same cause, symptom and fix ("never repair a data file by resaving it from a spreadsheet").
  - (c) §11, Retail, "Barcodes that became 5.01E+12": the same lesson again ("identifiers must never pass through a spreadsheet's automatic conversion").
  - (d) §12, misconception 1, "JSON numbers are integers or floats…": its Reality ("JavaScript rounds anything above 2^53. That is why identifiers belong in strings") restates `f-precision` and c02.
- Problem: brief check 6 and plan §4 require failure cards, scenarios and misconceptions to be distinct. Three items teach one Excel lesson, and one misconception restates a failure card.
- Fix:
  - Keep the worked example (diagnosis method). Refocus `f-zeros` on a different symptom. Candidates:
    - Excel turning a code into a date, for example a meter location code `MAR10` → 10-Mar. Microsoft lists "Convert continuous letters and numbers to a date".
    - Or an `E` code becoming a number, such as `1E5` → 100000.
  - Change the retail scenario's lesson to process and controls, for example an upload that accepted unknown products without a match-rate check.
  - Recast misconception 1 to a different misunderstanding. Candidates:
    - "JSON number 1.0 and 1 are different values" or "key order is meaningful", with the Reality being that each reader decides.
    - Or replace it with the "Python json output is valid JSON" misconception (see m3).

### M6 (major): the partner specification says RFC 4180 and LF together
- Where: §04, "Specifying a file for a partner". Row 1: "CSV per RFC 4180: comma delimiter…"; row 2: "UTF-8 without a byte order mark (BOM), and LF (line feed) line endings".
- Problem:
  - RFC 4180 §2 rule 1 delimits records with CRLF. An agreement that cites RFC 4180 and also mandates LF contradicts itself, on a page whose lesson is to write the dialect down unambiguously.
  - Python's `csv.writer` writes `\r\n` by default. A learner who follows "Python's csv module applies the rules properly" produces CRLF and breaks the agreed LF unless they pass `lineterminator="\n"`, as every lab script does without the page saying so.
- Evidence: in `python:3.15-slim`, `csv.writer(io.StringIO()).writerow(["a","b"])` → `'a,b\r\n'`. See also <https://www.rfc-editor.org/rfc/rfc4180#section-2>.
- Fix: row 1 → "CSV in RFC 4180's quoting rules (comma delimiter, double-quote quoting, header row with fixed names), but with LF line endings". Add to the §01 CSV paragraph: "csv.writer ends rows with CRLF, as RFC 4180 says, unless given lineterminator="\n"."

### m1 (minor): RFC 8259's number guidance is not mentioned
- Where: §01, JSON. "JSON numbers have no size limit in the standard, but readers do."
- Problem: the brief's focus point. RFC 8259 §6 explicitly allows implementations to limit range and precision. It also says interoperability is good only within IEEE 754 binary64, naming the exact-integer range [−(2^53)+1, 2^53−1]. The page never names RFC 8259 or IEEE 754, although P01-T02 already introduced RFC 8259.
- Fix: "The standard, RFC 8259, sets no limit but warns that only numbers within the range of a 64-bit binary float (IEEE 754) are read the same everywhere, and names the safe integer range: ±(2^53 − 1)."

### m2 (minor): current `yaml.load` behaviour is not stated
- Where: §01, YAML: "never yaml.load with an unsafe loader"; §08: "Search the code for yaml.load".
- Problem:
  - Since PyYAML 6.0, `yaml.load` without `Loader=` raises TypeError. `yaml.Loader` (alias of the unsafe constructor) runs `!!python/object/apply`. `FullLoader` refuses it.
  - The learner is told to search for `yaml.load` but not what makes a call dangerous.
- Evidence (lab image):
  - `yaml.load("a: 1")` → `TypeError load() missing 1 required positional argument: 'Loader'`.
  - `Loader=yaml.Loader` ran `os.getcwd()`.
  - `Loader=yaml.FullLoader` → ConstructorError.
- Fix: add to §08's row "yaml.load with Loader=yaml.Loader or UnsafeLoader (PyYAML 6 requires the Loader argument, so the loader named is what matters)", and add a register mention.

### m3 (minor): Python's json reads NaN and Infinity by default, and has a 4,300-digit limit
- Where:
  - c01 marker 4.
  - Public-sector scenario.
  - c02 marker 3: "Python's int has no limit".
  - Misconception 1: "Python keeps large integers exactly".
- Problem:
  - `json.loads` accepts `NaN`, `Infinity` and `-Infinity` by default, and reads `1e400` as `inf`. A Python-to-Python round-trip test therefore passes on invalid JSON, which is why the dashboard scenario reached production. Worth one sentence.
  - Since Python 3.11, converting text with more than 4,300 digits to an int raises ValueError. That qualifies "no limit", and it is itself a parser limit, which suits §01's "parsers need limits" paragraph.
- Evidence: `json.loads("[NaN, Infinity]")` → `[nan, inf]`. `json.loads("1"*5000)` → `ValueError Exceeds the limit (4300 digits)…`.
- Fix:
  - c02 marker 3: "Python's int has no fixed size, so it reads it exactly".
  - Add to c01 marker 4: "Python's own json.loads accepts NaN, so a Python-only test will not catch it."

### m4 (minor): a self-contradictory sentence in "Converting between formats"
- Quoted: "Into JSON, write identifiers and timestamps as strings and leave Python's defaults for UTF-8 and NaN deliberately set."
- Fix: "…and set ensure_ascii and allow_nan deliberately rather than relying on Python's defaults."

### m5 (minor): the logic of the date failure card
- Where: §06, `f-dates`. "Every date whose day is 12 or less is read wrongly, and the rest are rejected or read correctly by luck."
- Problem: a day of 12 or less is read correctly when it equals the month (12/12). A day above 12 is always rejected by a strict month-first parser, not "read correctly by luck".
- Fix: "Every date whose day is 12 or less is swapped, unless day and month are equal; dates with a day above 12 are rejected, because there is no month 13."

### m6 (minor): BOM "phantom first column"
- Where: §04, specification table, the "Trap it closes" cell for encoding.
- Problem: a BOM read as UTF-8 does not add a column. It corrupts the first header name (`﻿account_number`), so a lookup by column name fails.
- Fix: "Garbled names; a first column name that no longer matches".

### m7 (minor): CSV injection guidance is incomplete
- Where: §01, CSV; §09; bank Q83, Q84 and Q91.
- Problem:
  - OWASP also lists tab (0x09), carriage return and line feed, and full-width variants, as triggers.
  - OWASP warns that the single-quote prefix is "not reliable in Microsoft Excel after saving and re-opening the CSV file".
- Evidence: <https://community.owasp.org/attacks/CSV_Injection> (fetched 15 Dec 2026).
- Fix: "…begins with =, +, -, @, a tab or a carriage return… neutralise such fields (OWASP's guidance gives the current method; a leading single quote is common but does not survive a resave in Excel)."

### m8 (minor): RFC 4180's status and wording
- Quoted: "RFC 4180 (one of the Request for Comments documents in which the Internet Engineering Task Force, IETF, publishes internet standards)"; and "must be wrapped in double quotes".
- Problem: RFC 4180 is an Informational RFC, not a standard, and it says such fields "should be enclosed". Misconception 5 states this correctly, so §01 is inconsistent with it.
- Fix: "RFC 4180, an informational IETF document that records common practice".

### m9 (minor): YAML anchors and merge keys
- Where: c03 marker 6; §01 round-trip list: "YAML anchors (expanded into copies)"; bank Q105.
- Problem:
  - `<<:` merge keys are a YAML 1.1 type, not part of the YAML 1.2 specification, though ruamel.yaml supports them.
  - PyYAML expands merges, but plain `*alias` references re-emit as anchors (`&id001`) on a YAML-to-YAML dump. They are expanded into copies only when converted to JSON, CSV or XML.
- Evidence: `yaml.safe_dump(yaml.safe_load("a: &x {p: 1}\nb: *x\nc:\n  <<: *x\n  q: 2"))` → `a: &id001 … b: *id001 … c: {p: 1, q: 2}`.
- Fix:
  - Marker 6: "…and <<: (a YAML 1.1 merge key that most parsers still support) merges it in."
  - Round-trip list: "YAML anchors (expanded into copies when converted to another format)".

### m10 (minor): dates under YAML 1.2
- Where: c03 marker 5: "Both read an unquoted date as a date object"; also the register row.
- Problem: the YAML 1.2 core schema has no timestamp type. ruamel.yaml's date parsing is a library extension, not a "1.2 rule", yet the table's columns are labelled by spec version.
- Fix: "Both libraries read an unquoted date as a date object (ruamel.yaml adds this beyond the YAML 1.2 core rules)."

### m11 (minor): the project's "Needs" line is not enough for its proof step
- Quoted: "Needs: the lab image and libraries from Section 01 (or Python 3.15 with PyYAML)".
- Problem: "Prove it" needs jsonschema and lxml as well.
- Fix: "(or Python 3.15 with PyYAML; jsonschema and lxml for the checks)".

### m12 (minor): JSON Schema details in c07
- Where: §01, c07 marker 2 and `reading.schema.json`.
- Problem:
  - Marker 2 is ungrammatical: "A regular expression, a pattern language for text (P02-T04's project used the same rule) rejects…". It needs a comma after the parenthesis. P02-T04 states the rule but shows no regular expression, so "same rule" is fine.
  - The schema checks `read_at` only with `"pattern": "Z$"`, which accepts `"nonsenseZ"`. The page could say that 2020-12 has `"format": "date-time"`, which is an annotation unless format checking is switched on. That is a concept-level JSON Schema point learners trip over.
- Fix:
  - Add the comma.
  - Add one sentence: "The pattern Z$ only checks the ending; JSON Schema's "format": "date-time" describes a full timestamp, but in 2020-12 validators treat format as a note unless format checking is switched on."

### m13 (minor): storyline mismatch with P02-T04
- Where: §10 `readings.csv`: `40012346,RV22000001,118200,2026-12-01T09:00:00Z,smart`.
- Problem: P02-T04's project data has RV22000001 at 118,200 on 1 November and 117,900 on 1 December, rejected as lower. P02-T05 puts 118,200 on 1 December.
- Fix: use `2026-11-01T09:00:00Z` for that row, or another meter, then re-run c08.

### m14 (minor): the word count in the build log
- The log says "4,305 prose words (`tools/wordcount.py` …)". The same tool on the committed page gives 4,299.
- Fix: a correction entry, "4,305" → "4,299".

### m15 (minor): first-use gaps and the lxml default history
- **Acronyms and commands not explained on the page:**
  - Bank Q72's keyed answer says "reject DTDs", but the page never uses "DTD". It says "document type declarations".
  - "cat -A" in §04 is not explained.
  - Fix: on the page, write "document type declarations (DTDs)", and add "cat -A (shows invisible characters such as tabs and line endings)".
- **The lxml default is described only as "recent":**
  - Quoted: "Recent lxml versions do not load external entities by default". The register row records only the 6.2.1 observation.
  - lxml 5.0 changed the parser default to `resolve_entities='internal'`.
  - CVE-2026-41066 showed that `iterparse` and `ETCompatXMLParser` still resolved external entities in every version before 6.1.0 (published 22 April 2026).
  - Fix:
    - Page: "lxml no longer loads external entities by default (since 5.0 for its parser, and since 6.1.0 for iterparse)".
    - Register: add both boundaries.
  - Sources:
    - <https://lxml.de/changes-5.0.0.html>
    - <https://security.snyk.io/vuln/SNYK-PYTHON-LXML-16119103>

## Judgement calls

- **The c09 compression figures come from very uniform synthetic data.** Every row has the same `read_at` and the same `source`, and the serials and accounts are sequential. That flatters gzip, and the page then generalises: "for most flows compression matters more than the choice of format". Recommendation: either generate varied timestamps and sources, or add "(on uniform sample data; real feeds compress less)".
- **Modern JavaScript can read large integers exactly.** Node 26's `JSON.parse` reviver exposes `context.source` (`JSON.parse("9007199254740993",(k,v,c)=>c.source)` → `9007199254740993`), and `JSON.rawJSON` exists. The rule "send identifiers as strings" still stands. One clause would stop a learner believing it is impossible, which is a Working-tier nuance.
- **"it has the strongest schema language of the four" (misconception 3).** This is defensible but is opinion. Consider "a mature, typed schema language".
- **The data model's validation rules use `register_litres` up to 99,999,999.** The page matches. No issue; noted as checked.

## Checked and fine

- **Captures:**
  - All ten were re-run in the stated images and are byte-identical to `labs/p02-t05/cap/`.
  - The page's 10 capture blocks match their files exactly.
  - Marker rows correspond to the marked lines.
  - Nothing is listed as "not executed", and none was needed.
- **Arithmetic:**
  - JSON/CSV = 3.02×. CSV gzip = 13.0%. JSON gzip / CSV gzip = +14.7%, quoted as 15%.
  - 54,662 B/day × 365 = 19.95 MB, under 20 MB.
  - 2,031/50,000 = 4.06%.
  - 0755 → 493. 2^53 ≈ 9.007 × 10^15.
  - c01 to c08 values are consistent with the data model (472,345 + 9,000 = 481,345).
- **Volatile facts:**
  - PyYAML 6.0.5 (15 Dec 2026), ruamel.yaml 0.19.1, lxml 6.2.1, defusedxml 0.7.1 (0.8.0rc2 only as a pre-release) and jsonschema 4.26.0 are the current PyPI releases.
  - JSON Schema 2020-12 is current, and draft-ietf-jsonschema-json-schema-04 is dated October 2026.
  - Excel's automatic-conversion options (Microsoft 365 and 2024, Windows and Mac) are as stated.
  - The GOV.UK API standards say JSON, HTTPS, OpenAPI and the Data Standards Catalogue.
  - All five new register rows exist, and the header reads 193.
- **Technical claims verified:**
  - NaN is rejected by `JSON.parse`.
  - `ensure_ascii` and `allow_nan` behave as described, and `datetime` gives TypeError.
  - `parse_float=Decimal` works as described.
  - The namespace miss and the `{uri}local` form; XPath 1.0 in lxml against a subset in ElementTree.
  - ElementTree and lxml 6.2.1 refuse the external entity, and defusedxml raises `EntitiesForbidden` on any entity declaration.
  - `safe_load` refuses `python/object` tags.
  - 3.10 → 3.1 in both YAML libraries.
  - RFC 4180's doubled quotes. Q88's expected `csv.writer` output.
  - `int("0040012346")`. JS 9007199254740995 → …996 (Q30). 2^54+1 rounded (Q31).
- **Scope:**
  - Every plan §6 "In" item is present.
  - UTF-8, BOM, CRLF and Base64 are only referenced to P01-T02, not re-taught.
  - Deferrals point to P03, P09, P07 and P02-T08/T09, which match the syllabus. P03-T10 is UK GDPR.
  - Every page link and anchor resolves, and there are no duplicate ids.
- **Template:**
  - Sections 01–12 are in order and end at Common misconceptions.
  - 4,299 prose words, inside the Working range.
  - British English: no American spellings outside captured output.
- **Distinct from P01:** checked against P01-T02's cards (overflow, BOM, CRLF and others) and P02-T04's `f-naive` and `f-float`. No cross-topic repeats were found.
- **Bank:**
  - 174 questions: Recall 142, Applied 20, Judgement 12. The hero matches the JSON.
  - Answer spread is A 44, B 44, C 43, D 43.
  - No correct option is more than 3 characters longer than the longest distractor, and there are no duplicate options.
  - All 30 anchors exist on the page.
  - Questions match `questions.py`.
  - Every Applied answer was re-solved and is correct: Q30, Q31, Q49 (420), Q88, Q89, Q90 (6), Q139 (20.4), Q140 (460), Q141 (21.9 MB), Q151 (3 July), Q152 and Q165 (£10). Their numbers differ from the page's.
  - Keyboard runs at 1440 px, at 390 px and with storage blocked all pass.
  - The only bank defects are the explanation and key issues tied to C3, M1 and m15.

---

## Review: P02-T01 to P02-T05, cross-file check (S16 style)

Reviewer: fresh agent, 15 December 2026. Read-only on `/home/claude/sa-build-kit`; all runs were on a copy under `/home/claude/review/work/xfile/`.

Files reviewed (SHA-256):
- `project/p02/p02-t01-programs-languages-and-runtimes.html` `8140145b5df41786640f901c50010909b1365391822ef4aeecf7bffe7f5b2cf5`
- `project/p02/p02-t01-programs-languages-and-runtimes-questions.html` `56462beca4f64431201bce5a43a28afe217fdd2700b9ebe9c18c6aba9784a267`
- `project/p02/p02-t02-git-and-collaborative-development.html` `70f02dd17fb2a2cd4cff26b252947db15d6ad90351c6c3668637743fdb9b9862`
- `project/p02/p02-t02-git-and-collaborative-development-questions.html` `6f52498a2f74937b5edcb711c7952ebc0d5e97ef4faa906c806cf9a1ef18f033`
- `project/p02/p02-t03-delivery-lifecycles-and-agile-working.html` `c09ef253b68005270ec15acbcdd99e063dd316a67df2e6fc6141824ec0a57171`
- `project/p02/p02-t03-delivery-lifecycles-and-agile-working-questions.html` `ab4d02b73e4def8dd8ce5c35da7213ccd5a439b2846fb9f9e61ff44f0c8dc5c2`
- `project/p02/p02-t04-python-fundamentals.html` `d2fd79045b60f010c7718460e9372aa76b61963b08d9137bbc5fbbd35f336721`
- `project/p02/p02-t04-python-fundamentals-questions.html` `483a13ca379b161a7b977597fa1258e2229bd877f24a4d70044ecba31cff7aed`
- `project/p02/p02-t05-data-formats.html` `5220ab875e2ff55481d45ac148eb36bac6d0790002cb25212e36bf6277897ce6`
- `project/p02/p02-t05-data-formats-questions.html` `148d7ed9391dcde96eedf41b6339143fb9e2ecfaabc735e6fb6e16d058044b00`
- `project/volatile_facts.html` `aa50086d1acb6687c82feffa9a791b0be4a3b1df28d4ccffe88d8da967fe0879`
- `project/claude/rvw_data_model.md` `8a1e7d1fb81499be7b46de9437d0744ee0f3e7646053d493e5de4b3957ec8be1`
- `project/claude/rvw_estate.md` `2aa6352d65a65c5d7f69dd96844dde44b5039acb05174324d7fb1e136b122ba7`
- `project/claude/p02_build_plan.md` `2108510e69b54c550ad0c36a5497c327220841a52e913728ef996c8c251db6e5`
- `project/sa_curriculum.html` `df1954727b4e422790129b5f5b868b07cc1368247e76346bcab6500688873a51`
- `build_log.md` `91941f0485720a1298aedd564d2909b0401e4d3b1d22fd22b017337a744eb96a`
- All 30 P01 topic pages and banks in `project/p01/` (failure cards, anti-patterns, scenarios, misconceptions extracted by script), plus the P01 end-of-phase files for links.

Checks run:
- Copied the repo, ran `tools/flatten.sh` into the copy (`work/xfile/flat/`, 70 files). Ran a link checker over every `href` in the ten P02 files and both P01-T15 files, plus each bank's `PAGE` + `"anchor"` pairs against the page ids.
- Rebuilt all five pages from `labs/p02-tNN/build/page.py`, in the copy, with output paths redirected. All five are byte-identical to the repo pages.
- `tools/wordcount.py` on all five pages. Parsed every bank's `qdata` JSON for counts, layers, A–D spread, distinct anchors, duplicate options and over-long correct options. Did the same for all 15 P01 banks for comparison and for the PAGE/KEY carry-over.
- Parsed every register row, its status and its header counts. Compared each P02 row's "Used in" with the pages.
- Ran a script for failure cards, anti-patterns, scenarios and misconceptions across all 20 topic pages (101 failure cards plus APs, scenarios and myths). Read every pair that looked similar in full.
- Grepped recurring facts across pages and banks: versions, prices, the exchange rate, account numbers, serials, field names, reading values, data-set sizes and people's names. Recomputed the price and figure arithmetic in Python.
- Compared CSS and JS blocks by hash, the section numbering and order, the end of each page (no build footer) and meta/title formats, against P01-T15 and `topic_template.html`.
- Web: confirmed that procps-ng 4.0.7 exists (GitLab tag page).

Checks not run:
- No browser or keyboard runs of the banks (no Playwright run in this review).
- No web check of each version or price on the pages. The per-topic reviewers own that. Here I checked only agreement between files.
- I did not re-check the Welsh toolkit priority or the AWS WAF 2027 figures on the web (see carry-overs).

## Summary

0 critical, 10 major, 17 minor, plus 7 carry-over statuses.

The five pages are consistent with each other and with the register on versions, the exchange rate, prices, account and serial formats, units, and most field names:
- Python 3.15.3, pip 26.3, Docker 29.10.1, `python:3.15-slim`, Node.js v26.15.0, Git 2.53.0/2.56.1, uv 0.13.15 and the library versions all agree.
- The rate is £1 = US$1.30 everywhere, and every price recomputes.
- Account numbers are 8 digits starting with 4, serials are `RV` plus 8 digits, `register_litres` is held as integer litres, and m³ is used only for display.
- All five pages rebuild byte for byte, and every internal link resolves except the expected P02-T06 target.
- Every bank count, layer split, A–D spread and distinct-anchor count in the log is correct.

The main problem is repeated lessons, both across topics and within pages:
- P02-T01's cold-start card is P01-T04's scale-to-zero scenario, down to the same £12.13 fix.
- "Types are not checked at run time" is taught three times (T01 myth, T04 myth, T04 anti-pattern).
- T04 and T05 each have a misconception or scenario that restates a failure card on the same page.

Smaller issues:
- A few RVW facts contradict each other: 37 against about 900 meter replacements a month; "50,000 accounts" against 1.9 million customers; `reading_id` as an integer against UUID v7.
- Some register "Used in" gaps.
- One bank Applied question reuses the page's own number.
- Some stale log and plan statements.

Of the carry-overs, two are closed in fact but still listed as open in the plan. The other five are still open, and one of those (procps-ng) now has evidence that the register value is out of date.

## Findings

### M1 (major): P02-T01 failure card `f-cold` repeats P01-T04's utilities scenario
- Where: P02-T01 §06 card "Callers time out when a Java service scales up from zero". P01-T04 §11 scenario "The telemetry API that slept through the night".
- Quoted (T01): "The platform runs no replicas while idle … A caller or gateway with a shorter timeout gives up first … Fix Keep at least one replica running (in Container Apps, a minimum replica count of 1: about £12.13 a month idle at 0.5 vCPU and 1 GiB)".
- Quoted (P01-T04): "scale to zero … the first request had to wait for a replica to be scheduled, its image pulled and the program started … longer than the gateways' 5-second request timeout … one idle replica of 0.5 vCPU and 1 GiB … £12.13, to remove the delay".
- Problem: the two have the same mechanism (scale to zero plus a start-up longer than the caller's timeout), the same platform, the same fix and the same price. Build plan §4 requires cards to be distinct from P01's. The log says T01 was "checked against the P01-T03, T04, T12 and T15 cards, anti-patterns and misconceptions", which leaves out the scenarios.
- Evidence: `work/xfile/items2.txt` (extracted items), with both texts printed in full by `show.py`.
- Fix: keep the Java-specific lesson (start-up time measured at the production CPU allocation; with half a CPU, start-up roughly doubles). Refer to P01-T04's scenario for scale-to-zero and the minimum-replica fix, and do not restate it. Alternatively, re-cast the card on a new cause, such as a readiness probe that passes before Spring's context is ready.

### M2 (major): P02-T01's utilities scenario repeats P01-T01's public-sector scenario lesson
- Where: P02-T01 §11 "Four times the CPU and no faster". P01-T01 §11 "The batch job that bigger VMs could not speed up" (and P01-T01's anti-pattern "It's slow, double the vCPUs.").
- Quoted (T01): "Lesson: more CPU helps only if the runtime's concurrency model can use it." Quoted (P01-T01): "Lesson: … more cores help only work that can run in parallel."
- Problem: the lesson is the same (resizing a single-threaded job to more vCPUs changes nothing) and the story is the same (resize, no gain). Only the cause differs: the GIL rather than a single thread. It is a repeat under plan §4.
- Fix: keep the GIL point, but change the scenario's first reading and lesson to something P01 did not teach. For example, the team adds threads and sees no gain while CPU sits at 25% on four vCPUs, and the fix is processes or replicas. Or name P01-T01's scenario and build on it explicitly.

### M3 (major): "Types are not checked at run time" is taught three times
- Where:
  - P02-T01 §12 myth: "TypeScript's types protect the program while it runs."
  - P02-T04 §12 myth: "Type hints make Python check types when the program runs."
  - P02-T04 §07 anti-pattern "Treating type hints as validation".
- Quoted (T04 myth reality): "Python ignores them at run time; a type checker reads them before the program runs, and input still needs validation." Quoted (T04 AP fix): "use type checkers for the code, and validation for the data." Quoted (T01 reality): "Types are checked by tsc and then erased … it must still be validated at run time".
- Problem: the T04 myth restates the anti-pattern on the same page, which breaches S4 (the brief counts a misconception that restates a card on the same page as a finding). Both also restate T01's misconception.
- Fix: replace the T04 misconception with a belief that has not been covered yet. For example: "A `@dataclass` checks its field types" (it does not), or "`from x import *` is fine in a module", or "`is` and `==` are interchangeable".

### M4 (major): P02-T04's money misconception restates its own failure card
- Where: P02-T04 §12 myth "Floats are fine for money if you round at the end." and §06 `f-float` "Totals are a penny out, now and then".
- Quoted (card): "The report sums charges as floats and rounds at the end … values that should land exactly on a half-penny land just above or below it". Quoted (myth): "Rounding at the end hides most errors but not all: values that should sit exactly on a rounding boundary can fall either side of it."
- Problem: same mechanism, same advice, same page (S4).
- Fix: replace it with a different belief, for example "`round(2.675, 2)` gives 2.68" (it gives 2.67, because of round-half-even and the binary value), or "Decimal makes any arithmetic exact" (division still rounds to the context's precision).

### M5 (major): P02-T05 teaches the spreadsheet-resave lesson three times on one page
- Where: §06 `f-zeros` "Some accounts stop matching after a file was 'just checked'"; §11 retail scenario "Barcodes that became 5.01E+12"; §04 worked example "diagnosing a broken partner feed (2,031 of 50,000 account numbers in scientific notation after a spreadsheet resave)".
- Quoted (card): "Excel removed leading zeros from padded identifiers, turned long reference numbers into scientific notation … then wrote those values back." Quoted (scenario): "the spreadsheet had converted the 13-digit barcodes into numbers shown in scientific notation, and saving wrote some of them back that way; others lost their leading zeros."
- Problem: the scenario repeats the failure card (S4), and the worked example is a third pass at the same case.
- Fix: give the retail scenario a different cause from the page, for example CSV injection (a product description starting with `=`), or a delimiter or decimal-comma clash in a European supplier's file.

### M6 (major): P02-T05's first misconception restates `f-precision`
- Where: §12 myth "JSON numbers are integers or floats, as in Python." and §06 `f-precision` "Identifiers change by one in the browser" (also §02 c02).
- Quoted (myth reality): "Python keeps large integers exactly; JavaScript rounds anything above 2^53. That is why identifiers belong in strings."
- Problem: the same mechanism and conclusion as the card on the same page (S4).
- Fix: use a different belief, for example "JSON allows comments and trailing commas" or "JSON object key order is guaranteed".

### M7 (major): P02-T04's insurance scenario repeats P02-T01's lesson on unsupported runtimes
- Where: P02-T04 §11 "The audit finding nobody planned for"; P02-T01 §11 "The services nobody in the council could maintain" and §08 step 1 ("A version that is out of support today is a finding, not a note").
- Quoted (T04): "the jobs ran on a Python version that had reached its end of support two years earlier … The audit recorded unsupported software … Lesson: a Python version is a dependency with an end date. Record it, watch its support window, and plan the upgrade before it lapses". Quoted (T01): "they ran on Node.js 18, which went out of support … the council's Cyber Essentials assessment flagged the unsupported runtime."
- Problem: both have the same trigger (an audit or assessment flags an unsupported runtime) and the same lesson (track support windows). T01's lesson adds the skills angle, but its assessment step already teaches T04's lesson.
- Fix: give the T04 scenario a new cause. Two that P02-T01 to T05 do not use yet: a `python -m pip` against the wrong interpreter on a shared server, or a `.pth` or `PYTHONPATH` leak between projects.

### M8 (major): P02-T04 bank Applied question reuses the page's own figure, and the log says otherwise
- Where: P02-T04 bank Q146 [Applied] "A version supported for five years is released in October 2026. When does support end?" (key "October 2031"); Q144 [Recall] "Until when is Python 3.15 supported?" (key "October 2031").
- Problem: the page's decision section says 3.15 is "supported to October 2031", and 3.15 was released in October 2026. Q146 is therefore the page's own number, which breaches S8 and plan §4 ("Applied numbers differ from the page's"). It also tests the same point as Q144 (one question per testable point). The log's T04 bank entry lists "five years of support from October 2026 ends October 2031" as a number that differs from the page, which is not so.
- Evidence: `txt/p02-t04-python-fundamentals-questions.txt` lines for Q144 and Q146; page §05.
- Fix: Q146 stem: "released in October 2027" → key "October 2032" (P02-T01 Q22 already uses 3.16/2032, so 2028 → 2033 avoids that as well). Log a correction to the T04 bank entry.

### M9 (major): P02-T02 says a secret scanner arrives in P02-T07, which does not own it
- Where: P02-T02 §04 worked example "Responding to a committed secret", row "Next day": "add a secret scanner to the pull request checks (P02-T07)".
- Problem: plan §6 P02-T07's In list covers tests, pytest, mocks, coverage, ruff, mypy, pre-commit and a minimal GitHub Actions workflow, with no secret scanning. The syllabus gives secret scanning to P07-T06 ("Code, dependency, secret, infrastructure and image scanning"). P02-T03 already points it to P07-T06 ("passing the dependency and secret scans (P07-T06)"), so the two pages disagree.
- Fix: "(P02-T07)" → "(P07-T06)". Alternatively, add secret scanning to T07's In list in the plan, if T07 really will add it as a pre-commit hook.

### M10 (major): register "Used in" and check dates miss P02 use
- Where: `volatile_facts.html`.
  - "Azure Standard_D2s_v5, D4s_v5 and D8s_v5 prices": Used in is "P01-T01; P01-T03; P01-T04; P01-T11; P01-T12". P02-T01's health scenario uses this row's Windows premium ("the P01-T03 Windows premium (£102.42 a month per D4s_v5) × 3 × 12 ≈ £3,687"; £0.1403 × 730 = £102.42). P02-T01 is missing from Used in, so the quarterly re-check would not reach the page.
  - "Official runtime images": Used in lists only P02-T01 among P02 topics. P02-T03, T04 and T05 all capture in `python:3.15-slim`, and T05 also uses `node:26-slim` (the Node.js row was given P02-T05; this row was not).
  - "Docker": the value was changed on 15 Dec ("P02-T01's to P02-T05's on 29.10.1 (15 Dec 2026)"), but Last checked still says "1 Dec 2026".
- Fix: add P02-T01 to the D-series prices row; add P02-T03, P02-T04 and P02-T05 to Official runtime images; set Docker's Last checked to 15 Dec 2026 (or log why not).

### m1 (minor): RVW meter replacements: 37 a month against about 900 a month
- Where: P02-T02 §04 PR description: "The current rule rejects it, and 37 replacements last month went to manual review." P02-T03 §04 worked example: "RVW's field engineers replace about 900 meters a month."
- Problem: if the rule rejects every replacement's first reading, about 900 replacements a month should give about 900 manual reviews, not 37. Both figures are illustrative but contradict each other. The T03 log entry also records 900 as "new scenario detail, not in `rvw_estate.md`".
- Fix: T02 "37 replacements last month" → "about 900 replacements last month" (or "hundreds of"), and add the figure to `rvw_estate.md`.

### m2 (minor): the sample data set's size is presented as RVW's real scale
- Where: P02-T01 §04 ADR-021 context: "Small API: submit and query readings for 50,000 accounts". P02-T05 §05 table: "Daily readings to the billing partner: 50,000 flat records". The same section: "For a daily file, the difference is about 54 KB a day".
- Problem: `rvw_estate.md` gives 1.9 million customers, and P02-T04 uses "1.9 million customers". `rvw_data_model.md` defines 50,000 accounts as a sample, read every 30 days, which is about 1,667 readings a day, not 50,000.
- Fix: T01 "for 50,000 accounts" → "for RVW's 1.9 million customers (50,000 accounts in the lab data set)". T05: call the file "a 50,000-reading file" without "daily", or rescale the arithmetic.

### m3 (minor): `reading_id` is shown as a 64-bit integer, against the data model's UUID v7
- Where: P02-T05 §02 captures c01 and c02 (`{"reading_id": 9007199254740993}`); `f-precision` speaks of "reading IDs".
- Problem: `rvw_data_model.md` defines `reading_id` as "UUID, version 7 … Server-assigned", which is text and never a JSON number. The capture teaches the right rule, but on a field that RVW's model never sends as a number.
- Fix: rename the field in the trap files and captures, for example `legacy_job_id` or `partner_ref`. Alternatively, add one sentence saying RVW's own `reading_id` is a UUID string for exactly this reason.

### m4 (minor): sample rows for the same meter disagree between T04 and T05; c09 serials do not follow the pages' pairing
- Where:
  - P02-T04 project `readings_sample.csv`: "40012346,RV22000001,118200,2026-11-01…" then "117900,2026-12-01" (rejected as lower). P02-T05 project `readings.csv`: "40012346,RV22000001,118200,2026-12-01T09:00:00Z".
  - `labs/p02-t05/key/sizes.sh` (c09) generates serials as `f"RV23{a:06d}"`, so account 40012345 → `RV23012345`. Pages T01, T04 and T05 pair 40012345 with `RV23104567` throughout (8 times).
  - Data dates: data-model reading 40 = 472,345 on 15 April 2026; T04 and T05 use 472,345 on 1 November 2026.
- Fix: in T05, use 117,900 → 118,500 on 1 Jan 2027, or keep T04's dates. Add a serial rule for the sample set to `rvw_data_model.md`, or state that c09's serials are synthetic. Note in the data model that pages may shift the sample's dates.

### m5 (minor): field name `read_on` in P02-T04 against the data model's `read_at`
- Where: P02-T04 §02 c04: `Reading(read_on=datetime.date(2026, 11, 1), register_litres=472345)`.
- Problem: the data model's field is `read_at` (a UTC timestamp). The project section of the same page uses `read_at`. A learner carrying `usage.py` into rvw-tools gets two names.
- Fix: either rename it to `read_at` holding a date (and say why it is a date here), or add a sentence explaining that `usage.py` takes dates only.

### m6 (minor): P02 meta descriptions drop the template version string
- Where: `<meta name="description">` of all five P02 pages: "Solution Architecture · P02-T01 Programs, languages and runtimes · Phase 02 Software Engineering for Architects · Working tier".
- Problem: every P01 topic page (15/15) has "Solution Architecture · Topic page · P01-Tnn … · template v1.3-SA", which matches `topic_template.html`. No P02 file contains "v1.3-SA" anywhere, although each log entry says "template v1.3-SA". The P02 pages are consistent with each other, but not with P01 or the template.
- Fix: "Solution Architecture · P02-T0n … · Phase 02 … · Working tier" → "Solution Architecture · Topic page · P02-T0n … · template v1.3-SA" (or add the version and keep the phase and tier).

### m7 (minor): build log word count for P02-T05 does not reproduce
- Where: log entry "P02-T05 topic page": "4,305 prose words (`tools/wordcount.py` …)".
- Evidence: `python3 tools/wordcount.py project/p02/p02-t05-data-formats.html` → 4,299. The page's SHA-256 matches the log (`5220ab87…`), and the page rebuilds byte for byte, so the logged figure is wrong (by 6). The repo has one commit, so `wordcount.py` cannot have changed after the build.
- Fix: a correction entry "4,305 prose words" → "4,299 prose words".

### m8 (minor): build log says P02-T01 has 15 marker tables; the page now has 16
- Where: log "P02-T01 topic page": "15 marker tables". The PetClinic entry added a new block "with markers 6–10 explained in the project's marker table", and the page now has 16 `#/Line/Meaning` tables (the new one starts at marker 6). The entry was not corrected, although T02's equivalent was ("14 → 16").
- Fix: a correction entry "15 marker tables" → "16 marker tables".

### m9 (minor): open items in the P02 log that were never closed
- T05 page entry: "`tools/start_docker.sh` may need the same change" (`setsid nohup dockerd`). `tools/start_docker.sh` still uses `nohup dockerd … &`, unchanged in the single repo commit.
- Plan §5.4 says the kit scripts would be added "at the latest during P02-T01". `CLAUDE.md` still lists `xcheck.py`, `fix_qbank_links.py` and a shared page builder as "still to be added". The five topics each carry their own builder copy, and the T04 build error came from this ("The assembler, copied from P02-T03, put T03's build folder first on Python's import path"). T01 and T02's `page.py` still insert `/home/claude/p02t0N/build` into `sys.path`, so a stale folder at that path would be imported first.
- P02-T02: pull request 3 on GitHub was "left open: there is no second account to approve it". No later entry closes or records it.
- Fix: log each item as open, or close it. Make `page.py` insert its own folder (as T04's fix did) in T01 and T02.

### m10 (minor): P02-T05 sends Parquet and Avro to "P03" generally
- Where: P02-T05 §02 "Other formats": "Parquet and Avro … P03 uses them"; bank Q108 explanation "P03 uses it" (for Avro).
- Problem: the syllabus places Avro on event streams with schema registries in P09-T13 ("Event design and contracts … schema registries"). Columnar files belong to P03-T06 (analytics platforms, with the P03 lab's DuckDB lakehouse) and P08-T07. No P03 topic names Avro.
- Fix: "P03 uses them" → "P03-T06 meets Parquet in analytics platforms, and P09-T13 meets Avro with schema registries"; Q108 explanation → "P09-T13 uses it with schema registries."

### m11 (minor): P02-T04 re-teaches lock files without pointing back to P02-T01
- Where: P02-T04 §02 venv sub-section: "pyproject.toml states compatible ranges; a lock file records the exact versions, ideally with a hash of each file … that were tested together". P02-T01 §02 "Libraries, package managers and lock files" already teaches ranges against lock files, with checksums, across four ecosystems.
- Problem: this is the one point taught twice in T01–T05. The plan has T01 own the concept and T04 the Python mechanics. Every other repeat between the two pages carries a back-reference ("P02-T01 explained how CPython compiles…").
- Fix: open the paragraph with "P02-T01 explained ranges and lock files across four ecosystems; in Python, …" and cut the restatement.

### m12 (minor): P02-T04's higher-education scenario restates its own worked example
- Where: §11 "Only one person could run it", whose lesson is "give it the handover treatment: a project file, a lock file, an entry point, a README, and a second person who has run it". §04 worked example "Making a script reproducible for handover" gives the same list.
- Fix: change the scenario's lesson or cause, for example a notebook's hidden state from cells run out of order.

### m13 (minor): P02-T05's CSV misconception overlaps P01-T02's anti-pattern
- Where: P02-T05 §12 "CSV is a standard everyone follows." (reality: "Every CSV interface needs its dialect written down"); P01-T02 §07 "It's just a CSV." (fix: "state encoding, BOM, line endings and length counting in every interface specification").
- Problem: there is a partial overlap (write the file's conventions down). T05's belief adds delimiters and quoting, so this is weak. A cross-reference would make it clearly additive.
- Fix: add "(P01-T02 covered the encoding half)" to the reality.

### m14 (minor): register flags triggered by P02's Docker version
- Where: "Docker default address pools" ("recheck when Engine 29.10 or later is captured") and "Docker routing between bridge networks" ("recheck on Engine 29.10 or later").
- Problem: P02-T01 to T05 now run on Engine 29.10.1, so the trigger for both re-checks has happened. P02 did not exercise either behaviour, so nothing is wrong yet, but the flags are now due.
- Fix: re-run the two observations on 29.10.1 at the next register pass, or reword the flags.

### m15 (minor): the build plan's data-model field list is stale
- Where: plan §5.1: "`reading_m3`: decimal, 3 places".
- Problem: `rvw_data_model.md` (6 Dec) replaced it with `register_litres` as integer litres ("Never a float"), and every P02 page follows the data model. The plan was not updated, although its header says "Change this file when a decision below is made."
- Fix: "`reading_m3`: decimal, 3 places" → "`register_litres`: integer litres, shown as m³ to 3 places (see `rvw_data_model.md`)".

### m16 (minor): P02-T02's lab image tag disagrees with the build kit and reads as a product name
- Where: P02-T02 §10: "run docker build -t gitlab-p02 ." and "docker run --rm -it gitlab-p02". The README and log use `p02t02lab`.
- Problem: on a page that distinguishes Git from GitHub, "gitlab" reads as the GitLab product, and the name differs from the kit's.
- Fix: "gitlab-p02" → "git-lab-p02" or "p02t02lab".

### m17 (minor): procps-ng's upstream version in the register is out of date
- Where: register "Lab tools in the Ubuntu 26.04 archive": "procps-ng 4.0.4 (4.0.6)".
- Evidence: the GitLab tag page https://gitlab.com/procps-ng/procps/-/tags/v4.0.7 shows procps-ng 4.0.7, dated 12 August 2026. The 5 Dec reviewer's "4.0.7" was right.
- Fix: "(4.0.6)" → "(4.0.7, 12 August 2026)", checked 15 Dec 2026.

## Carry-overs from build plan §1

| Item | State on 15 Dec 2026 | Evidence |
|---|---|---|
| Phase 01 critique threshold (5 of 6, all criticals, ≤1 false alarm, 13 of 18) in the syllabus | **Open.** Also D10's P02 threshold (7 of 8). | `sa_curriculum.html` contains no "false alarm" and no threshold numbers. Every exit verification says only "The critique, scored to the phase threshold". The 6 Dec log asks for both to be added "in one edit". It must be done before `p02-critiques.html`. |
| PAGE/KEY fault in the T01–T12 banks | **Closed, but the plan still lists it as open.** | Script over all 15 P01 banks: PAGE equals the bank's own page and KEY = `sa-qb-p01-tNN` in every one. The log entry of 6 Dec (line 829) already says "the T01–T12 banks never had it". Plan §1 needs updating. |
| T06 `c-plan` anchor | **Closed in fact, not logged.** | `p01-t06-ip-addressing-subnets-and-address-planning.html` has `id="c-plan"` ("Planning address space that never overlaps"). The links from `p01-cheat-sheet.html` (1) and `p01-reference.html` (2) resolve in the flattened copy. Log a one-line confirmation and update plan §1. |
| Managed-disk price row | **Open.** | No register row prices Azure managed disks: only "Azure Premium SSD and Premium SSD v2" (performance) and "Cloud storage unit conventions". `p01-labs.html` still states the disk cost "as pence without a figure". |
| procps-ng upstream version | **Open, and the register is now known to be out of date.** | See m17: 4.0.7 was released on 12 Aug 2026; the register says 4.0.6. |
| Welsh toolkit priority (must/should) | **Open.** | The row still reads "3.1 (must) … 3.2 (must)", last checked 1 Dec 2026. No later log entry confirms it. Not re-checked here. |
| AWS WAF 2027 fees | **Open.** | The row was last checked 5 Dec 2026; its status is "Verified; changes 1 February 2027"; the P01-T15 cross-check entry says "not re-checked". No P02 entry touches it. Not re-checked here. |

## Judgement calls

1. **Hero chip hue.** The shared CSS sets `.hero .tags .chip{--h:198}` (P01's hue) and `section.sec{--h:198}` as a default. P02 pages override sections and the nav with 262 but not the hero chips, so P02's key-concept chips are P01's colour. The template does the same, so this conforms. If phase hue should apply everywhere, add `style="--h:262"` to the hero chips through the builder.
2. **Worked examples repeat, and RVW-203 is pre-empted.** P02-T02's review of Ben's `usage.py` and P02-T04's review of the supplier's `summary.py` flag the same three issues: a hard-coded live key, float for m³ or money, and `requests.post` with no timeout or status check. Plan §7 seeds RVW-203 with exactly these, plus a bare except, which T04 also flags. Recommendation: when building RVW-203, seed different flaws (string-built SQL, first-page-only pagination and naive datetimes are still unused), or accept that the ticket checks recall.
3. **Break-fix candidates now match page cards.** Three of plan §7's proposed break-fix additions now duplicate P02 cards: "naive-datetime readings shifted an hour" is T04 `f-naive`, "YAML `no` parsed as False" is T05 `f-norway`, and "a secret committed and then deleted" is T02's leak example and captures c09/c10. Prefer "a CSV export broken by a comma in an address", "a 422 storm after a field rename" and "a JOIN that double-counts" (none taught as a card yet).
4. **RVW identifiers.**
   - P02-T03's board uses RVW-3xx and RVW-401/402 as backlog keys, and P02-T02 uses RVW-212. The syllabus uses RVW-301…303 and RVW-401…404 as P03 and P04 ticket IDs, so a learner may read the board items as phase tickets. Consider a project prefix such as `RVWT-` for backlog items.
   - ADR numbering is `ADR-021` in P02-T01 but `ADR-P01-002` in the P01 tickets key and `rvw_estate.md`. Pick one scheme.
5. **Bank layer mix.** P02 banks are 76–83% Recall and 10–16% Applied. The P01 banks are 50–66% Recall and 22–34% Applied. S8 sets no split, so this is not a breach. But Judgement (the decisions the topic trains) is 6–8% in P02, against 10–30% in P01. Worth a look by the per-topic reviewers.
6. **P02-T01 `f-oom` against P01-T01's out-of-memory card.** These are related but not a repeat: P01-T01 says "if a runtime heap is the limit, raise the heap", while T01 says "a heap set to the container limit leaves no room for non-heap memory". I recommend one sentence in T01 that points to P01-T01's card.
7. **T04's typosquatting scenario.** It sits near P07-T06 (supply chain, which T04 defers) and P02-T11 (slopsquatting). It is acceptable at scenario level. P02-T11 should be built so that it does not repeat it.

## Checked and fine

- **Versions agree across pages, banks and register:** Python 3.15.3; `python:3.15-slim` (Debian 13.8, pip 26.3); 3.15 supported to October 2031 (T01 and T04); Docker Engine 29.10.1 (T01 text; the register covers T02–T05); Node.js v26.15.0 (T01, T05); Git 2.53.0 archive and 2.56.1 upstream, 2.98 RCs, 3.0 in spring 2027; uv 0.13.15; CPython 3.14.11 from uv; Temurin 25.0.5.1; PyYAML 6.0.5, ruamel.yaml 0.19.1, lxml 6.2.1, defusedxml 0.7.1, jsonschema 4.26.0; tabulate 0.10.0.
- **Prices:** £1 = US$1.30 on every converted price (T01 ×4, T02, and the banks).
  - Container Apps: US$27.59 / 55.19 / 110.38 → £21.23 / 42.45 / 84.90; idle £6.06 / 12.13 / 24.26.
  - Oracle: US$157,200 ≈ £120,923; bank: 800 employees = US$54,160.
  - GitHub: Team £76.92 a month and £923 a year; Secret Protection £365 and £4,385.
  - Bank figures: 40 users £123.08; Container Apps US$30.24 ≈ £23.26 and US$8.64.
  - All recomputed in Python and all match their register rows.
- **Other figures:** T03 Little's law (4.05, 12.4, 4.8); sprint and PI costs; T04 bill £27.7443 → £27.74 against £27.75; 120 × 12.5 s = 25 min ≈ 104 h a year; T05 gzip ratio 1.147 and 54,662 bytes; T02 timestamps 1797325200 = 09:00 UTC and 1797328800 = 10:00 UTC on 15 Dec 2026.
- **RVW formats:** account numbers are 8 digits starting with 4 everywhere (55 occurrences; the 7- and 10-digit ones are deliberate invalid or padded cases); serials are `RV` plus 8 digits (38 occurrences; shorter ones are deliberate); `register_litres` as integer litres with m³ for display only (T01, T04, T05); `read_at` UTC with `Z`; `source` values from the model; the unusual-use flag at 2,000 litres a day; a lower reading rejected; a replacement starting at 0. Account-and-serial pairs are consistent across pages (40012345/RV23104567 ×8, 40012346/RV22000001 ×4, and so on). 472,345 → 472.345 m³ is consistent with P01-T15.
- **People:** Asha Patel and Ben are used only in T02, consistently (the `alice`/`bob` clone names are explained at marker 1). T02's 25-person team and T03's 3 × 8 developers are compatible.
- **Links:**
  - Every `href` in the ten P02 files and both P01-T15 files resolves, apart from `p02-t06-calling-apis-from-code.html` (expected: not built), which T05's page and bank use 2 times each.
  - P01-T15's page and bank both link to `p02-t01-programs-languages-and-runtimes.html`, which exists.
  - Every bank's `PAGE` is its own page; all 157 bank anchors across T01–T05 exist on their pages.
  - The "Next" links chain T01 → T05 → T06, and the syllabus anchors `#p02-t0N` and `#phase-p02-software-engineering-for-architects` exist.
  - In-text references to P01-Tnn, P04-T11, P05-T08, P05-T15, P07-T06, P07-T09, P03-T10 and P11-T01 match the syllabus topics.
  - Prerequisites match plan §6 for all five pages.
- **Template:**
  - Sections 01–12 are present and in order on all five pages, each ending at "Common misconceptions", with only the standard footer navigation after it (no build footer).
  - The CSS is byte-identical across the five pages and P01-T15 (page CSS hash `32f7a3d4d9`, bank CSS `86936dbc2e`); shared JS blocks are identical.
  - Hue 262 is on all 12 sections and 12 nav links of every page; the bank metadata hue is 262; the title format is the same as P01.
- **Rebuilds:** all five pages rebuild byte for byte from `labs/p02-tNN/build/` (SHA-256 `8140145b…`, `70f02dd1…`, `c09ef253…`, `d2fd7904…`, `5220ab87…`, as logged). Captures therefore match their files by construction.
- **Build-log claims checked and correct (16):**
  - Word counts: T01 5,213, T02 4,434, T03 4,881 and T04 4,330 are correct (T05 is not; see m7).
  - Bank totals and layer splits: 149 (113/22/14), 135 (105/19/11), 178 (147/19/12), 186 (150/23/13) and 174 (142/20/12).
  - A–D spreads: 38/37/37/37, 34/34/34/33, 45/45/44/44, 47/47/46/46 and 44/44/43/43.
  - Distinct anchors: 31, 33, 33, 30 and 30.
  - No correct option longest by more than 3 characters and no duplicate options in any bank; the alternating-answer scores 75, 68, 89, 93 and 87 are consistent.
  - KEY `sa-qb-p02-t0N` in each bank.
  - Marker tables: T02 16, T03 3, T04 10, T05 10.
  - Register header: 193 verified, 1 assumption and 12 to verify, which add to the 206 parsed rows.
  - Page SHA-256s for all five pages.
  - Open items closed later: T03, T04 and T05's "bank link has no target" (closed); T01's "register rows not applied" (closed); T01's PetClinic "not executed" (closed); T02's "PR left to Lab 1" (corrected).
- **Register rows added on 15 Dec:** all 17 new P02 rows carry "Last checked 15 Dec 2026", a source (publisher pages, or the repo's capture paths for the four lab-behaviour rows) and a status. Their "Used in" values name the right topics, except the gaps in M10.
- **No other repeats found:** apart from the pairs above, T01–T05's cards, anti-patterns, scenarios and misconceptions are distinct from each other and from all of P01's. The pairs checked and found distinct include T04 `f-naive` against T05 `f-dates`, T04 `f-venv` against P01-T03 "The scheduled job that always succeeds", T02's revert myth against its health scenario (linked deliberately), and T03 `f-done` against water-Scrum-fall.
- **"Defer" and "Do not repeat":** UTF-8, BOM, CRLF and Base64 are referred to P01-T02 (T02, T04, T05); CI, branch protection and signing go to P07 or P07-T06; the secret store goes to P04-T11; validation libraries go to P02-T09; tests and ruff go to P02-T07; timeouts go to P02-T06; package invention goes to P02-T11. Each matches the plan and the syllabus, except M9.
