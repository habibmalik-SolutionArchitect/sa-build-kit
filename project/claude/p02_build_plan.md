# P02 build plan — Software Engineering for Architects

Planning document for every P02 output, written 6 December 2026 against `sa_curriculum.html` (S1–S16 and the P02 entry), `build_log.md` (P01, to 5 December 2026), `claude/rvw_estate.md` and `volatile_facts.html`. This is a plan, not a build record: each output's build is still logged in `build_log.md` (S16). Change this file when a decision below is made.

---

## 1. Where things stand

- **P01:** all 15 topic pages and question banks are built, reviewed and cross-checked (S16 cross-file check done 5 Dec). P01's other S3 outputs are built too (drill pack through capstone brief, runs 1–11c in the build log, 6 Dec 2026), so P02 can start (D1). Carry-overs from those runs: the Phase 01 critique threshold (at least 5 of 6 flaws, all criticals, at most one false alarm, 13 of 18) is not yet in the syllabus; the T01–T12 banks were not checked for the PAGE/KEY fault; T06's `c-plan` anchor is unconfirmed; the register needs a managed-disk price row. Three items are still unconfirmed: the procps-ng upstream version, the Welsh toolkit's priority, and the AWS WAF 2027 fees.
- **Carry-overs as of 15 Dec 2026 (independent review of P02-T01 to T05):** closed: the PAGE/KEY check (all 15 P01 banks name their own page and key), T06's `c-plan` anchor (present; the cheat-sheet and reference links resolve), and the procps-ng upstream version (4.0.7, 12 August 2026, now in the register). Still open: the critique thresholds in the syllabus (P01: 5 of 6 …; P02: D10), to be added before `p02-critiques.html`; the managed-disk price row; the Welsh toolkit's priority; the AWS WAF 2027 fees.
- **Links already pointing into P02:** the P01-T15 page and bank footers link to `p02-t01-programs-languages-and-runtimes.html`.

## 2. Phase facts

| Item | Value |
|---|---|
| Phase | P02 Software Engineering for Architects (Part A · Foundations), requires P01 |
| Hue | 262 (from the curriculum's phase table) |
| Topics | 11, all Working tier (4,000–6,000 prose words each, S5) |
| Certification | none after P02, so no cert-prep page |
| FinOps simulations | not required (P04 onwards, S12) |
| Whiteboard | warm-up only, 20 minutes (S11: full sessions from P05) |
| Break-fix | required (hands-on phase, S7): 6–10 scenarios |
| Capstone | `rvw-tools` and the RVW-201 specification under `02-software/` |

## 3. Output inventory (S3 applied to P02): 40 files

| # | Output | File(s) | Notes |
|---|---|---|---|
| 1–22 | 11 topic pages + 11 question banks | `p02-tMM-slug.html`, `…-questions.html` | Built alternately, page then bank (S16). T08 is `p02-t08-what-an-api-is-and-api-styles.html` (index corrected 6 Dec, D11) |
| 23 | Drill pack | `p02-drills.html` | Syllabus sets: API-style selection; HTTP status and error handling; SQL reading; "spot the bug" in Python snippets. Also rapid-fire and calculation sets, and spaced repetition of P01 misses (S8) |
| 24 | Decision cheat sheet | `p02-cheat-sheet.html` | S13 |
| 25 | Pattern and service reference | `p02-reference.html` | S13: libraries, commands, status codes, error strings, by topic and by design question |
| 26 | Guided labs | `p02-labs.html` | 5 labs (§6) |
| 27–28 | Tickets + key | `p02-tickets.html`, `p02-tickets-key.html` | RVW-201, RVW-202, RVW-203 |
| 29–30 | Critique + key | `p02-critiques.html`, `p02-critiques-key.html` | AI-generated OpenAPI document + Python client, 8 flaws, 40 min |
| 31–32 | Interrogations + key | `p02-interrogations.html`, `…-key.html` | S9 needs at least 2; the syllabus names 1 (§7) |
| 33–34 | Whiteboard warm-up + key | `p02-whiteboards.html`, `…-key.html` | 20 min: components and calls of the meter-reading service |
| 35–37 | Break-fix pack | `p02-breakfix.html`, `…-key.html`, `p02-breakfix-scripts.zip` | The syllabus names 4; S7 needs 6–10 (§7) |
| 38–39 | Exit verification + key | `p02-exit.html`, `p02-exit-key.html` | 2 hours, pass/fail |
| 40 | Capstone brief | `p02-capstone.html` | `02-software/` layout and definition of done |

## 4. Carry-forward rules from P01 (apply to every P02 output)

- Template v1.3-SA, sections 01–12, ending at Common misconceptions; no build footer.
- First-use audit in reading order with an automatic acronym and product sweep; markers on every capture are matched by table rows and checked per block.
- Real captures from the lab, rendered from capture files by script so output lines match by construction. Every "not executed" item is disclosed on the page and in the log.
- Figures computed in `calc.py`; prices from the Azure Retail Prices API or provider pages, in GBP, dated and marked illustrative, at £1 = US$1.30.
- `wordcount.py` method from the 5 Dec review: `<p>` and `<li>` in Sections 01–12, with callouts and `ol.diag` counted.
- Banks: one question per testable point; Applied numbers differ from the page's; seeded shuffle with an even A–D spread; no correct option longest by more than 3 characters; keyboard run at 1440 px, 390 px and with storage blocked.
- Failure cards, anti-patterns, scenarios and misconceptions are distinct on each page **and from P01's** (the 5 Dec review found repeats across topics; check against P01's items before drafting).
- Independent review by fresh agents, not forks: forks proved weaker in P01.
- Lab containers: `ubuntu:26.04` after `apt-get upgrade`, or the latest official image tag (`python:3.15-slim`), with versions in the register.

## 5. Shared foundations to fix before T01

These keep eleven pages, five labs, three tickets and the critique consistent.

1. **Canonical meter-reading data model. Done 6 Dec:** it is in its own doc, `claude/rvw_data_model.md`, rather than `rvw_estate.md`, so pages can cite one short file. Fields:
   - `reading_id`
   - `account_number`, with its format
   - `meter_serial`, with its format
   - `register_litres`: integer litres, shown as m³ to 3 places (see `rvw_data_model.md`)
   - `read_at`: ISO 8601 UTC
   - `source`: customer, smart or estimated
   - `submitted_at`
   - an idempotency key for submissions

   Validation rules: no reading lower than the last, unless the meter has been replaced. A sample data set: about 50,000 accounts × 40 readings, as in the P01-T15 lab, so the T10 database and P01-T15's figures agree.
2. **The `rvw-tools` storyline.** It shows how the repository grows topic by topic.
   - T02: create the repository and make the first pull request.
   - T04: `rvw-tools` reads a readings file, validates it and summarises it.
   - T05: convert between formats.
   - T06: a client for a paginated API.
   - T07: tests, linting, type checks and CI.
   - T09: the meter-reading API service.
   - T10: PostgreSQL storage and queries.
   - T11: a feature built with an assistant.

   The capstone is the end state. D5, decided: T09 stores readings in an in-memory dict behind a small repository class, because SQL is not taught until T10. T10 swaps that class for a PostgreSQL one without changing the API's routes, which shows why the abstraction was worth having.
3. **Lab "open-data" API (D2, decided).** A containerised RVW open-data mock is the primary source for Labs 2 and T06. It has offset and cursor pagination and fault switches: slow, 429 with `Retry-After`, 503, a page that hangs, and a truncated last page. It doubles as the target for the break-fix scenarios. One optional step calls a real UK open-data API with pagination; pick it on the build day and record it in the register. The page's captures come from the mock only, so they are reproducible.
4. **Build kit kept between sessions (D6, decided).** P01's sandbox lost `wordcount.py`, the page builder and the bank kit, and each had to be rewritten. The kit goes in a private GitHub repository: `wordcount.py`, the page builder, `bankkit/`, `xcheck.py`, `fix_qbank_links.py` and the template CSS and JS. It is cloned at the start of each build session, and changes are committed at the end. The learner creates the repository and adds it to the session, and its name is recorded in this plan.
   **Build log (decided 6 Dec):** the master copy of `build_log.md` lives in the same repository. In each session it is cloned and new entries are appended. A script checks that every byte above the new entries is unchanged, then the change is committed and the file is uploaded to the project as a mirror (`project_write` from the file on disk, never retyped). The project copy is for reading; the repository copy is the record.
   **Set up 6 Dec 2026:** repository `habibmalik-SolutionArchitect/sa-build-kit` (private), seeded with the attached log and appended with `tools/append_log.py` (65 → 68 entries, prefix unchanged). The project mirror matches it (SHA-256 `ed250fb3…`). `CLAUDE.md` in the repository describes the routine. The other kit scripts are added as they are rebuilt, at the latest during P02-T01.
5. **Register rows prepared before drafting.** Verify on the build day, not from memory:
   - Python libraries: FastAPI, Pydantic, Uvicorn, httpx and/or requests, pytest, pytest-mock or respx, ruff, mypy, coverage, PyYAML, lxml or defusedxml, psycopg, openapi-spec-validator, a client generator (openapi-python-client or OpenAPI Generator), and a linter (Spectral or Redocly).
   - Images and tools: the `postgres:18` image, the GitHub CLI and GitHub Actions free minutes.
   - Runtime LTS versions for T01: Java (Temurin), .NET and Node.js.
   - AI coding assistants and their plans for T11: Copilot, Claude Code, Cursor and Codex.
   - Standards: the Scrum Guide and SAFe versions.
   - **Checked 6 Dec (build log):** every library has cp315 wheels for x86-64 and arm64, and the whole stack installs and imports on CPython 3.15.2. FastAPI emits OpenAPI 3.1.0. Original risk, now cleared: a library without wheels for Python 3.15 (pydantic-core, psycopg binary, lxml). Check first. If one lags, record it in the register and the log, and say on the page which Python the lab uses (S6 allows an older version only with a stated reason).

## 6. Topic plans

All Working tier. Prerequisites are proposed; confirm each at build time. "Defer" means another topic owns the point, so the page points there instead of teaching it.

### P02-T01 Programs, languages and runtimes
- **Prereqs:** P01-T03, P01-T04.
- **In:**
  - source code, compilation, interpretation, bytecode and JIT;
  - runtimes and ecosystems: CPython; the JVM (Java); .NET (C#); Node.js (JavaScript, TypeScript);
  - libraries, package managers and lock files (pip, Maven/Gradle, NuGet, npm);
  - reading an unfamiliar project: entry point, configuration, dependency manifest, build file;
  - reading C#, Java and TypeScript at a reading level (R3 merge of old P02-T12);
  - what a stack implies for hosting (runtime images, cold start, memory), skills and hiring, and cost.
  - Also "application performance and runtimes", which P01-T15 deferred to P02.
- **Defer:** containers as hosting (P01-T04), building images (P07-T07), front-end architecture (see D7).
- **Lab:** one tiny "hello meter reading" program in four ecosystems, using official images: python, eclipse-temurin, dotnet/sdk, node. Capture image sizes, start-up time and memory, and the dependency trees.
- **Project:** read a supplied unfamiliar repository (Java or C#) and find its entry point, configuration and dependencies.
- **Risk:** four ecosystems in 4,000–6,000 words. Keep each to a reading level.

### P02-T02 Git and collaborative development
- **Prereqs:** P02-T01, P01-T03.
- **In:**
  - repositories, commits, the object model at concept level, branches and merges (fast-forward and three-way);
  - conflicts, rebase against merge, revert against reset;
  - pull requests and code review (what to look for, how to comment);
  - trunk-based development against long-lived branches;
  - `.gitignore`, and secrets in history (why deleting them is not enough; rotate first);
  - `.gitattributes` line endings (P01-T02 introduced `eol=lf`; reference it, do not repeat it).
- **Defer:** CI/CD pipelines (P07), branch protection detail (P07).
- **Lab:** local Git 2.56 in a container, plus a GitHub repository for pull requests. Capture `git log --graph`, a real conflict, a revert, and `git log -p` finding a leaked secret.
- **Project:** the Git workflow (overlaps Lab 1). Keep the project to a local core and let the lab add GitHub.
- **Risk:** Git 3.0 may ship during the build (register flag).

### P02-T03 Delivery lifecycles and agile working
- **Prereqs:** P02-T02.
- **In:**
  - waterfall and its gates;
  - agile values;
  - Scrum: roles, events, artefacts and the Scrum Guide version;
  - Kanban: WIP limits, flow, lead and cycle time;
  - user stories, INVEST, acceptance criteria (Given/When/Then), the definition of ready and the definition of done;
  - estimation (story points, relative sizing) and its abuse;
  - SAFe at Awareness level (ART, PI planning);
  - where an architect fits in each: architecture runway, enablers, spikes;
  - public-sector context: the GDS service manual phases (discovery, alpha, beta, live) and the Service Standard. These pass the scope test for public-sector roles; verify the current versions.
- **Defer:** architecture governance and design authorities (P05), ITIL (P07-T11).
- **No lab.** Hands-on project (D4, decided): about 45 minutes, no tools needed. Write and split five stories for "customer submits a meter reading", with acceptance criteria (Given/When/Then) and a definition of done, then estimate them by relative sizing. The deliverable is the story set, committed to `rvw-tools/docs/`.
- **Numbers:** Little's law (WIP = throughput × cycle time) as the calculation.

### P02-T04 Python fundamentals
- **Prereqs:** P02-T01, P01-T02, P01-T03.
- **In:**
  - types (int, float, str, bytes, bool, None, list, dict, tuple, set), control flow, functions, modules and packages, exceptions, files and context managers;
  - classes at a basic level and dataclasses;
  - type hints;
  - virtual environments, `pyproject.toml`, pinned dependencies and lock files. D3, decided: `venv` + pip is the main path (pinned `requirements.txt` produced with `pip freeze` or pip-tools). uv is then taught in full as the alternative: `uv init`, `uv add`, `uv.lock`, `uv sync`, `uv run`, and its Python version management. A comparison table covers speed, lock-file format, what CI needs and when each is chosen. The labs give both command sets, and register rows cover pip and uv;
  - `if __name__ == "__main__"`, exit codes (refer back to P01-T03), `argparse`, `logging`;
  - str against bytes (refer back to P01-T02);
  - Decimal for money and meter readings. P01-T02 deferred float representation to P03, but no P03 topic teaches number representation, so T04 teaches the practical rule (Decimal for money and readings) and why binary floats cannot hold most decimal fractions exactly, at the depth that rule needs.
- **Defer:** testing (T07), HTTP (T06), data formats (T05).
- **Lab:** `python:3.15-slim`.
- **Project:** `rvw-tools` v0: read a readings CSV, validate it, report the bad rows, exit non-zero on error.

### P02-T05 Data formats
- **Prereqs:** P02-T04, P01-T02, P01-T12.
- **In:**
  - JSON: types, numbers and precision, dates as strings, `json` module;
  - YAML: indentation, the "Norway problem" in YAML 1.1 against 1.2 parsers, anchors, `safe_load` against `load`;
  - XML: elements, attributes, namespaces, XPath basics, and XXE with `defusedxml`;
  - CSV: quoting, delimiters, embedded newlines, `csv` module, Excel's habits. This is explicitly deferred from P01-T02.
  - schemas at concept level: JSON Schema and XSD;
  - converting between the four in code.
- **Do not repeat:** UTF-8, BOM and CRLF (P01-T02); Base64 (P01-T02).
- **Defer:** data modelling and schemas in depth (P03), message formats and canonical models (P09).
- **Lab captures:** each trap reproduced: YAML `no` → False, a CSV comma in a field, a JSON large integer, a leading zero in an account number, an XML namespace miss.
- **Project:** a converter in `rvw-tools`.

### P02-T06 Calling APIs from code
- **Prereqs:** P02-T04, P02-T05, P01-T08, P01-T09, P01-T12, P01-T13.
- **In:**
  - HTTP clients in Python (httpx or requests; pick one, mention the other);
  - sessions and connection reuse in code (P01-T08 taught why);
  - authentication headers in code: API key and bearer token, read from the environment and never hard-coded;
  - timeouts in code (connect, read, total), and the defaults that hang forever;
  - retries with exponential backoff, jitter and a retry budget;
  - pagination styles (offset/limit, page number, cursor, `Link` header) and the "first page only" bug;
  - error handling: status checks, exceptions, problem details;
  - rate limits seen from the client;
  - logging request IDs.
- **Do not repeat:** P01-T12's retry contract by status code, `Retry-After`, idempotency keys and the timeout chain. Apply them in code and link to them.
- **Defer:** OAuth flows (P06), resilience patterns such as circuit breakers in depth (P08).
- **Lab:** the D2 API, with fault switches (slow, 429, 503, a page that hangs).
- **Calculation:** pages × round trips; backoff schedule totals.
- **Project:** the `rvw-tools` client (the core of Lab 2).

### P02-T07 Testing and code quality
- **Prereqs:** P02-T04, P02-T06.
- **In:**
  - unit and integration tests, and the test pyramid;
  - pytest: assertions, fixtures, parametrisation;
  - mocks and fakes (`unittest.mock`, respx or pytest-httpx), and over-mocking;
  - a test with no assertion, and a test that always passes;
  - coverage and what it does not prove;
  - linting and formatting (ruff), type checking (mypy);
  - pre-commit hooks;
  - a minimal GitHub Actions workflow that runs the checks automatically.
- **Defer:** pipelines in depth (P07), contract testing (P09), performance testing (P08-T09).
- **Project:** add meaningful tests to `rvw-tools`, then break the code and watch them fail.
- **Register:** GitHub Actions free minutes for private repositories.

### P02-T08 What an API is, and API styles
- **Prereqs:** P01-T12, P02-T05.
- **In:**
  - what an API is (contract, interface, consumer, provider);
  - REST, building on P01-T12's concept-level treatment: resources, uniform interface, HATEOAS as a term, maturity levels;
  - RPC and gRPC: Protocol Buffers, HTTP/2, streaming, the browser limits;
  - GraphQL: schema, queries, over-fetching and under-fetching, N+1 queries, caching difficulty;
  - SOAP and WSDL: why it persists in public-sector and SAP estates;
  - webhooks: signatures, retries, verification;
  - synchronous against asynchronous at a pointer level;
  - a comparison table and a selection procedure.
- **Defer:** API design in depth, versioning strategy and API-led layers (P09-T04 contracts, P09-T05 versioning, P09-T03 and P10-T09 API-led layers); events and messaging (P09, P10).
- **Lab captures:** the same "get reading" call in REST, gRPC (grpcurl), GraphQL and SOAP, with byte counts and round trips.
- **Project:** call each style against small local servers.

### P02-T09 Building and describing a small API
- **Prereqs:** P02-T04, P02-T05, P02-T07, P02-T08.
- **In:**
  - FastAPI: routes, path and query parameters, Pydantic models and validation (422), status codes, error handlers producing problem details (P01-T12), dependency injection at a basic level;
  - Uvicorn and ASGI at concept level;
  - the generated OpenAPI document (check whether FastAPI emits 3.1 or 3.2, and say so against the register's OAS 3.2.0);
  - design-first against code-first;
  - validating and linting a specification;
  - generating a client;
  - pagination and idempotency in the API's design;
  - running in a container (P01-T04);
  - at Awareness depth: API keys, bearer tokens and OAuth 2.0 with their risks, including the OWASP API Security Top 10 (R3 merge of old P02-T10);
  - naming the scheme a service should use.
- **Defer:** OAuth and OIDC in depth (P06), API management (P10).
- **Project:** the meter-reading API (Lab 3), plus a generated client calling it.
- **Note:** P01-T12 already shows an OpenAPI 3.2 fragment for `/tariffs`. Reuse its conventions so RVW's API style is consistent.

### P02-T10 SQL fundamentals
- **Prereqs:** P02-T04 (P02-T09 for the storage move).
- **In:**
  - tables, rows, columns, types, NULL and three-valued logic;
  - primary and foreign keys;
  - SELECT, WHERE, JOIN (inner and left) and the duplicate-row trap, GROUP BY and HAVING, ORDER BY, LIMIT;
  - INSERT, UPDATE, DELETE, and the UPDATE without a WHERE;
  - transactions at a basic level;
  - parameterised queries in psycopg, SQL injection with a real demonstration, least-privilege database users.
- **Do not repeat:** indexes, query plans and connection pools (P01-T15). Point to them.
- **Defer:** modelling and normalisation (P03), database choice (P03), replication (P08).
- **Lab:** `postgres:18` with the canonical data set (Lab 4).
- **Project:** answer five business questions; move `rvw-tools` storage to PostgreSQL.

### P02-T11 Working with AI coding assistants
- **Prereqs:** P02-T02, P02-T07, P02-T09.
- **In:**
  - assistants against agents: GitHub Copilot, Claude Code, Cursor, OpenAI Codex, with what each is and how they differ (dated and volatile);
  - specify before generating;
  - small changes;
  - review as if a stranger wrote it;
  - tests as the safety net (from T07);
  - hallucinated APIs and packages, including slopsquatting;
  - licence and data-handling settings;
  - keeping agents away from credentials and production;
  - prompt injection through repository content, at a pointer level;
  - using assistants for explanation and test-writing;
  - a review record.
- **Defer:** LLM mechanics (P12, P13), agent design and permissions (P14).
- **Project:** an agent-assisted feature with a specification and a review log (Lab 5).
- **Risk:** the fastest-moving topic in the phase. It is now on the S16 quarterly re-check list (D8, done 6 Dec). Free tiers and costs must be verified on the build day.
- **Lab 5 and the T11 project (D9, decided):** the core steps are tool-agnostic: specification, prompts, review log and tests, with a table mapping each step to Copilot, Claude Code, Cursor and Codex. They are followed by a **full, detailed Claude Code track**, which is the learner's likely tool. That track covers installing it, `CLAUDE.md`, permission settings, keeping credentials out of reach, plan-first prompting, reviewing diffs, running the tests, and recording what was corrected. Its plan and cost are stated in pounds, and the version is checked on the build day.

## 7. Phase practice outputs

**Guided labs (`p02-labs.html`).** Each is fully written out (S6): objective, topic IDs, cost in pounds (expected £0 with free tiers), every file's full contents, a check after each step, troubleshooting and teardown.

| Lab | Exercises | Notes |
|---|---|---|
| 1 Git workflow: branches, PRs, conflict, revert | T02 | GitHub free account |
| 2 `rvw-tools` v0.1: CLI reading a paginated open-data API with retries and tests | T04–T07 | Depends on D2 |
| 3 Meter-reading API in FastAPI with OpenAPI, validation and tests, in a container | T09, T07, P01-T04 | |
| 4 SQL against local PostgreSQL | T10 | Canonical data set |
| 5 Agent-assisted feature with specification and review log | T11 | Tool-agnostic core plus a detailed Claude Code track (D9) |

Labs must not repeat the topic projects step for step. Where a topic project already covers a lab (T02, T06, T09, T10, T11), either the project is the short in-page core and the lab extends it, or the project takes a different slice. Decide per topic at build time and log it.

**Tickets.**
- RVW-201: OpenAPI for submitting and querying readings. Acceptance: validated specification, consistent errors, pagination, an example for every operation.
- RVW-202: weekly export replacing a spreadsheet.
- RVW-203: review a supplied 200-line inherited script. Build that script with realistic, documented issues:
  - a hard-coded credential;
  - no timeout;
  - SQL built from strings;
  - a bare except;
  - first-page-only pagination;
  - naive datetimes;
  - float money.

  The key lists them all.

**Critique.** AI-generated OpenAPI document plus Python client, 8 flaws, 40 minutes.
- Flaws named in the syllabus: wrong status codes, missing pagination, unsafe query building, invented library functions.
- Four more to choose from the flaw catalogue, for example: a contradiction between the specification and the client; no timeout; a secret in an example; an idempotency claim with no mechanism.
- Pass threshold (D10, decided): at least 7 of 8 flaws found, all criticals found with correct fixes, at most one false alarm, within 40 minutes. This is P01's strictness scaled to 8 flaws. Add it to the syllabus's P02 block together with P01's threshold, which is still open.

**Interrogations (2 needed).**
1. The syllabus one: defend RVW-201 to a sceptical senior developer.
2. Proposed: defend the RVW-203 review, or the T11 feature, to a security architect and a delivery lead. Topics: why the agent was allowed what it was, what the review caught, what would stop a leaked key.

**Break-fix (6–10 needed).** The syllabus names four:
- a client with no timeout that hangs;
- a pipeline failing on an unpinned dependency;
- a silent first-page-only read;
- a test that always passes.

Proposed additions (pick 2–6):
- naive-datetime readings shifted an hour at the clock change;
- a CSV export broken by a comma in an address;
- YAML `no` parsed as False in a configuration file;
- a secret committed and then "deleted" in a later commit;
- a 422 storm after a schema field was renamed;
- a SQL JOIN that double-counts readings.

Each needs a break script, a tested reset script, a three-hint ladder and a randomiser (S7). Check each against the page failure cards and P01's break-fix list (missing return route, firewall drop, wrong DNS record, expired certificate, reduced MTU) so the lessons are distinct.

**Exit verification (2 h).**
- Add a feature to `rvw-tools` through a pull request.
- Fix an agent-generated function that passes its own tests but is wrong, and write the test that exposes it.
- Answer five SQL questions against the lab database (pass at 4 of 5).
- The critique, scored to the threshold.

The key needs the hidden-bug function, its passing test suite and the exposing test.

**Capstone brief.** `02-software/`:
- `rvw-tools/`: source, tests, `pyproject.toml`, lock file, CI workflow and README;
- `api/meter-readings.openapi.yaml` (RVW-201);
- `exports/` (RVW-202);
- `reviews/` (RVW-203 and the T11 review log).

Definition of done: CI green, the specification validates, no secrets (scanned), and a README another learner can run from.

## 8. Build order and effort

1. **(D1, done)** P01 phase outputs are built (learner, 6 Dec 2026).
2. **Shared foundations (§5):** data model into `rvw_estate.md`; register rows verified; Python 3.15 wheel check; build kit saved; lab API decided and built.
3. **T01 → T11:** for each topic, page, S14 checks, then bank, then register rows. In P01 this was roughly one session per page and one per bank.
4. **Independent review** of T01–T11 by fresh agents, in two batches (T01–T05 after T05; T06–T11 after T11), with fixes applied before moving on. P01 left its review until the end, and 10 pages then needed corrections.
5. **Phase outputs** in S3 order (§3 rows 23–40).
6. **S16 cross-file check:** recurring facts, data model, versions, links (including P01-T15 → P02-T01), counts and rendering.
7. **Build log entries** for each output; this plan updated as decisions land.

**Upload constraint (from P01):** replacing a large existing project doc in one session has failed before. Upload each new file once, when it is final. Batch corrections, and hand large re-uploads to the learner when needed.

## 9. Known scope tensions to resolve

- **P02-T08 file name:** resolved. The Topic Index read `p02-t08-what-an-api-is-and-api.html`; it now reads `p02-t08-what-an-api-is-and-api-styles.html` (6 Dec 2026, D11).
- **Front-end architecture (D7, decided: re-point P01-T15):** a search of the whole syllabus found no topic that covers front-end architecture (SPAs, rendering strategies, backend-for-frontend). The nearest are P04-T13 (edge and front doors) and P06-T01 (OAuth flows for single-page apps), and neither teaches it. P01-T15's build-log scope line and its page's scope note (if it has one) should therefore move "front-end architecture" from "Cut to later topics … (P02)" to "Cut as out of scope". **Done 6 Dec:** the page has no scope note, so only the build-log scope line changes. That change is logged as an exact replacement, and the page got one unrelated typo fix. If front-end architecture should be taught after all, that needs a syllabus addition, not just a re-point.
- **Money and floats:** P01-T02 sent float representation to P03. T04 still needs Decimal for meter readings. No P03 topic teaches number representation, so T04 teaches the practical rule and why binary floats cannot hold most decimal fractions exactly (see the P02-T04 entry above).
- **REST and OpenAPI depth:** P01-T12 already teaches REST at concept level and shows an OpenAPI fragment, and P09 owns design in depth. T08 and T09 must add, not repeat.
- **Two Python HTTP libraries:** choose one for every lab and mention the other once.

## 10. Decisions needed from the learner

| ID | Decision | Options (recommended first) |
|---|---|---|
| D1 | Finish P01's phase outputs before P02 pages? | **Decided 6 Dec:** already built (learner) |
| D2 | Paginated API for Lab 2 and T06 | **Decided 6 Dec:** local containerised mock with fault switches, plus one optional real UK open-data API step |
| D3 | Python packaging | **Decided 6 Dec:** pip + venv as the main path, and uv taught in full alongside it |
| D4 | T03 hands-on project | **Decided 6 Dec:** story-writing exercise |
| D5 | T09 storage before T10 | **Decided 6 Dec:** in memory behind a repository class, swapped for PostgreSQL in T10 |
| D6 | Where the build kit lives | **Done 6 Dec:** `habibmalik-SolutionArchitect/sa-build-kit`, which also holds the master build log |
| D7 | Front-end architecture deferral | **Decided 6 Dec:** re-point P01-T15 to "out of scope" (no topic covers it); applied, see build log |
| D8 | Add P02-T11 to the quarterly re-check (S16) | **Decided and applied 6 Dec** |
| D9 | Assistant for Lab 5 | **Decided 6 Dec:** tool-agnostic core plus a detailed Claude Code track |
| D10 | Critique pass threshold | **Decided 6 Dec:** 7 of 8, all criticals, at most one false alarm, 40 minutes |
| D11 | T08 file name | **Decided 6 Dec:** Topic Index corrected to `p02-t08-what-an-api-is-and-api-styles.html` |
