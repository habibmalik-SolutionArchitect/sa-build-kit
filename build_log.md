# Build log — Solution Architecture curriculum

The only record of each output's build (syllabus S14, S16). Outputs carry no build footer. One entry per output or change, newest last. Corrections are logged as exact replacements.

---

## 2026-11-30 · P01-T01 topic page · `p01-t01-what-a-computer-does.html`

- **Template:** v1.2-SA at build; restructured to v1.3-SA the same day (see the spec change below).
- **Versions written against:** Azure Dsv5, Esv5 and B-family size tables; Premium SSD and Premium SSD v2 limits; the constrained-vCPU size list (Microsoft Learn, 30 Nov 2026). AWS EC2 (Elastic Compute Cloud) CPU options documentation. Microsoft SQL Server Product Terms (per core, minimum four licences per virtual operating system environment). Oracle *Licensing Oracle Software in the Cloud Computing Environment* and Technology Global Price List (US$47,500 per Processor). Real captures (`lscpu`, `vmstat`, `free -h`) from a KVM Linux VM, 30 Nov 2026.
- **Checks:** first-use audit in reading order, plus an automatic acronym sweep; this caught early uses of VM, KVM, kernel, hot data, Azure Monitor and others, all fixed. Scope test. Items distinct across failure cards, anti-patterns, scenarios and misconceptions. Every figure recomputed in code. Prices dated and marked illustrative, converted at £1 = US$1.30. Provider-specific behaviour labelled. Self-review against the flaw catalogue. Headless-browser render at 1440 px and 390 px: no errors, no horizontal scroll, every anchor resolves.
- **Not executed:** the hands-on project's Docker and `fio` commands follow documented usage, but no container runtime was available. Exit code 137 after `SIGKILL` and the memory-touching allocation were checked directly.
- **Scope cut:** instruction pipelines, NUMA, cache coherency, CPU instruction sets, RAID, file-system internals, GPU detail (P13-T11).
- **Length:** about 5,100 words of running prose, inside the Working range of 4,000–6,000. Interview and check sections were removed later; the prose figure is unchanged because they were components, not running prose.
- **Volatile facts added:** 10 rows in `volatile_facts.html`. Two are flagged recheck: the D4s_v5 UK South price, which comes from third-party trackers, and the £1 = US$1.30 rate.

## 2026-11-30 · P01-T01 question bank · `p01-t01-what-a-computer-does-questions.html`

- **Built against:** the P01-T01 topic page of the same date.
- **Contents:** 45 questions: 22 Recall, 16 Applied, 7 Judgement.
- **Checks:** one question per distinct testable point, with no restatements. Answers and figures checked against the page and recomputed in code; Applied questions use numbers different from the page's worked examples. Answer positions shuffled with seed 20261130, spread A 12, B 11, C 11, D 11. Correct options checked not to stand out by length (14 rewritten). Every section link resolves. Every set played through by keyboard at 1440 px and 390 px, including with browser storage blocked.

## 2026-11-30 · Spec change: topic pages end at Section 12; build footers removed

- **Decision (learner):** sections 13–16 are redundant now that every topic has a question bank, and the build footer adds no value to the reader.
- **`sa_curriculum.html`:**
  - S4: removed In an interview, Check your understanding, Connections and Summary/build footer. Added a closing paragraph saying where each now lives. The header now links to the question bank.
  - S14: build details are recorded here, not in a footer.
  - S16: this log named as the only build record; the re-audit now updates build-log entries instead of footers.
  - Template references bumped from v1.2-SA to v1.3-SA.
- **`topic_template.html`:** now v1.3-SA. Sections 13–16 removed. The question-bank link moved to the top bar and footer. Notes updated.
- **`how_to_study.html`:** the Topic page row said "then do its inline checks"; it now says "do its hands-on project … then take the topic's question bank".
- **P01-T01 page:** sections 13–16 and the build footer removed (their content is preserved in the entry above). Question-bank link added to the top bar and footer. Study time changed from ≈ 3 h to ≈ 2 h 30 min. Meta updated to v1.3-SA.
- **P01-T01 question bank:** build footer removed.

## 2026-12-01 · P01-T02 topic page · `p01-t02-data-representation-and-units.html`

- **Template:** v1.3-SA. Phase hue 198. Ends at Section 12; no build footer.
- **Versions written against:** IEC binary prefixes (IEC 80000-13). Unicode code points and UTF-8/UTF-16 byte forms (checked in Python 3). RFC 8259 (JSON: UTF-8 between systems; no BOM on networked JSON), RFC 4180 (CSV, CRLF), RFC 4648 (Base64, base64url). Microsoft Learn: Dv5/Dsv5 sizes (D4s_v5 12,500 Mbps; memory in GiB), VM size pages defining MBps as 10⁶ bytes/s, Data Box overview (Data Box 120 and 525; Data Box Disk 7 TB), Service Bus quotas (Standard 256 KB; Premium 100 MB over AMQP). AWS EBS documentation (gp3 3,000 IOPS and 125 MiB/s; product pages footnote MB = 1,024² bytes) and the Snowball Edge availability change (closed to new customers 7 Nov 2025). Azure bandwidth pricing (first 100 GB free; US$0.087/GB from Europe, Microsoft network). UK GDPR Articles 5(1)(d) and 16. Welsh Government bilingual technology toolkit, November 2024 (3.1, 3.2). All checked 1 Dec 2026.
- **Real captures (1 Dec 2026, Ubuntu 24.04.5, bash 5.2.21):** `od -A x -t x1z -v` of the same text in UTF-8 and Windows-1252; `file`; `iconv` UTF-8 validation error; `df -h` and `df -H` (252G and 271G); `curl -w` throttled download (52,428,800 bytes, 6,858,744 bytes/s); CRLF script failure (`cannot execute: required file not found`), `cat -A` and the `sed` fix; byte dump of the worked-example CSV, built to match the scenario.
- **Checks:** first-use audit in reading order with an automatic acronym and product sweep; this caught IPv4, IPv6, port, KB, ISO, RFC, JavaScript, PostgreSQL, CSV (used before its definition), PDF, XML, gp3, Data Box, LENGTHB, WinSCP, sha256sum, apt-get, `//TRANSLIT`, gateway, domain name and percent-encoding, all fixed. Scope test. Items distinct across failure cards, anti-patterns, scenarios and misconceptions (a draft Git line-ending scenario was replaced because it repeated the text-mode transfer card's lesson). Every figure recomputed in code (`calc.py`): prefix gaps, transfer times, the 180 TiB migration (64.3 nights; 19.3 days at full link), Data Box fill, Base64 sizes, egress cost, INT overflow (106.5 days at 3,500 sensors; 20.4 years at 50), counter wrap. Prices dated and marked illustrative at £1 = US$1.30. Provider-specific behaviour labelled. Self-review against the flaw catalogue. Headless-browser render at 1440 px and 390 px: no errors, no horizontal scroll, all four diagrams render, every anchor resolves; one diagram label that overlapped a connector was moved.
- **Not executed:** the hands-on project's Docker steps; the Docker client was present but no Docker daemon was running. Every command in it was run directly on Ubuntu 24.04 with the same tools, with matching results (10 bytes and 8 characters, `Â£5 cafÃ©`, the `iconv` error and `Llyr`, the Bash 5.2 error, 320,000 Base64 characters).
- **Scope cut:** floating-point representation (money as floats belongs with data types, P03), endianness beyond the BOM, EBCDIC and mainframe encodings, Unicode normalisation forms, Windows error-code (HRESULT) decoding, FAT32 and other file-size limits, CSV quoting and delimiter rules (P02-T05).
- **Length:** about 4,300 words of running prose (7,400 including cards, scenarios, project and other components), inside the Working range of 4,000–6,000. Study time ≈ 2 h 15 min.
- **Volatile facts added:** 6 new rows (cloud storage unit conventions, Azure Data Box, AWS Snowball Edge, Service Bus message size, Azure internet egress price, Welsh Government toolkit); the D4s_v5 row gains network bandwidth and P01-T02; the exchange-rate row gains P01-T02. Register header updated to 38 verified, checked 1 Dec 2026. Snowball Edge is flagged recheck.

## 2026-12-01 · P01-T02 question bank · `p01-t02-data-representation-and-units-questions.html`

- **Built against:** the P01-T02 topic page of the same date.
- **Contents:** 66 questions: 30 Recall, 28 Applied, 8 Judgement.
- **Checks:** one question per distinct testable point, with no restatements. Answers and figures checked against the page and recomputed in code; Applied questions use numbers different from the page's worked examples (for example 20 GiB at 50 Mbps, 30 TiB at 400 Mbps, 10 million rows a day). Answer positions shuffled with seed 20261201, spread A 17, B 17, C 16, D 16. Correct options checked not to stand out by length (15 rewritten). Every section link resolves. Every set played through by keyboard at 1440 px and 390 px, including with browser storage blocked; keyed answers produced the expected scores.

## 2026-12-01 · Lab standard change: Ubuntu 26.04.1 LTS

- **Decision (learner):** the test version of Ubuntu is now Ubuntu 26.04.1 LTS (released August 2026), replacing 24.04.
- **Checked:** 26.04 ships bash 5.3 and uutils coreutils 0.8.0, a Rust rewrite, as its default core commands; cp, mv and rm stay GNU. Upgrades from 24.04 were enabled on 29 September 2026.
- **P01-T02 page:** hands-on project now uses `ubuntu:26.04` (start and teardown), with a note that the core commands are uutils and the page's captures were taken on 24.04 with GNU tools, so spacing and messages may differ while bytes and counts should not.
- **`volatile_facts.html`:** new row, Lab Linux version; header now 39 verified.
- **Open:** (1) the P01-T02 captures (`od`, `file`, `iconv`, `df`, `curl`, the Bash error, `cat -A`) were taken on Ubuntu 24.04.5 with GNU coreutils and bash 5.2; they should be re-taken on 26.04.1, and the Bash error text checked under bash 5.3. No 26.04 system or Docker daemon was available here. (2) The P01-T01 hands-on project still names `ubuntu:24.04`. (3) The P01-T02 question bank cites the Bash message as from "recent Bash versions, such as 5.2"; it should be rechecked under 5.3.

## 2026-12-01 · P01-T02 captures re-taken on Ubuntu 26.04.1

- **Environment:** Docker Engine 29.9.3 with network access to Docker Hub; image `ubuntu:26.04` (digest `sha256:d66b366dac61…`), reporting Ubuntu 26.04.1 LTS. Tools in the image: bash 5.3.9; uutils coreutils **0.10.0** for `od`, `wc`, `cat`, `head` and `base64`; GNU coreutils 9.7 for `df`; GNU sed 4.9; glibc `iconv` 2.43; `file` 5.46; curl 8.18.0; Python 3.14.4. The image's apt sources are plain HTTP; this lab's proxy needed them switched to HTTPS (a lab-environment detail, not a learner step).
- **Correction to the lab-standard entry above:** "uutils coreutils 0.8.0" → "uutils coreutils 0.10.0 (as in the `ubuntu:26.04` image, 1 Dec 2026); `df` is still GNU coreutils 9.7". The `volatile_facts.html` Lab Linux row should carry the same figures.
- **Identical to the 24.04 captures (byte for byte, including spacing):** both `od` dumps and their end offsets (`00000a`, `000008`); `file` output for UTF-8, ISO-8859, the CRLF script and the BOM CSV; `iconv: illegal input sequence at position 0`; `df -h` 252G and `df -H` 271G; `cat -A` with `^M$`; the `sed` fix; the 59-byte worked-example CSV dump ending `00003b`.
- **Changed — curl:** `time_total=8.003963 s`, `speed_download=6550355 bytes/s` (was 7.644081 s and 6,858,744). Recomputed: 52,428,800 ÷ 8.004 = 6,550,355 bytes/s = 52.4 Mbps = 6.25 MiB/s = 6.55 MB/s. A timing capture, so it varies run to run; the size line is unchanged.
- **Changed — Bash error:** bash 5.3.9 prints `bash: ./export.sh: /bin/bash^M: bad interpreter: No such file or directory`. Bash 5.2.21 prints `cannot execute: required file not found`. Confirmed in both images, interactive and non-interactive, so it is the Bash version, not how the script was run. 5.2's wording is the exception; 5.3 returns to the older message that names the cause.
- **Hands-on project, now executed in `ubuntu:26.04`:** step 2: 10 bytes, 8 characters, `c2 a3` and `c3 a9` found. Step 3: `Â£5 cafÃ©`; `iconv: illegal input sequence at position 2` (exit 1, after printing `Ll`); `//TRANSLIT` gives `Llyr`. Step 4: the `bad interpreter` error above, `cat -A` `^M$`, `file` reports CRLF, the `sed` fix prints `hello`. Step 5: 252G and 271G, a ratio of 1.075. Step 6: as the curl result above. Step 7: 320,000. Steps 1 and 8 (start and teardown) work as written.
- **Resolves:** open item (1) captures re-taken; open item (3) checked — the question bank's Q47 explanation needs correcting.
- **Applied 1 Dec 2026 (same day; see the entry below):**
  - Page: capture headers name Ubuntu 26.04.1; the line-endings capture header changes from "bash 5.2, Ubuntu 24.04" to "bash 5.3, Ubuntu 26.04.1"; its output line becomes the `bad interpreter` message; callout 1 says Bash 5.3 names the cause (`^M` is the CR) and Bash 5.2 (Ubuntu 24.04) says `cannot execute: required file not found` instead.
  - Page: failure card "A script that works on Windows fails on Linux", What you see → `/bin/bash^M: bad interpreter`, or `cannot execute: required file not found` on Bash 5.2.
  - Page: curl capture and callouts → the new figures above, with "about 52 Mbps" and "6.2 MB/s" for the speed-test and download-dialog comparisons.
  - Page: project note → captures now taken on Ubuntu 26.04.1; `df` removed from the list of uutils commands; the "spacing and messages may differ" caveat replaced by a note that on 24.04 the step 4 error reads differently.
  - Question bank Q47 explanation: "Recent Bash versions, such as 5.2, give this message…" → "Bash 5.2, as in Ubuntu 24.04, gives this message…; Bash 5.3, as in Ubuntu 26.04, says `/bin/bash^M: bad interpreter` instead, which names the cause."
- **Still open at this point:** (2) the P01-T01 hands-on project still names `ubuntu:24.04` — resolved in the entry below.

## 2026-12-01 · Corrections applied: P01-T02 page and question bank, P01-T01 page, volatile facts

- **P01-T02 page** (12 exact replacements, each checked to match once): the `df`, `od`/`iconv`/`file`, curl and CSV capture headers now name Ubuntu 26.04.1. The line-endings capture header now reads "bash 5.3, Ubuntu 26.04.1". Its output line, callout 1 and the CRLF failure card now give the `bad interpreter` message, with Bash 5.2's `required file not found` as the alternative. The curl capture and callout 2 now read 8.003963 s and 6,550,355 bytes/s (52.4 Mbps, 6.25 MiB/s, "about 52 Mbps", "6.2 MB/s"), with a note that timings vary run to run. The project note now says most core commands are uutils while `df` is still GNU, that the captures are from 26.04.1, and that only step 4's error differs on 24.04. The other captures are unchanged because they matched byte for byte.
- **P01-T02 question bank:** the Q47 explanation was replaced as listed above; the stem and answer are unchanged. The question data still parses (66 questions).
- **P01-T01 hands-on project, executed in `ubuntu:26.04` for the first time** (Docker 29.9.3, 2-CPU host):
  - Step 1: `nproc` printed 2 with `--cpus=1` and 1 with `--cpuset-cpus=0`, as the page says.
  - Step 2: `python:3.12-slim` exited 137 at `range(100)` and 0 at `range(20)`, as the page says.
  - Steps 3–5: fio 3.41. QD1 4 KiB random read gave 23.0–23.5k IOPS. QD32 gave 202k IOPS at a 155 µs average `clat`. 1 MiB sequential at QD8 gave 3,412 IOPS and 3,413 MiB/s, which equals IOPS × 1 MiB.
  - Step 6 (teardown) works as written.
- **P01-T01 correction (Little's law check):** step 3 told learners to note the average `clat` (completion latency). At QD1 that gave 1 ÷ 28.3 µs = 35.3k, against 23.5k measured: 50% out. fio's total latency `lat` = `slat` 14.0 µs + `clat` 28.3 µs = 42.2 µs, and 1 ÷ 42.2 µs = 23.7k, which matches. On slow cloud disks `slat` is negligible; on a local SSD it is a third of the total. Step 3 now says to note the average `lat` and explains `slat` and `clat`, and step 4 says "1 ÷ average `lat`". At QD32, 32 ÷ 155 µs = 206k against 202k measured, which also fits.
- **P01-T01 page, OS version:** `ubuntu:24.04` → `ubuntu:26.04` in all five places (steps 1, 3 and 6, and the image explanation now says "version 26.04"). No other text depended on the Ubuntu release.
- **P01-T01 captures checked, not re-taken:** the `lscpu`, `vmstat` and `free -h` captures come from a 2-vCPU KVM VM, not a particular Ubuntu release. On 26.04 (procps-ng 4.0.4, util-linux 2.41.3) the column headers and fields match the page, including `vmstat`'s `gu` column; `lscpu` only pads its columns wider. Their annotations stay correct.
- **P01-T01 question bank:** checked; no question depends on the OS version, Bash, fio's latency fields or the image tag. Q15 (exit code 137) was confirmed by step 2. No change.
- **`volatile_facts.html`, Lab Linux version row:** "uutils coreutils 0.8.0 … cp, mv and rm stay GNU" → "uutils coreutils (Rust) … 0.10.0 in the image on 1 Dec 2026; cp, mv, rm and df stay GNU coreutils 9.7". Confirmed in the image: `cp`, `mv`, `rm` and `df` are links to the GNU binaries; `ls`, `du`, `sort`, `date` and `stat` are uutils 0.10.0. Count and header unchanged (39 verified).
- **Checks:** headless Chrome render of both topic pages and the P01-T02 question bank at 1440 px and 390 px: no script errors, no horizontal scroll, every in-page anchor resolves.
- **Open:** none from the lab-standard change. Note for future labs: `python:3.12-slim` still works, but Python 3.14 is current; consider moving lab images to it at the next review.

## 2026-12-01 · Spec change: tool versions at the latest stable release

- **Decision (learner):** every tool used by the curriculum is at its latest stable release, and this is the standard. Of the three readings offered, the learner chose "latest LTS, fully updated". The lab container is the latest Ubuntu LTS at its newest point release, brought up to date with `apt-get upgrade` at the start of each lab. Its packages come from that release's archive. Official images use their latest stable tag. Host tools are at their latest upstream stable release. Interim Ubuntu releases (26.10 now) are not used, and nothing is built from upstream source.
- **`sa_curriculum.html`:**
  - S6: new paragraph "Tool versions" stating the rule.
  - S14: new check "Tool versions are current", which requires re-taking captures when a newer version changes their output.
  - S16: the quarterly re-check now includes the lab and set-up tool versions in the register.
- **`how_to_study.html`:** the set-up Software paragraph now says to install the current stable release of each tool from its official source and keep it updated, with versions in the register, and that labs run in the latest Ubuntu LTS image, updated at the start of each lab.
- **`topic_template.html`:** the Section 10 rule note now requires the S6 tool versions: the latest LTS image updated with `apt-get upgrade`, the latest stable tag of any other image, and versions recorded in the register. Template version unchanged (v1.3-SA): the change is to a rule note, not the structure.
- **`volatile_facts.html`:** new section "Lab and set-up tooling" with 13 rows, added to the section bar. The old Lab Linux row moved into it as "Lab Linux standard". The header changed from 39 to 51 facts verified (one row moved, 12 added). Versions as checked 1 Dec 2026:
  - Docker Engine 29.10.1 and Desktop 4.100.1.
  - Python 3.15.2.
  - Git 2.56.0.
  - VS Code 1.148.
  - PowerShell 7.7 (STS) and 7.6.6 (LTS).
  - Azure CLI 2.92.0, AWS CLI 2.42.2 and Google Cloud CLI 594.0.1.
  - Terraform 1.17.2.
  - Bruno 4.x and Postman 12.35.5.
  - draw.io 32.5.5.
  - Anypoint Studio 7.29.0.
  - `python:3.15-slim` (3.15.2).
  - Ubuntu 26.04 archive against upstream: bash 5.3 (5.3); uutils 0.10.0 (0.12.0); GNU coreutils 9.7 (9.12); glibc 2.43 (2.44); file 5.46 (5.48); curl 8.18.0 (8.23.0); fio 3.41 (3.42); sed 4.9 (4.10); procps-ng 4.0.4 (4.0.6); util-linux 2.41.3 (2.42.3); sysstat 12.7.7 (12.7.9); dos2unix 7.5.4 (7.5.7); python3 3.14.3 (3.15.2).
  - Flagged for recheck: Structurizr has moved to "vNext", where `structurizr.war local` replaces Lite, and its cloud service has an end-of-life notice. Recheck before P07.
- **P01-T01 page:** `python:3.12-slim` → `python:3.15-slim` (step 2 and teardown). Step 3 is now `apt-get update && apt-get upgrade -y && apt-get install -y fio`, with a note on what `upgrade` does.
- **P01-T02 page:** step 1 is now `apt-get update && apt-get upgrade -y && apt-get install -y file curl python3`, with the same note.
- **Re-verified under the new standard (1 Dec 2026):**
  - The `ubuntu:26.04` image after `apt-get upgrade` (glibc 2.43-2ubuntu2.7) gives byte-identical output to the P01-T02 captures for every capture except the curl timing lines. Timing is expected to vary; this run gave 8.004621 s and 6,549,816 bytes/s, within 0.01% of the page's figures, so no re-capture was needed.
  - P01-T01 with `python:3.15-slim` exits 137 at `range(100)` and 0 at `range(20)`. `nproc` gives 2 and 1. fio 3.41 at QD1 gave 23.3k IOPS with `lat` 42.4 µs, so 1 ÷ `lat` = 23.6k, which matches.
  - Headless render of all seven changed files at 1440 px and 390 px: no errors, no horizontal scroll, every anchor resolves.
- **Lab-environment note (not a learner step):** the Docker daemon in the build sandbox does not persist between sessions and must be restarted. The image's apt sources were switched to HTTPS for this sandbox's proxy.
- **Not changed:** the question banks; no question names a tool version that moved. Docker Engine in the build sandbox is 29.9.3. The pages name no Engine version, and the register records 29.10.1 as current for learners.
- **Open:** Ubuntu 26.04.2 LTS (due February 2027) triggers a re-run of every lab and capture under S14. Python 3.16 (October 2027) moves `python:3.15-slim`. Git 3.0 needs checking when released.

## 2026-12-01 · P01-T03 topic page · `p01-t03-operating-systems-processes-and-services.html`

- **Tier and length:** Working. 4,448 prose words (HTML-parser count; same method gives P01-T02 3,996 and P01-T01 4,127), 10,914 words in all. Hero estimate ≈ 2 h 30 min. Prerequisites P01-T01 and P01-T02.
- **Scope:** kernel and user space; processes and threads; exit codes and signals; services and supervision (systemd and the Windows Service Control Manager); users, groups and permissions; least privilege; Linux and Windows Server compared; Bash and PowerShell. Cut to keep within the Working tier: containers and namespaces (P01-T04), networking and ports (P01-T08), Active Directory beyond service accounts, and kernel scheduling detail.
- **Sections:** 01–12 per S4. Worked examples: the ingest service's unit file, the scheduled export whose failure was hidden, and the same service on Windows Server. Failure modes: root compromise, start-limit loop, work lost on stop, open-file limit, silent scheduled job. Project: supervise the meter-reading ingest service (9 steps, `ingest.py`). Scenarios: utilities, public sector, health. Diagrams: layers, process lifecycle, supervision, blast radius.
- **Lab versions (S6):** `ubuntu:26.04` (26.04.1) after `apt-get upgrade`; systemd 259.9 from the archive (upstream 262); bash 5.3; procps-ng 4.0.4; Python 3.14.3 from the archive. PowerShell 7.7.0 from `mcr.microsoft.com/dotnet/sdk:11.0` (Ubuntu 26.04.1), because `mcr.microsoft.com/powershell:latest` is stale at 7.4.2.
- **Captures (1 Dec 2026, real):** `ps --forest` and threads; exit codes 127, 126, 44 (`exit 300`), 143, 137; `systemctl status`, `systemctl show` and the journal for the ingest unit; SIGTERM and SIGKILL endings and restarts; crash loop (5 restarts in 0.66 s, then the start limit); `systemd-analyze security` 9.6 (root unit) against 5.8 (hardened); file identities and permissions; the export with and without `pipefail` (0 against 7, leaving a 20-byte gz); Bash and PowerShell comparison. Shortened journal lines are disclosed in each block header.
- **Not executed:** the Windows Server block in Section 04 is marked illustrative (no Windows host in the lab). The learner's systemd container command mounts `/sys/fs/cgroup:/sys/fs/cgroup:rw`; the build sandbox has a cgroup v1 hybrid and needed `/sys/fs/cgroup/unified`, so the learner's exact mount was not run on Docker Desktop. Project step 4 now includes `chmod 755 /opt/meter-ingest`, because the sandbox's `docker exec` umask (0000) had let step 6's denial test pass wrongly.
- **Figures (computed in `calc.py`):** restarts at RestartSec=5s, 720 an hour; stop budget 12 + 3 = 15 s, unit set to 30 s, Docker's 10 s default 5 s short; Windows premium on a D4s_v5 £0.1403 an hour, £102.42 a month, £1,229 a year, £3,687 for three VMs; scenario 360 restarts an hour × 3 weeks = 181,440. Prices from the Azure Retail Prices API in GBP, UK South, 1 Dec 2026.
- **Checks:** first-use audit (fixes for RVW, libraries, CPU, UTC, HTTP/POST, Docker/container, VM, LTS, API, Azure, port, password hashes, MFA, ransomware, `PS>` and heredoc); marker cross-check (every code block's markers explained; `export_v1` markers 1–3 are explained by the combined table after `export_v2`); headless render at 1440 px and 390 px: no errors, no horizontal scroll, every anchor resolves.

## 2026-12-01 · P01-T03 question bank · `p01-t03-operating-systems-processes-and-services-questions.html`

- **85 questions:** Recall 53, Applied 22, Judgement 10. One per testable point; every anchor and label matches a heading on the topic page.
- **Shuffle:** seeded (2026120103), answer positions A 22, B 21, C 21, D 21. Correct options were shortened or distractors lengthened until the correct option is the longest by more than three characters in only 2 of 85.
- **Facts:** each stem and explanation checked against the page text; three explanations trimmed to what the page states (Docker's Windows-container timeout, the Windows Server successor's name, gMSA-to-dMSA migration).
- **Checks:** render at 1440 px and 390 px with no errors; a keyboard-only full run (keys 1–4 and Enter) answered all 85, every feedback link pointed at its anchor, and the results view scored 43 / 85 as expected.

## 2026-12-01 · Correction: P01-T01 Azure price, register rows for P01-T03

- **P01-T01 page, Section 09 Cost:** "about US$0.20 an hour, about £0.15 … £112 … three D4s_v5 about £337 … £449 for two D8s_v5" came from third-party trackers converted at £1 = US$1.30. The Azure Retail Prices API in GBP gives £0.1693 an hour for a Linux D4s_v5 in UK South. Now "£0.1693 an hour, about £124 for a 730-hour month … three D4s_v5 about £371 a month against £494 for two D8s_v5" (370.77 and 494.36). The P01-T01 question bank has no price question; no change.
- **`volatile_facts.html`:** the D4s_v5 price row is now "Azure Standard_D4s_v5 and D8s_v5 prices", GBP from the API with Windows rates, and Verified. New rows: Windows Server release; Windows service identities; systemd (259.9 archive, 262 upstream, defaults); Docker stop timeout; Cyber Essentials requirements v3.3. The PowerShell row notes the `dotnet/sdk:11.0` image and the stale `powershell:latest` tag. Header 51 → 57 verified, 13 → 12 to verify.
- **Checks:** both files rendered at 1440 px and 390 px with no errors.

## 2026-12-01 · P01-T04 topic page · `p01-t04-virtualisation-and-containers.html`

- **Tier and length:** Working. 4,353 prose words (same HTML-parser count as P01-T03), 10,568 words in all. Hero estimate ≈ 2 h 45 min. Prerequisites P01-T01 and P01-T03.
- **Scope:** hypervisors (type 1 and type 2, hardware assistance) and VMs; containers as processes with namespaces and cgroups on a shared kernel; images, layers, registries, tags and digests at concept level; Docker Engine, containerd and runc; Docker Desktop's VM; Windows process and Hyper-V isolation; the isolation, start-up, density and operations trade-offs; microVMs and sandboxed containers; how the choice appears as hosting services and pricing. Cut to later topics: Kubernetes (P06-T08), building and publishing images, digest pinning and minimal images in depth (P06-T07), choosing among Azure compute services (P04-T02, P04-T09), container networking (P01 networks topics), nested virtualisation, live migration, GPU passthrough.
- **Sections:** 01–12 per S4. Worked examples: hosting decision record for three RVW workloads; containerising the ingest service (Dockerfile and hardened run); Windows isolation modes. Failure modes: data lost on redeployment, missing limits, wrong processor architecture, Windows version mismatch, privileged container or Docker socket. Anti-patterns: exec-and-fix, floating tags, a VM per small service. Project: 9 steps, containerising the ingest service. Scenarios: public sector, health, utilities. Diagrams: VM and container stacks, isolation spectrum, decision flow.
- **Lab:** build lab is itself a Firecracker microVM on KVM (kernel 6.18.44, Ubuntu 24.04.5 host), Docker Engine 29.9.3 with runc 1.5.3. Images `ubuntu:26.04` (26.04.1) and `python:3.15-slim` (Python 3.15.2, Debian 13), pulled 1 Dec 2026. `p04lab` = `ubuntu:26.04` after `apt-get upgrade`, plus procps and util-linux, for `ps` and `lsns` only. Docker Engine 29.10.1 is current; the commands used produce the same output across 29.x patch releases.
- **Captures (1 Dec 2026, real, `/home/claude/p04/lab/cap1–10`):** shared kernel across Ubuntu 26.04.1 and Debian 13 containers; PID, mount, UTS and network namespaces and the shared user namespace (`ps`, `lsns`, host PID 1456 under `containerd-shim-runc-v2`); limits (`docker inspect`, `free` showing host totals, `docker stats`, the `--pids-limit` fork failure); image layers (`docker history`, 4 and 7 layers); five start-up times (mean 0.207 s); 20 idle containers (+154 MiB, 7.7 MiB each); the microVM's kernel log (KVM, user space at 0.204 s); hardened run of `meter-ingest:1.0` (202, read-only, exit 0, data kept in a volume); `docker inspect` comparison of hardened and privileged containers; root container reading the host's `/etc/shadow` and a UID 999 container refused; 111 against 14 device files when privileged. Every output line on the page was checked against the capture files by script. One first run of the hardened capture returned `000` and exit 137 and was not repeatable in four further runs; the page uses a clean run, and the project tells learners to wait two seconds and resend if they see `000`.
- **Not executed:** the Windows isolation commands (illustrative; no Windows host). General-purpose cloud VM start-up time ("about half a minute to a few minutes") is marked illustrative.
- **Project, executed in the build lab:** steps 1–9 as written in Bash, including the fork limit (about 5 s), build, hardened run, clean stop, volume read-back, start timing, 20-container density and teardown. The PowerShell alternatives for steps 7–9 were not executed.
- **Figures (`/home/claude/p04/calc.py`):** Container Apps 1 vCPU and 2 GiB US$0.1512 an active hour, £0.1163; break-even against `Standard_D2s_v5` (£0.0846) at 72.7% active; tariff-lookup example US$26.10, £20.08 a month against £123.52 for two VMs, £79.40 if run around the clock; idle replica US$15.77, £12.13 a month; consolidation 12 × D2s_v5 £741.10 against 3 × D4s_v5 £370.77, saving £370.33 a month and £4,443.95 a year, peak 25% and 37.5% with one host lost; 144 against 36 OS patch cycles; council scenario £78,000; Kata overhead 12.5%. Prices from the Azure Retail Prices API, UK South, 1 Dec 2026; Container Apps per-second rates in US dollars because the API rounds them to £0.0000 in GBP, converted at £1 = US$1.30.
- **Checks:** first-use audit by an acronym and term sweep in reading order (fixed VM before its definition, Kubernetes, Fargate, Lambda, EKS, CVE, node pool, replica, LTSC, Debian, procps); marker cross-check (every code block's markers match its table); render at 1440 px and 390 px with no errors, no horizontal scroll and every anchor resolving; diagrams inspected at 1440 px, and one label that overflowed its box shortened.

## 2026-12-01 · P01-T04 question bank · `p01-t04-virtualisation-and-containers-questions.html`

- **81 questions:** Recall 48, Applied 24, Judgement 9. Every anchor and label matches a heading or failure card on the page.
- **Shuffle:** seeded (2026120104), answer positions A 21, B 20, C 20, D 20. Correct options were shortened or distractors lengthened until the correct option is the longest by more than three characters in 1 of 81.
- **Checks:** render at 1440 px and 390 px with no errors; keyboard-only full run answered all 81, every feedback link pointed at its anchor, and the results view scored 41 / 81 as keyed.

## 2026-12-01 · Register rows for P01-T04

- **`volatile_facts.html`:** price row extended to "Azure Standard_D2s_v5, D4s_v5 and D8s_v5 prices" (D2s_v5 Linux £0.0846, Windows £0.1548). New rows: Azure Container Apps consumption prices; cloud hypervisors (Azure on Hyper-V, Nitro on KVM); Firecracker microVMs; AKS Pod Sandboxing; Windows containers; VMware vSphere Foundation licensing (72-core order minimum flagged as secondary-source); Docker Desktop licence; container runtimes (runc 1.5, containerd 2.3, archive 2.2.2); runc container-escape flaws of November 2025; Ubuntu 26.04 kernel (Linux 7.0); NCSC: Using containerisation. The systemd row now records cgroup v1's removal in 258. P01-T04 added to the Used-in column of the Docker, official images, Lab Linux standard, systemd and exchange-rate rows. Header 57 → 68 verified, 12 to verify.

## 2026-12-01 · P01-T05 topic page · `p01-t05-layers-and-protocols.html`

- **Tier and length:** Working. 4,093 prose words (same HTML-parser count), 9,835 in all. Hero estimate ≈ 2 h 45 min. Prerequisites P01-T02 and P01-T04.
- **Scope:** why networks are layered; the TCP/IP model and the OSI numbers engineers use; encapsulation and header overhead; each layer's job and addresses; the five-tuple; what layer 4 and layer 7 devices can see; how TLS changes visibility (SNI, ECH); layer 4 and layer 7 proxies; Azure components placed on layers. Cut to later topics: addressing and subnets (P01-T06), routing, NAT and filtering detail (P01-T07), TCP handshakes and latency (P01-T08), MTU failures (P01-T09), DNS (P01-T11), HTTP detail (P01-T12), certificates and TLS mechanics (P01-T13), load balancers, CDNs and WAFs as components (P01-T14).
- **Sections:** 01–12 per S4. Worked examples: component placement table for RVW's customer portal; the same intent as an NSG rule and a WAF custom rule (illustrative JSON, not deployed); TLS termination options. Failure modes: path rule on a layer 4 control, lost client address, TCP-only health probe, QUIC bypassing a TCP filter, pinned applications under TLS inspection. Anti-patterns: port equals protocol, layer 7 everywhere, buying the label. Scenarios: utilities (MQTT through an HTTP gateway), public sector (unencrypted internal hop), health (investigation with layer 4 logs only). Diagrams: encapsulation with device reach, layer-choice flow.
- **Lab:** `p05lab` = `ubuntu:26.04` (26.04.1) after `apt-get upgrade`, with tshark 4.6.4, tcpdump 4.99.6, nginx 1.28.3 with the stream module, curl 8.18.0, OpenSSL 3.5.5, Python 3.14.4, iproute2 6.19.0. Docker network 172.28.0.0/24 with server (`echo.py`), proxy (nginx: layer 7 on 80, layer 4 on 81 and 444) and client. The build lab's apt sources were switched to HTTPS through its proxy (sandbox detail); the project's Dockerfile RUN line is the same package set without those sandbox settings.
- **Captures (1 Dec 2026, real, `/home/claude/p05/lab/cap1–5`):** layer-by-layer decode of one HTTP request (165-byte frame: 14 + 20 + 32 + 99); twelve-packet layer 4 view with flags; the same request over TLS 1.3 with the SNI name visible and zero decodable HTTP; plaintext and ciphertext bytes (`17 03 03 00 7a`); server's view direct, through layer 4, through layer 7 (X-Forwarded-For), path refusal, and TLS pass-through; nginx's layer 4 and layer 7 log lines. tshark ran as UID 1000 to avoid its root warning; learners running as root will see that warning, which the project mentions. Every output line on the page was checked against the capture files by script.
- **Not executed:** the NSG and WAF JSON (illustrative, not deployed); Azure behaviour described from Microsoft Learn.
- **Project, executed in the build lab:** steps 2–8 as written (certificate, network, three containers, capture, plain and TLS requests, tshark reading, four proxied requests including `--resolve` for port 444, teardown). Step 1's `docker build` was not run as a build here because the sandbox's apt proxy needs settings a learner does not; the image was built from the same RUN commands in a container.
- **Figures (`/home/claude/p05/calc.py`):** header overhead 66 bytes, 40.0% of the 165-byte frame and 4.4% of a full 1,514-byte frame; TLS record length 0x7a = 122; Load Balancer £13.94 a month, £15.84 with 500 GB; Application Gateway WAF v2 £250.46 fixed, £290.61 at 5 capacity units, about 18 times the load balancer; Firewall Standard £695.76 and Premium £974.11 a month, difference £278.35 a month and £3,340.19 a year; four internal APIs on WAF gateways £1,099.08 a month and £13,188.96 a year extra; 3.2 GB over 40 sessions = 80 MB each. Prices from the Azure Retail Prices API in GBP (Load Balancer on global meters, the others UK South), 1 Dec 2026.
- **Checks:** first-use sweep in reading order (fixed ICMP, RFC/IETF, URI); marker cross-check (`echo.py` and `nginx.conf` share one table, markers 1–4, as in P01-T03's export example); render at 1440 px and 390 px with no errors, no horizontal scroll, every anchor resolving; diagrams inspected and one misplaced label moved.

## 2026-12-01 · P01-T05 question bank · `p01-t05-layers-and-protocols-questions.html`

- **73 questions:** Recall 45, Applied 20, Judgement 8. Every anchor and label matches a heading or failure card.
- **Shuffle:** seeded (2026120105), answer positions A 19, B 18, C 18, D 18. After rewriting 30 options, no correct option is the longest by more than three characters.
- **Checks:** render at 1440 px and 390 px with no errors; keyboard-only full run answered all 73, every feedback link pointed at its anchor, results 37 / 73 as keyed.
- **Process note:** while building this bank, a stale copy of the previous bank script briefly overwrote the local P01-T04 bank with P01-T05 questions. It was regenerated from its own seeded source before upload; the project copy was never affected.

## 2026-12-01 · Register rows for P01-T05

- **`volatile_facts.html`:** new rows: Azure networking components by layer; Azure network component prices; Azure Load Balancer health probes; Azure flow logs (NSG flow logs retire 30 September 2027); Azure virtual network MTU; TLS Encrypted Client Hello (RFC 9849, March 2026); HTTP/3 adoption (39.5%). The archive-tools row now lists the network lab's tools with upstream versions (tshark 4.6.10, nginx stable 1.30). P01-T05 added to the Used-in column of the lab rows. Header 68 → 75 verified, 12 to verify.

## 2026-12-01 · Independent review and corrections: P01-T03–T05, P01-T02 length

- **Requested by the learner:** an independent review of P01-T03 to P01-T05 against the syllabus spec (`sa_curriculum.html`) and the sources each page cites, then the fixes. This included the P01-T02 word count.
- **Method:** a reviewer agent that had not built the pages read each page and bank in full. It checked them against S1 (first use), S4 (section contract), S5 (scope and length), S6 (tool versions), S14 (build checks) and S15 (sectors), against `volatile_facts.html`, and against the sources cited. It re-ran the arithmetic in code (`tests/arith.py`, which recomputes every figure from the Azure Retail Prices API files) and reproduced one code defect (`tests/ingest_slow.py`). Fixes were then made in rebuilt copies of each file. Every page was reassembled from its parts and re-checked before upload.

### Word-count method, and corrected figures

- **Method (now the standard, S5 "prose only"):** text of every `<p>` and `<li>` inside Sections 01–12. Callouts, diagnostic-step lists (`ol.diag`) and Section 03 lists count as prose. The count excludes headings, tables, code, figures, captions, definition lists (`dl.defs`), the layer chain (`ol.chain`), failure, anti-pattern, scenario and misconception cards, and the hands-on project box. The script is `wordcount.py` in the review workspace. Earlier entries used an HTML-parser count that left out callouts and some lists, and the P01-T01 entry gave an estimate. Their figures were not comparable.
- **Corrected figures on this method:**

  | Page | Logged before | Actual |
  |---|---|---|
  | P01-T01 | "about 5,100", also 4,127 | 4,456 |
  | P01-T02 | "about 4,300", also 3,996 | 4,279 |
  | P01-T03 | 4,448 | 4,669 before this review; 4,682 after |
  | P01-T04 | 4,353 | 4,484 before; 4,450 after |
  | P01-T05 | 4,093 | 4,263 before; 4,205 after |

- **P01-T02 resolution:** the "3,996" in the P01-T03 entry made P01-T02 look 4 words short of the Working range of 4,000–6,000. On a consistent count it is 4,279, inside the range. No page change is needed and none was made. All five P01 pages are inside the range, so no S5 reason needs recording.

### P01-T03 page · `p01-t03-operating-systems-processes-and-services.html`

- **Code defect (reproduced):** `ingest.py` used `ThreadingHTTPServer`, whose `daemon_threads` defaults to True. On SIGTERM, requests still in flight were dropped, yet the program printed "stopped cleanly" and exited 0. That contradicts the page's graceful-shutdown claim and Section 05's stop budget. Added `srv.daemon_threads = False` and `srv.server_close()`, both highlighted. The note under the program now explains both lines. Re-tested from the assembled page with a 3-second request and SIGTERM after 0.5 s: the request completed (202, reading written), then exit 0. The journal capture is unaffected because no request was in flight when it was taken.
- **First use (S1):** `id` and `getent passwd` explained in the identity markers. `Requires=` explained in decision step 4. `Get-CimInstance` and `Win32_Service` explained in the Windows marker table. `pwsh` explained in the PowerShell capture header. Project step 2 now explains `--cgroupns=host`, the cgroup mount and `--tmpfs`. "Session" defined in the `ps` state marker. `preset: enabled` and `Invocation` explained in the status markers.
- **Disclosure (S14):** the project note now says step 2's command is the documented recipe for cgroup v2 hosts and that the page's captures were taken on a host that needed a different mount. The original entry recorded this; the page did not say it.
- **Arithmetic wording:** Section 05 now says at most 3 starts fall in any 10-second window and "about 3,600 ÷ 5 = 720 times an hour". The utilities scenario now gives "at most one restart every 10 s, so up to 360 an hour" as a ceiling, not a measured rate.
- **Compliance wording:** Cyber Essentials v3.3 "applies to assessments started from 27 April 2026". Before, it said it was in force from that date. The register row now says the same.
- **Length:** 4,682 prose words. Study time unchanged.

### P01-T04 page · `p01-t04-virtualisation-and-containers.html`

- **Accuracy:** the Nitro wording now matches AWS's whitepaper. UTS is spelled out at first use. The `lsns` markers are corrected: the IPC namespace note had been attached to the wrong line. The image-size sum is shown as 87.7 + 45.1 + 4.93 MB.
- **AKS Pod Sandboxing figures:** the health scenario used a 16 MiB overhead taken from a runtime-class example. Microsoft documents a fixed node-memory overhead of 600 MiB per sandboxed pod for the generally available runtime class, and 32 MiB for a newer class in preview. The scenario now gives 600 MiB × 20 pods = 12,000 MiB, about 11.7 GiB, and the Kata overhead line follows.
- **Structure:** h3 renamed "Isolation, start-up, density and operations", and the text says "four measures" to match. Section 02 cut from three paragraphs to two (S4: "one or two short paragraphs").
- **Decision record:** the Windows Server 2016 line now reads "2016 support ends 12 Jan 2027: upgrade or buy ESUs", and its marker explains Extended Security Updates. This is a new register row.
- **First use and markers:** the Dockerfile marker explains WORKDIR, COPY and EXPOSE. VMware vSphere Foundation (VVF) is defined at first use. `ingest.py` has the same shutdown fix as P01-T03; marker 3 now says the program "waited for any requests in progress".
- **Worked example:** the Container Apps inputs are spelled out ("the one million of its 3 million monthly requests" beyond the free grant; "all billed at the active rate … at most about £79.40"). Every figure was recomputed and is unchanged.
- **Section 08:** added a sixth diagnostic step on the triggers that should reopen the hosting decision.
- **Project teardown:** now also removes `python:3.15-slim` and `ubuntu:26.04`, and checks with `docker images`.
- **Length:** 4,450 prose words.

### P01-T05 page · `p01-t05-layers-and-protocols.html`

- **First use (S1):** added definitions for firewall, load balancer, URL, VPN, certificate, ciphertext, nginx, cookies, edge locations, next-generation firewall, DDoS and DPIA (now "data protection impact assessment" with a gloss). Added a short protocol primer before the OSI table.
- **Accuracy:**
  - Health probes: a TCP probe succeeds whenever the TCP handshake completes and fails only on no answer or a reset. The page had implied the probe checks the application.
  - PCI DSS: Microsoft states that every Azure Firewall SKU is PCI DSS certified. Premium adds TLS inspection and IDPS. The page had said only Premium meets PCI DSS.
  - UK GDPR Article 32 wording aligned with the Article.
  - TCP: the 32-byte header is explained as 20 bytes plus 12 bytes of options. The page now explains why the capture's segments carry 1,448 bytes against the textbook 1,460.
- **Content:** added a paragraph on pass-through (layer 4) load balancing in the proxies sub-section. Bank Q29 was updated to match.
- **Length and structure:** Section 02 cut to two paragraphs, and the "Experts are also wary" paragraph to one sentence. Removed the exam-numbers paragraph, most of "Encryption is also spreading" (one sentence kept) and the DDoS sentences in the cloud sub-section (the API Management sentence kept). Decision step 5 reworded. Project step 6 now says "Run the `tshark` commands from Section 01's captures". The Cost paragraph notes that prescaling is optional.
- **Length:** 4,205 prose words.

### Question banks

- **P01-T03 bank (85):** Q48 explanation cites "binary units: P01-T02". Q67 option D now reads "Grant only the low-port capability to the service".
- **P01-T04 bank (81):**
  - Q29–Q34: labels now "Isolation, start-up, density and operations".
  - Q36 stem: "What memory overhead does AWS document per Firecracker microVM?"
  - Q54 stem: "What do the decision steps advise?"
  - Q78: rewritten for the 600 MiB × 20 pods case (answer about 11.7 GiB).
  - Q46: explanation updated.
- **P01-T05 bank (73):**
  - Q29: explanation gains the pass-through note.
  - Q36 and Q61: say "certificate authority".
  - Q37: anchor moved to Section 09.
  - Q56: explanation updated.
  - Q65: option B now reads "Behind the gateway, on its call to the server", with a 502 Bad Gateway explanation.
  - Q68: spells out "data protection impact assessment".
- **Checks:**
  - All three banks' data parses.
  - Every anchor exists on its page, and every label matches its heading.
  - Answer positions are unchanged: T03 22/21/21/21, T04 21/20/20/20, T05 19/18/18/18.
  - Question counts are unchanged.

### `volatile_facts.html`

- AKS Pod Sandboxing row: corrected to 600 MiB (GA) and 32 MiB (preview).
- Azure networking components row: PCI wording now says every Azure Firewall SKU.
- Load Balancer health probes row: TCP probe wording corrected.
- HTTP/3 adoption: 39.5% → 41.3% on W3Techs, and moved from Law and standards to Products and specifications, where it belongs.
- New row: Windows Server 2016 support end (12 January 2027, then ESUs), used in P01-T04.
- Python row: notes `ThreadingHTTPServer`'s `daemon_threads` default; P01-T03 and P01-T04 added to Used in.
- Docker row: notes that P01-T04's captures were taken on Engine 29.9.3 (see below).
- Cyber Essentials row: "applies to assessments started from 27 April 2026".
- Header corrected: it said 75 verified and 12 to verify, but the register held 75 verified rows, 1 assumption (the exchange rate) and 11 rows to verify. It now reads 76 verified (one row added), 1 assumption and 11 to verify.

### Checks after the fixes

- Every fix was confirmed present in the assembled files by search.
- `wordcount.py` was run on all pages; figures as above.
- Headless Chrome render of the three pages and three banks at 1440 px and 390 px: no script errors, no horizontal scroll. Register rendered at 390 px.

### Kept, not done, or not verifiable

- **Docker 29.9.3 captures kept:** P01-T04 and P01-T05 were captured on Docker Engine 29.9.3, while 29.10.1 is current (S6). The commands used (`docker run`, `inspect`, `history`, `stats`) give the same output fields across 29.x patch releases. Re-capturing is a re-run, not a correction, and the review could not do it: Docker Hub returned 429 (rate limit). Re-capture at the next lab re-run, for Ubuntu 26.04.2 in February 2027.
- **P01-T03 project step 2 on cgroup v2:** still not executed with the learner's exact mount. The page now discloses this (above).
- **Optional P01-T02 change T02-1 (a hex worked-example gap) not applied:** optional, and the learner asked only about P01-T02's length.
- **Capture files (BL-2):** the capture and calc files named in earlier entries (`/home/claude/p04/…`, `/home/claude/p05/…`) are in the build workspace, not the project. They could not be re-read in this review. Lines on the pages were checked against their own internal arithmetic, not against those files.
- **Not independently verified:** the containers were not re-run (rate limit), so start-up times and density figures were not re-measured. Windows commands remain illustrative. The W3Techs, Microsoft Learn and AWS figures were checked on 1 December 2026 and may move.

## 2026-12-01 · P01-T06 topic page · `p01-t06-ip-addressing-subnets-and-address-planning.html`

- **Tier and length:** Working. 4,597 prose words on the review's method (`wordcount.py`: `<p>` and `<li>` in Sections 01–12, callouts and `ol.diag` included; cards, tables, code, figures, `dl.defs`, `ol.chain` and the project box excluded), 11,378 words in all. Hero estimate ≈ 2 h 45 min. Prerequisites P01-T02 and P01-T05. IPv6 is taught at Awareness depth in its own sub-section, tagged, per the R3 merge of old P01-T11.
- **Scope:** IPv4 addresses, octets, network and host parts; prefix length, mask and CIDR (classes as history only); the block-size method for subnet arithmetic; alignment; splitting, summarising and VLSM (largest first); RFC 1918, RFC 6598 shared space, link-local, loopback, documentation ranges and 0.0.0.0/0; reserved addresses and minimum sizes in Azure, AWS and Google Cloud; Azure dedicated subnets (GatewaySubnet, AzureFirewallSubnet, AzureBastionSubnet, Application Gateway v2); why overlap breaks connectivity (local delivery decided by the host's own prefix); planning habits (hierarchy, headroom, platform subnets, unique environments, one register and IPAM); IPv6 notation, /48 and /64, link-local, ULA, global unicast, documentation prefixes; dual stack and Azure's IPv6 rules. Cut to later topics: routing, longest-prefix match and NAT mechanics (P01-T07), hybrid connectivity and BGP (P01-T10), DNS records (P01-T11), Azure network design in depth (P04-T07), Kubernetes pod addressing (P06). Cut as out of scope: /31 point-to-point links, DHCP, SLAAC and IPv6 privacy addresses beyond one sentence, NAT64/464XLAT, IPv4 address market prices.
- **Sections:** 01–12 per S4. Worked examples: subnetting the meter-data spoke 10.40.16.0/22 by hand (YAML plan); reviewing an inherited register by hand (six findings); answering an IPv6 requirement hop by hop. Failure modes: `SubnetIsFull` at scale-out; Docker bridge route capturing a corporate range; a misaligned allow-list entry silently widened; IPv6 acceptance test failing. Anti-patterns: a /16 per VNet; one range for every environment; borrowing public space. Scenarios: utilities (100.64/10 clash with a mobile operator's pool), health (merger joined by NAT), public sector (range allocated twice from copied spreadsheets). Diagrams: binary split of a /26, overlap mechanism, plan hierarchy, IPv6 address parts, VLSM bar. RVW-102 is not answered: the page shows one Azure region's production block and one spoke only.
- **Lab:** Docker Engine 29.9.3 in the build sandbox (Firecracker microVM, kernel 6.18.44, no IPv6 support in the kernel). Images `ubuntu:26.04` (26.04.1, digest `sha256:d66b366dac61…`) and `python:3.15-slim` (Python 3.15.2, digest `sha256:08a4c22c92b7…`), pulled 1 Dec 2026. `p06lab` = `ubuntu:26.04` after `apt-get upgrade`, plus iproute2 6.19.0, ipcalc 0.51 (upstream 0.51) and python3 (interpreter 3.14.4). Built from the Dockerfile's RUN commands in a container, with the sandbox's apt sources switched to HTTPS through its proxy (sandbox detail, not a learner step).
- **Captures (1 Dec 2026, real, `/home/claude/p06/lab/cap1–6`):** `ipcalc 10.40.17.130/26`; a Python 3.15.2 `ipaddress` session (1,024; four /24s; `has host bits set`; `strict=False` → 10.40.17.128/25; overlap True; collapse to /22; 172.31 private, 172.32 not); `ip addr show eth0` and `ip route` in a container on 10.20.1.0/24; an IPv6 `ipaddress` session (compression, 65,536 /64s in a /48, 2⁶⁴ per /64, link-local and ULA); Docker's automatic allocations (172.17, 172.18, 172.19, 172.20 /16) and the host routing table with `ip route get 172.19.40.12` → `br-…`; `plan_check.py inherited.csv` (6 problems, exit code 1); Docker overlap refusal (`Pool overlaps with other one on this address space`) and misaligned refusal (`it should be 10.30.1.128/25`). The REPL transcripts were produced by a small driver that echoes each statement and prints `repr`; the one traceback is shortened to its last line, and the page's code header says so.
- **Not executed:** the Azure CLI listing in Section 08 (output marked illustrative). A dual-stack Docker network: the sandbox kernel has no IPv6 (`/proc/sys/net/ipv6` absent), so IPv6 is demonstrated with Python only and the project has no IPv6 step.
- **Project, executed in the build lab:** steps 2–8 as written, with a model `plan.csv` (appgw /24, workers /25, bastion /26, endpoints /27, data /28 in 10.20.8.0/22): 0 problems; the broken copy gave MISALIGNED and OVERLAP (2 problems); Docker refused the overlapping network; teardown left only `bridge`, `host` and `none`. Step 3's three drill addresses checked with `ipcalc -b`: 10.20.9.128–.191; 172.30.64.0–172.30.79.255; 10.20.8.200–.207. Step 1's `docker build` not run as a build, for the same proxy reason as P01-T05.
- **Figures (`/home/claude/p06/calc.py`):** usable counts /16–/29 for 2, 4 and 5 reserved; 131 addresses for Application Gateway v2; spoke allocation 480 used, 544 free (53.1%); API 60 needed against 59 in a /26; worked decision 200 × 1.5 = 300 → /23 (507); /16-per-VNet exhaustion: 256 − 16 = 240 /16s ÷ 6 = 40 workloads, 300 of 65,536 = 0.46%; re-addressing 24 spokes × 3 days = 72 person-days × £600 = £43,200 (illustrative); 1.0.0.0/8 = 16,777,216; IPv6 65,536 /64s per /48, 2⁶⁴ per /64; utilities scenario 1,024 of 4,096 = 25%, about 575 of 2,300; public IPv4 Azure £0.0038 × 730 = £2.77 a month, £33.29 a year, 20 addresses £55.48 and £665.76; AWS US$0.005 × 730 = US$3.65 ≈ £2.81; IPAM US$0.00027 × 730 = US$0.197 ≈ £0.15 per address-month, 3,000 addresses ≈ £454.85. Prices from the Azure Retail Prices API (GBP; USD where the GBP rate rounds) and AWS VPC pricing, 1 Dec 2026, at £1 = US$1.30.
- **Checks:** first-use sweep in reading order (fixed AWS, Docker, Azure and virtual network before definition, peering, VMs, DNS, ExpressRoute, interface flags and `valid_lft`, LAN in a diagram, API, RVW, private endpoints, Front Door, Container Apps, CSV, AAAA, node pool, `bip`, Azure CLI, VAT, UK GDPR, NCSC, `$PWD`, Dockerfile keywords); marker cross-check (every code block's markers match its table; the Docker capture in the failure card and the CLI block are explained in the text under them); headless Chrome at 1440 px and 390 px: no script errors (the only failed request is the fonts stylesheet, blocked in the test), no horizontal scroll, every anchor and section-bar target resolves, no SVG text outside its viewBox; all five diagrams inspected, and one label corrected to match the worked example (web → API).
- **Items distinct:** the overlap theme appears in a failure card (host route), an anti-pattern (environments), and two scenarios (NAT cost; register governance); each states a different lesson. The IPv6 failure card and worked example share a subject; the card covers symptoms and confirmation, the example the design response.

## 2026-12-01 · Register rows for P01-T06

- **`volatile_facts.html`:** new rows under Products and specifications: Cloud subnet reserved addresses and sizes; Azure dedicated subnet sizes; Azure virtual network address rules; Azure IPv6 support; Public IPv4 address prices; Azure Virtual Network Manager IPAM; AWS default VPC range. Under Lab and set-up tooling: Docker default address pools (observed on 29.9.3); the archive row gains the addressing lab's tools (ipcalc 0.51, iproute2 6.19.0, Python interpreter 3.14.4). Under Law and standards: IPv6 documentation prefixes; NCSC Cyber Assessment Framework v4.0, moved from Not yet web-verified. P01-T06 added to Used in for Lab Linux standard, Official runtime images, Docker, Python, Cloud command-line tools, Azure networking components by layer and the exchange rate. Header 76 → 86 verified, 1 assumption, 11 → 10 to verify.
- **Open:** Docker captures on Engine 29.9.3, as for P01-T04 and P01-T05; re-capture at the Ubuntu 26.04.2 re-run (February 2027). Azure subnet peering is allow-listed; recheck its status at the quarterly review.

## 2026-12-01 · P01-T06 question bank · `p01-t06-ip-addressing-subnets-and-address-planning-questions.html`

- **Built against:** the P01-T06 topic page of the same date.
- **93 questions:** Recall 54, Applied 30, Judgement 9. One per testable point; every anchor exists on the page and every label matches its heading or failure-card title (checked by script). The Awareness-depth IPv6 sub-section has 7 questions plus 2 on the IPv6 worked example and 1 on the IPv6 failure card.
- **Applied numbers differ from the page's worked examples:** for example 192.168.45.77/27 (network .64), 172.20.130.9/18 (broadcast 172.20.191.255), mask for /21 (255.255.248.0), summarising 10.12.4.0–10.12.7.0/24 to /22, 168 × 1.5 = 252 needing a /23, 26 endpoints needing a /27, a /19 carrier pool overlapped by a /22 (12.5%, about 400 of 3,200 devices), 12 Azure public IPv4 addresses £33.29 a month, 8 AWS addresses US$29.20, 1,000 IPAM addresses £151.62, on-premises /11 leaving 56 workloads at four /16s each, and the IPv6 compression of 2001:0db8:0000:0000:0042:0000:0000:0001 (Python gives 2001:db8::42:0:0:1). All recomputed in code.
- **Shuffle:** seeded (2026120106), answer positions A 24, B 23, C 23, D 23. After rewriting 28 option sets, the correct option is the longest by more than three characters in 2 of 93 (Q63, Q71).
- **Checks:** render at 1440 px and 390 px with no script errors and no horizontal scroll; keyboard-only full run (keys 1–4 and Enter) answered all 93 at both widths and with browser storage blocked; every feedback link pointed at a page anchor (25 distinct sections); alternating keyed and wrong answers scored 47 / 93 as expected.

## 2026-12-02 · P01-T07 topic page · `p01-t07-routing-nat-firewalls-and-segmentation.html`

- **Tier and length:** Working. 4,248 prose words on the review's method (`wordcount.py`), 11,141 words in all. Hero estimate ≈ 2 h 45 min. Prerequisites P01-T05 and P01-T06. Next topic P01-T08.
- **Scope:** route tables and longest-prefix match; connected, static and dynamic routes; the default route; Azure system routes and user-defined routes (UDRs), next hop types and selection order; return paths, asymmetric routing and traceroute (TTL); SNAT, DNAT and connection tracking; Azure NAT Gateway and SNAT port exhaustion; the default outbound access change; Azure Firewall SNAT defaults; stateless versus stateful filtering (AWS network ACLs, ephemeral ports); NSG priorities, default rules, service tags and ASGs; segmentation by tier, north-south and east-west traffic, microsegmentation; hub-and-spoke with forced tunnelling and non-transitive peering; Network Watcher next hop, effective routes and IP flow verify. Cut to later topics: TCP, ports, latency and bandwidth in depth (P01-T08), hybrid connectivity and BGP (P01-T10), DNS (P01-T11), HTTP and TLS (P01-T12), Azure network design in depth (P04-T07), zero trust (P05). Cut as out of scope: routing protocol internals (OSPF, BGP path attributes), IPv6 NAT and NPTv6, Windows Firewall.
- **Sections:** 01–12 per S4. Worked examples: tracing a depot PC to the meter API hop by hop; writing the spoke UDR set; writing the API subnet's NSG. Failure modes: asymmetric return path through the firewall; SNAT port exhaustion; flat network after a compromise; black-hole route after a firewall change. Anti-patterns: every spoke-to-spoke flow through the hub by default; firewall rules nobody owns. Scenarios: utilities, health, public sector. Diagrams: lab topology, longest-prefix match, NAT translation, hub and spoke. RVW addresses follow P01-T06's plan.
- **Lab:** Docker Engine 29.9.3 in the build sandbox. `p07lab` = `ubuntu:26.04` (26.04.1) after `apt-get upgrade`, plus iproute2 6.19.0, nftables 1.1.6, conntrack 1.4.9, tcpdump 4.99.6, curl 8.18.0, python3 3.14.4, traceroute 2.1.6. Four networks (depot 10.20.10.0/24, web 10.40.1.0/24, data 10.40.2.0/24, internet 203.0.113.0/24) and a firewall container that routes between them. Each network is created with `gateway_mode_ipv4=nat-unprotected` and `enable_ip_masquerade=false` and is not internal; container default routes are replaced. Without these, Docker 28+'s direct-access protection dropped routed traffic and host masquerade rewrote DNAT sources; the page explains the options. 203.0.113.1 is Docker's gateway, so the firewall uses .10.
- **Captures (2 Dec 2026, real, `/home/claude/p07/lab/cap*`):** `ip route` and `ip route get` showing longest-prefix match (the `cache` lines omitted, and the page says so); traceroute through the firewall; the missing return route seen with tcpdump (three SYNs, no answer) and fixed; nftables ruleset listing; allowed and refused flows; `conntrack -L` entries for SNAT and DNAT; firewall log lines; the stateless ruleset failing return traffic and the stateful one passing it. Each captured `.out` line was matched back to its capture file; only the Azure CLI Network Watcher block does not match, as it is marked illustrative.
- **Not executed:** the Azure CLI Network Watcher commands (illustrative). Windows ephemeral ports and Windows Firewall (stated from documentation only). The `docker build` for step 1 was not run as a build, for the same proxy reason as P01-T05; the image was built from its RUN commands.
- **Project, executed in the build lab:** `project_run.sh` ran the learner sequence end to end (bring-up, routes, traceroute, NAT, stateless then stateful rules, conntrack, logs, teardown). Stopping the web server for the stateless step uses `/tmp/web.pid`; `from80.py` binds source port 80 with `SO_REUSEADDR`.
- **Figures (`/home/claude/p07/calc.py`):** NAT Gateway £0.0343 × 730 = £25.04 a month; 500 GB × £0.0343 = £17.15, total £42.19; SNAT 1,000 connections/s × 65 s = 65,000 ports against 64,512 per IP, two IPs 129,024; 64,512 of 65,535 = 98.4%; 10 TB east-west direct £152 (2 × £0.0076 × 10,000), through the hub £304 + Firewall £122 = £426, £274 extra; anti-pattern 30 TB = £1,278 a month, £15,336 a year; Firewall Standard £0.9531 × 730 = £695.76 a month. Prices from the Azure Retail Prices API (GBP), 2 Dec 2026.
- **Checks:** first-use sweep in reading order (fixed RVW, IP, VM, VPN gateway, TCP, API, SYN-ACK, Azure Bastion, PostgreSQL port, HTTP request line, `VnetLocal`, NIS, jump server, `OSError`, TCP header fields); marker cross-check; headless Chrome at 1440 px and 390 px: no script errors (only the fonts request, blocked in the test), no horizontal scroll, every anchor resolves, no SVG overflow, no duplicate ids; four diagrams inspected.

## 2026-12-02 · Register rows for P01-T07

- **`volatile_facts.html`:** new rows under Products and specifications: Azure routing (system routes and UDRs); Azure NSG rules and defaults; Azure NAT Gateway limits; NAT Gateway and VNet peering prices; Azure default outbound access; Azure VNet peering transitivity; Azure Firewall SNAT defaults; AWS network ACLs and security groups; Ephemeral port ranges. Under Lab and set-up tooling: Docker routing between bridge networks (observed on 29.9.3); Routing lab tools. Under Law and standards: NCSC Preventing lateral movement; NHS network segmentation guidance. P01-T07 added to Used in for Cyber Essentials requirements, Azure network component prices, Azure networking components by layer, Azure flow logs, Lab Linux standard, Lab tools archive, Official runtime images, Docker and the exchange rate. Header 86 → 99 verified, 1 assumption, 10 to verify.
- **Open:** Docker captures on Engine 29.9.3; re-capture at the Ubuntu 26.04.2 re-run (February 2027). The NHS guidance link points to the guidance hub; confirm the specific page at the quarterly review.

## 2026-12-02 · P01-T07 question bank · `p01-t07-routing-nat-firewalls-and-segmentation-questions.html`

- **Built against:** the P01-T07 topic page of the same date.
- **116 questions:** Recall 71, Applied 27, Judgement 18. One per testable point, across 26 sections and failure cards; every anchor exists on the page and every label matches its heading or failure-card title (checked by script).
- **Applied numbers differ from the page's worked examples:** longest-prefix match on a four-route table (10.40.200.5 → the /16; 172.16.4.4 → the default); Linux's ephemeral range 32768–60999 = 28,232 ports; 4,000 GB between spokes, direct £60.80 against £170.40 through the hub firewall; NAT Gateway with 2,000 GB, £25.04 + £68.60 = £93.64; 400 connections/s × 65 s = 26,000 ports (one address enough) and 2,500/s = 162,500 ports, 2.52 pools, so three addresses; 12,000 GB inspected centrally, £511.20 a month; 1024–65535 open = 98.4%; a /16 source = 65,536 addresses. Output-reading questions use new values (an `ip route get` line, a conntrack entry with SNAT to 203.0.113.50, an effective-routes `Invalid` line, a shadowed NSG deny). All recomputed in code.
- **Shuffle:** seeded (2026120207), answer positions A 29, B 29, C 29, D 29. After rewriting 29 option sets, no correct option is the longest by more than three characters.
- **Checks:** render at 1440 px and 390 px with no script errors and no horizontal scroll; keyboard-only full run (keys 1–4 and Enter) answered all 116 at both widths and with browser storage blocked; every feedback link pointed at a page anchor (26 distinct); alternating keyed and wrong answers scored 58 / 116 as expected.

## 2026-12-02 · P01-T08 topic page · `p01-t08-tcp-udp-ports-latency-and-bandwidth.html`

- **Tier and length:** Working. 4,498 prose words (`wordcount.py`), 12,872 words in all. Hero estimate ≈ 2 h 45 min. Prerequisites P01-T05 and P01-T07. Next topic P01-T09.
- **Scope:** ports, sockets and the IANA ranges; TCP connections, the three-way handshake, sequence numbers, acknowledgements, retransmission, the receive window, closing and TIME_WAIT; UDP datagrams and when they suit; latency and its four parts, propagation at about 200 km per ms, Azure's published region-to-region round trips and inter-zone target; bandwidth, throughput, window ÷ RTT and the bandwidth-delay product; counting round trips (new connection, TLS, reuse, parallel, batching); loss and congestion control (CUBIC against BBR); a TCP/UDP/QUIC comparison. Cut to later topics: failure messages and the layer-by-layer method (P01-T09), DNS (P01-T11), HTTP versions and keep-alive detail (P01-T12), TLS handshakes in depth (P01-T13), load balancers and CDNs as components (P01-T14), replication and recovery objectives (later reliability topics). Cut as out of scope: TCP header fields beyond those in the capture, Nagle's algorithm and delayed ACKs, SACK internals, ECN, MPTCP, SCTP, jitter buffers.
- **Sections:** 01–12 per S4. Worked examples: a latency budget for RVW's bill-history page with billing proposed in North Europe (648 ms against a 300 ms target; remedies at 384, 252, 87 and 258 ms); sizing a 200 GB nightly transfer to East US (66 hours with a 64 KiB window; 9.75 MB bandwidth-delay product; 16 streams about 4.1 h; about £231 a month transfer); choosing MQTT over TCP for 3,500 pressure loggers (decision record). Failure modes: chatty in production, pooled connections failing after idle, window-limited transfer, silent UDP loss, full listen backlog (seen in the build lab itself). Anti-patterns: buying bandwidth to fix latency, a new connection per call, synchronous writes across regions. Scenarios: utilities (sequential polling over satellite), health (video media inside a TCP VPN tunnel), public sector (application moved without its database). Diagrams: lab, handshake timeline, window against bandwidth-delay product.
- **Lab:** Docker Engine 29.9.3 in the build sandbox. `p08lab` = `ubuntu:26.04` (26.04.1) after `apt-get upgrade`, plus iproute2 6.19.0, tcpdump 4.99.6, curl 8.18.0, python3 (interpreter 3.14.4), iperf3 3.20, iputils-ping 20250605, ethtool 6.19 and procps 4.0.4; the build image also had netcat-openbsd and ca-certificates, which no step uses. Built from the Dockerfile's RUN commands in a container with the sandbox's apt sources switched to HTTPS through its proxy (sandbox detail). The sandbox kernel (6.18.44) has no `sch_netem`, so delay and loss come from `wan.py`, an 88-line Python relay using `AF_PACKET` sockets in a third container; offloads are switched off with `ethtool` so it copies finished 1,500-byte packets, and each server's egress is limited to 100 Mbit/s with `tc tbf`. Two lab defects found and fixed while building, before any capture used on the page: `api.py` sent headers and body in two writes, which added a round trip through delayed acknowledgement (fixed with `wbufsize`); its backlog of 5 dropped SYNs under ten parallel connections, costing 1 s (raised to 64; kept as failure card `f-backlog`). The kernel's default congestion control is BBR, so every throughput run names `-C cubic` or `-C bbr`; the window and round-trip captures do not depend on it.
- **Captures (2 Dec 2026, real, `/home/claude/p08/lab/cap1–7`):** `curl -w` (connect 41 ms, first byte 83 ms) and the ten-packet tcpdump of one connection, with `ss` showing TIME-WAIT; `calls.py` at 0.5 ms and 41 ms (1,655.5, 870.4 and 168.4 ms, against 1,634, 859 and 164 predicted); `ss -tlnu`; `iperf3 -w 64K` at 11 ms (59.6 Mbit/s) and 41 ms (14.1), and unrestricted (91.5); CUBIC against BBR at 0, 0.1% and 1% loss (93.6/93.5, 17.0/93.5, 3.55/91.8 Mbit/s); 1,000 UDP datagrams at 2% loss (976 received) and the ICMP port-unreachable reply; `ss -ti` mid-transfer. Every code block's output lines are generated from the capture files by `build/codes.py`, so they match by construction; the `setdelay.sh` command lines in the blocks name the setting each capture ran under (their output lines are real). Disclosed in block headers: ping summary lines only; in `ss -ti`, iperf3's control connection omitted and header spacing collapsed.
- **Not executed:** the latency budget, transfer sizing and telemetry decision record are illustrative designs; Azure Connection Monitor and `Get-NetTCPConnection` are described from documentation. BBR on Docker Desktop's kernel was not checked; the project tells learners what to do if it is missing.
- **Project, executed in the build lab:** `project_run.sh` ran steps 2–9 as written (except removing the image) from a clean state: 40.9 ms ping; connect 41 ms, first byte 83 ms, 11 tcpdump lines, TIME-WAIT; calls 1,659/868/169 ms at 41 ms; windows 59.0 and 13.9 Mbit/s; CUBIC 3.34 and BBR 91.9 Mbit/s at 1% loss; 980 of 1,000 datagrams; port unreachable; teardown left `bridge`, `host` and `none`.
- **Figures (`/home/claude/p08/calc.py`):** fibre 203.9 km per ms one way (refractive index 1.47); straight-line minimum round trips London–Cardiff 2.1, –Amsterdam 3.5, –Dublin 4.5, –Virginia 57.9, –California about 85, –Singapore about 106 ms; call predictions above; 64 KiB at 10.9 and 41.0 ms = 48.2 and 12.8 Mbit/s, implied windows from the measurements 81.0 and 72.2 KB; bandwidth-delay products 512.5 KB (100 Mbit/s × 41 ms) and 9.75 MB (1 Gbit/s × 78 ms); 64 KiB at 78 ms = 6.72 Mbit/s, 200 GB in 66.1 h; 32 MiB at 78 ms = 3.44 Gbit/s; budget figures as in Sections; 3,000 GB × £0.0153 = £45.90; 6,000 GB × US$0.05 ÷ 1.30 = £230.77; anti-pattern 200 × 4 KB serialisation 64 ms at 100 Mbit/s against 6.4 ms at 1 Gbit/s; 500 calls/s × 60 s = 30,000 TIME_WAIT sockets; scenarios 60 × 3 × 0.6 = 108 s and 6 waves × 1.8 s = 10.8 s; 350 × 9 ms = 3.15 s; 3,500 × 4 ÷ 3,600 = 3.9 readings a second.
- **Checks:** first-use sweep in reading order (fixed TCP and UDP before their sub-sections, API, Azure region, SQL Server and PostgreSQL, TLS at port 8883, VPN, NAT gateways, VM, CoAP, nstat, SYN cookies, Teams); headless Chrome at 1440 px and 390 px: no script errors (only the fonts request, blocked in the test), no horizontal scroll, every anchor resolves, no SVG overflow, no duplicate ids; three diagrams inspected, and the handshake timeline's labels moved off the arrows.

## 2026-12-02 · Register rows for P01-T08

- **`volatile_facts.html`:** new rows under Products and specifications: Azure inter-region round-trip latency; Azure availability zones: latency and transfer; Azure inter-region data transfer prices; Azure Load Balancer idle timeout; TCP congestion control defaults. Under Lab and set-up tooling: Latency lab tools and Linux defaults. P01-T08 added to Used in for Lab Linux standard, Docker, Cyber Essentials requirements, the exchange rate, Azure NAT Gateway limits, Ephemeral port ranges, Python and Azure internet egress price. Header 99 → 105 verified, 1 assumption, 10 to verify. Footer date corrected from 1 to 2 December 2026 (it had not been updated with the P01-T07 rows).
- **Open:** the latency dataset is refreshed by Microsoft periodically; recheck the UK South figures at the quarterly review. iperf3 in the archive (3.20) lags upstream (3.22).

## 2026-12-02 · P01-T08 question bank · `p01-t08-tcp-udp-ports-latency-and-bandwidth-questions.html`

- **Built against:** the P01-T08 topic page of the same date.
- **113 questions:** Recall 60, Applied 31, Judgement 22. One per testable point, across 27 sections and failure cards; every anchor exists on the page and every label matches its heading or failure-card title (checked by script).
- **Applied numbers differ from the page's worked examples:** 35 ms each way (70 ms round trip); IANA dynamic range = 16,384 ports; curl connect 60 ms and first byte 121 ms; 15 new TLS 1.3 connections at 30 ms = 1,350 ms; 10,000 datagrams with 9,850 received = 1.5% loss; 3,000 km = 30 ms minimum round trip; 1,500 bytes at 10 Mbit/s = 1.2 ms; 500 Mbit/s × 30 ms = 1.9 MB; 128 KiB at 20 ms = 52 Mbit/s; 24 Mbit/s at 50 ms = 150 KB window; 20 reused calls at 30 ms = 630 ms and ten-at-a-time = 120 ms; 8 sequential HTTPS calls at 11 ms = 264 ms; 50 GB at 10 Mbit/s = 11.1 h; 8 streams × 6.7 = 54 Mbit/s; 2,000 GB × US$0.05 = £76.92; 12,000 loggers every 5 minutes = 40 a second; 5,000 GB × £0.0153 = £76.50; 6.7 Mbit/s at 78 ms = 65 KB window; 100 × 2 KB at 50 Mbit/s = 32 ms; 200 closes a second = 12,000 TIME_WAIT sockets; 4 commits × 7 ms = 28 ms; two ignored SYNs ≈ 3 s; 40 sites × 2 × 0.6 s = 48 s; 120 queries × 12 ms = 1.44 s. All recomputed in code.
- **Shuffle:** seeded (2026120208), answer positions A 29, B 28, C 28, D 28. After rewriting 36 option sets, no correct option is the longest by more than three characters.
- **Checks:** render at 1440 px and 390 px with no script errors and no horizontal scroll; keyboard-only full run (keys 1–4 and Enter) answered all 113 at both widths and with browser storage blocked; every feedback link pointed at a page anchor (27 distinct); alternating keyed and wrong answers scored 57 / 113 as expected.

## 2026-12-02 · P01-T09 topic page · `p01-t09-reading-network-failures.html`

- **Tier and length:** Working. 4,209 prose words (`wordcount.py`), 11,801 words in all. Hero estimate ≈ 2 h 45 min. Prerequisites P01-T07 and P01-T08. Next topic P01-T10.
- **Scope:** the five-rung ladder (name, reach, port, encryption, application) and the layer-by-layer method; name failures (NXDOMAIN, REFUSED, SERVFAIL, unreachable name server, caching, search domains, split answers); "connection refused" (reset from host or firewall, distinguished by TTL); "connection timed out" (silence, SYN retransmission schedule, splitting with a far-side capture); "no route to host" and "network is unreachable" (ICMP unreachable, admin prohibited, missing host); MTU, path MTU discovery, black holes, MSS clamping, tunnel overheads, IPv6; HTTP 502, 503 and 504 from gateways, and 401/403/404 placed; a message-to-rung comparison table with Linux and Windows wording. Cut to later topics: VPN and private-circuit design (P01-T10), DNS records and zones (P01-T11), HTTP detail (P01-T12), TLS and certificate errors (P01-T13), load balancer health probes as components (P01-T14), identity failures (P05). Cut as out of scope: IP fragmentation and reassembly in detail, ARP internals, ICMP types beyond unreachable and echo, Windows error codes beyond 10060 and 10061.
- **Sections:** 01–12 per S4. Worked examples: climbing the ladder for a timeout to port 8080 (ping misleads; port 80 clears reach; server listening; filter between); placing six errors from a night's batch (Java, PostgreSQL, Python connect and read timeouts, Windows 10061, a partner's 502; illustrative wording); a supplier VPN carrying only small packets (path MTU 1,400 by ping sizes, MSS clamp 1,350, ICMP type 3 code 4). Failure modes: ping blocked, MTU black hole, private endpoint resolved to its public address, service bound to localhost, dead first name server. Anti-patterns: blocking all ICMP, retrying until it works (27 attempts), testing from somewhere else. Scenarios: utilities (firewall swap from reject to drop with no client timeout), health (Application Gateway v1 502 from a 25-second query), public sector (VPN profile lost internal DNS). Diagrams: lab, ladder.
- **Lab:** Docker Engine 29.9.3 in the build sandbox. `p09lab` = `ubuntu:26.04` (26.04.1) after `apt-get upgrade`, plus iproute2 6.19.0, nftables 1.1.6, tcpdump 4.99.6, curl 8.18.0, python3 (interpreter 3.14.4), iputils-ping and iputils-tracepath 20250605, dnsmasq 2.92, bind9-dnsutils 9.20.24, nginx 1.28.3, netcat-openbsd 1.234, procps. Built from the Dockerfile's RUN commands in a container with the sandbox's apt sources switched to HTTPS through its proxy (sandbox detail). Five containers on three networks (site 10.20.9.0/24, link 10.99.9.0/29 with MTU 1,400, dc 10.60.9.0/24), routed by `r1` and `r2` with the P01-T07 Docker network options; the routers use .2 and .3 on the link because Docker reserves .1. `r2` drops 8080, resets 8081 and rejects 8082 with ICMP admin-prohibited; `web` drops all inbound ICMP; dnsmasq answers only `rvw.internal`. A first capture run was discarded because the client had cached the path MTU from an earlier test (`ping` then reported "Message too long" locally); all page captures come from a fresh lab.
- **Captures (2 Dec 2026, real, `/home/claude/p09/lab/cap*`):** dig NOERROR/NXDOMAIN/REFUSED and curl exit 6; DNS blocked: three dig timeouts and curl failing at 10.017 s; refused from the host (reset TTL 62) and from the firewall (TTL 63); dropped: curl 28 at 8 s, SYNs at 0, 1, 2, 3, 4, 5, 7 s; ICMP admin-prohibited and host-unreachable (3,055 ms); MTU black hole (/small 200, /big 0 bytes, nine "need to frag (mtu 1400)" messages seen arriving at `web`, ping "Frag needed and DF set (mtu = 1400)", tracepath pmtu 1400); MSS clamp (SYN-ACK mss 1360, /big 200,000 bytes); nginx 504 in 3.0 s and 502 in 0.6 ms with error-log lines; the ladder walk (curl 28, getent, ping 100% loss, nc 80 succeeded, nc 8080 timed out, ss LISTEN 0.0.0.0:8080). Code blocks are generated from the capture files by `build/codes.py`. A separate measurement, not shown as a capture, found Linux's own connection timeout at 135 s (`cap_default_timeout.txt`), used in Sections 01 and 05.
- **Not executed:** the six batch errors are illustrative wordings; Windows commands and messages, Azure Network Watcher, Application Gateway and private-endpoint behaviour are described from documentation.
- **Project, executed in the build lab:** `project_run.sh` ran steps 2–10 (except removing the image) from a clean state with the results above, including ping -s 1372 passing at 1,400 bytes; teardown left `bridge`, `host` and `none`.
- **Figures:** 1,472 + 28 = 1,500 and 1,372 + 28 = 1,400 bytes; MSS 1,400 − 40 = 1,360 against Microsoft's 1,350; 3 × 3 × 3 = 27 retry attempts; three 135 s waits against 3 s connect timeouts with one retry (about 6 s); scenario 8 workers × 15 s per attempt = pool full in 2 minutes; resolver 5 s × 2 = 10 s.
- **Checks:** first-use sweep in reading order (fixed VPN, reverse proxy, TCP, NSG and Azure, IPsec, Application Gateway, nc, VMs and Network Watcher, API, DHCP, NCSC); headless Chrome at 1440 px and 390 px: no script errors (fonts request only), no horizontal scroll, every anchor resolves, no SVG overflow, no duplicate ids; both diagrams inspected.

## 2026-12-02 · Correction: P01-T08 SYN retry schedule

- **Found while building P01-T09:** the P01-T09 lab captured SYN retransmissions at 0, 1, 2, 3, 4, 5 and 7 s. Linux has spaced its first SYN retries linearly since a 2023 change (`tcp_syn_linear_timeouts`, default 4: 1, 1, 1, 1, 1, 2, 4… seconds); the build kernel and Ubuntu 26.04's kernel include it.
- **P01-T08 page, failure card "Some requests take exactly one second longer under bursts":** "and a few take 3" → "and a few take 2 or more"; "1 second for the first retry and doubling after that, before trying again." → "before trying again: on current Linux, 1 second before each of the first five retries, then doubling (older kernels doubled from the first retry)." Prose count unchanged at 4,498.
- **P01-T08 question bank:** the explanation of "Why do some requests take about one second extra…" now says current Linux spaces its first five retries 1 second apart. "A request's SYN is ignored twice before being accepted…": answer changed from about 3 seconds to about 2 seconds, with 3 seconds kept as a distractor and the explanation naming the older behaviour. Answer positions unchanged (29/28/28/28); no correct option longest by more than three characters; keyboard run at 1440 px still scores 57 / 113.
- **Register:** new row "Linux connection and resolver timeouts", used in P01-T08 and P01-T09.

## 2026-12-02 · Register rows for P01-T09

- **`volatile_facts.html`:** new rows under Products and specifications: Azure VPN MTU and MSS guidance; Azure Application Gateway 502 causes; Network Watcher connection troubleshoot. Under Lab and set-up tooling: Linux connection and resolver timeouts; Failure lab tools. P01-T09 added to Used in for Lab Linux standard, Docker, Azure virtual network MTU, NCSC Cyber Assessment Framework and Azure networking components by layer. Header 105 → 110 verified, 1 assumption, 10 to verify.

## 2026-12-02 · P01-T09 question bank · `p01-t09-reading-network-failures-questions.html`

- **Built against:** the P01-T09 topic page of the same date.
- **108 questions:** Recall 52, Applied 23, Judgement 33. One per testable point, across 27 sections and failure cards; every anchor exists on the page and every label matches its heading or failure-card title (checked by script). Judgement is higher than in earlier banks because the topic's outcome is placing a message on the right rung.
- **Applied numbers differ from the page's examples:** resolver 3 s × 2 attempts = 6 s; reset TTLs 64 − 3 = 61 against 63 (device one hop away) and 128 − 2 = 126 (the Windows server itself); five SYNs before a 4.5 s connect timeout; SYNs then curl error 28 at the client's own 8 s limit; SERVFAIL placed; ping -s 1422 → path MTU 1,450 and MSS 1,410; PPPoE 1,492 → MSS 1,452; -s 1372 for a 1,400-byte test; tunnel 1,380 → MSS 1,340; nginx 502 in 0.6 ms (backend refused) against 504 at the timeout; gateway 60 s against backend 75 s; two dead resolvers = 10 s; retries 3⁴ = 81 and 4 × 4 = 16; connect timeouts 2 × 3 s and 3 × 2 s ≈ 6 s; 10 workers × 20 s = pool full at 200 s. All recomputed by hand and in code where arithmetic.
- **Shuffle:** seeded (2026120209), answer positions A 27, B 27, C 27, D 27. After rewriting 49 option sets, no correct option is the longest by more than three characters.
- **Checks:** render at 1440 px and 390 px with no script errors and no horizontal scroll; keyboard-only full run (keys 1–4 and Enter) answered all 108 at both widths and with browser storage blocked; every feedback link pointed at a page anchor (27 distinct); alternating keyed and wrong answers scored 54 / 108 as expected.

## 2026-12-02 · P01-T10 topic page · `p01-t10-hybrid-connectivity.html`

- **Tier and length:** Working. 5,643 prose words (`wordcount.py`), 12,766 words in all. Hero estimate ≈ 3 h. Prerequisites P01-T06 and P01-T07. Next topic P01-T11 DNS.
- **Scope:** internet only, site-to-site VPN (IPsec, IKE, tunnel overhead and MTU) and private circuits (ExpressRoute with metered, unlimited and Local plans, Direct, Premium, two MSEE connections, peering locations; AWS Direct Connect and Google Cloud Interconnect named); VPN Gateway SKUs and ExpressRoute prices; BGP at concept level (AS, ASN, neighbors, prefixes, best path, local preference, AS-path prepending, MED, filters, default-route and summary risks); failover detection (keepalive and hold timers, BFD conceptually, failback); overlapping ranges and longest-prefix capture, NAT as a bridge; hub and spoke with gateway transit, non-transitive peering, Virtual WAN, AWS Transit Gateway. Cut to later topics: DNS for hybrid and private endpoints (P01-T11), TLS (P01-T13), identity (P05). Cut as out of scope: BGP path selection beyond the first steps, communities, IPsec algorithm choice, point-to-site VPN, ExpressRoute Microsoft peering and Global Reach detail.
- **Sections:** 01–12 per S4. Worked examples: choosing RVW's connection (300 Mbps peak, 5,000 GB a month out, one-minute interruption, ~£700 budget; options A VPN £628.54, B 500 Mbps metered circuit with VpnGw1AZ backup £634.47, C Local 1 Gbps £1,232.86, D 1 Gbps metered without backup £628.93; B recommended); routing two paths (identical prefixes, local preference at the site, optional prepending, BFD or short timers, failback, filters); joining an acquired company with an overlapping /24 (NAT on the VPN gateway, then renumber). Failure modes: asymmetric routing through a stateful firewall, slow hold-timer failover, prefix limit dropping the session, circuit and backup sharing a duct, overlap capturing half a VNet. Anti-patterns: the untested backup, the default range, announcing everything. Scenarios: utilities (170 s telemetry gap from a hold timer), retail (asymmetric routing after adding a VPN), public sector (merger printer range inside a spoke). Diagrams: lab, options, hub and spoke.
- **Lab:** Docker Engine 29.9.3. `p10lab` = `ubuntu:26.04` (26.04.1) after `apt-get upgrade`, plus FRRouting 10.5.1, nftables 1.1.6, iproute2 6.19.0, iputils-ping and iputils-tracepath 20250605, tcpdump 4.99.6, traceroute 2.1.6, procps; built from the Dockerfile's RUN commands through the sandbox's apt proxy (sandbox detail). Networks depot 10.4.20.0/24, azure 10.40.16.0/24, circuit 172.16.255.0/29, internet 198.51.100.0/24 (and acq 172.16.254.0/29), with the P01-T07 Docker options. BGP: `onprem` AS 65010, `azgw` AS 65515 (Azure's gateway ASN), `acquired` AS 65020; route map `prefer-circuit` sets local preference 200 inbound on the circuit at both ends.
- **Substitutions, stated on the page:** the build kernel (6.18.44) has no IPsec/xfrm, WireGuard or GRE, so the VPN stand-in is a VXLAN tunnel (UDP 4789, not encrypted). BFD was configured first; in containers the BGP session sometimes stayed up for more than 15 s after BFD went down (connection collisions), so BFD was dropped from the lab and is explained conceptually; the fast-failover measurement uses BGP timers of 3/9 s. FRR's daemons are started directly (watchfrr failed under `frrinit.sh`) and need `SYS_ADMIN`. A first failover capture was discarded because an nft chain named `fwd` was rejected (reserved word) and the cut never happened; renamed `transit`.
- **Captures (2 Dec 2026, real, `/home/claude/p10/lab/cap*`):** steady state (both sessions Established; 10.40.16.0/24 best via 172.16.255.3 with LocPrf 200, VPN path valid; kernel route `proto bgp`; traceroute via the circuit); tunnel (vpn0 MTU 1450; VXLAN outer length 134, inner 84, 50 bytes; inner ping readable); failover with default timers (circuit still Established 30 s after the cut; 1,128 sent, 328 received, 800 × 0.2 s = 160 s outage; Hold Timer Expired; route via 169.254.21.2; tracepath pmtu 1450); fast timers (hold 9, keepalive 3; 446 sent, 323 received, 123 × 0.05 s = 6.15 s; automatic failback); overlap (10.40.16.0/25 via the acquired router; `ip route get` .10 to the acquired company, .200 to Azure; traceroute two hops). In cap2 and cap3, filtered vtysh output was captured without its command line; the code blocks insert the commands and say "filtered with grep" in their headers.
- **Not executed:** IPsec/IKE, BFD, Azure and AWS gateways and circuits, NAT rules on Azure VPN Gateway, VNet peering and Virtual WAN are described from documentation.
- **Project, executed in the build lab:** `project_run.sh` ran steps 2–8 from a clean lab: default-timer outage 803 × 0.2 = 160.6 s, fast-timer outage 160 × 0.05 = 8.0 s, failback after both restores, overlap reproduced; step 7's prefix list (`deny 10.40.16.0/24 le 32`, `permit 0.0.0.0/0 le 32`, inbound on 172.16.254.3) tested separately and returned 10.40.16.10 to the circuit (traceroute 3 hops); teardown left `bridge`, `host` and `none`.
- **Figures (`/home/claude/p10/calc.py`, 730 h a month):** VpnGw1AZ/2AZ/3AZ/4AZ/5AZ £116.87/£300.61/£768.18/£1,285.82/£2,237.67; Basic £20.08; ErGw1AZ/2AZ/3AZ £200.97/£351.79/£1,197.35; option A 4,900 GB × £0.0669 (US$0.087 ÷ 1.30) = £327.93; B 221.13 + 95.50 + 200.97 + 116.87 = £634.47 (£22,840.92 over 36 months); C £1,232.86; D £628.93; Local vs metered breakeven (915.02 − 332.46) ÷ 0.0191 ≈ 30,500 GB; unlimited vs metered 1 Gbps (4,346.33 − 332.46) ÷ 0.0191 ≈ 210,000 GB, about 64% of 328,500 GB a saturated 1 Gbps month carries; 40 TB metered £332.46 + £764; 99.95% = 21.9 min a month; AWS VPN US$36.50 a month.
- **Checks:** first-use sweep in reading order (fixed IPsec, UDP, MTU, NAT, TCP, DNS; SKU removed from the diagram before its gloss; ARP row dropped); headless Chrome at 1440 px and 390 px: no script errors (fonts request only), no horizontal scroll, every anchor and sub-navigation id resolves, no SVG overflow, no duplicate ids; three diagrams inspected; 27 markers in code blocks matched by 27 table rows.
- **Register:** new rows Azure VPN Gateway SKUs; Azure VPN Gateway prices; Azure ExpressRoute circuits and limits; Azure ExpressRoute prices; Hybrid connectivity SLAs; AWS Site-to-Site VPN and Direct Connect (Products and specifications); Hybrid lab tools (Lab and set-up tooling). To verify: Azure VPN Gateway NAT and peering rules. The internet egress rate (US$0.087 per GB after 100 GB free) is the existing verified row from 1 Dec 2026; the pricing page could not be re-fetched today (tool limit). P01-T10 added to Used in for Azure internet egress price, the exchange rate, Lab Linux standard and Docker. Header 110 → 117 verified, 1 assumption, 10 → 11 to verify.

## 2026-12-02 · P01-T10 question bank · `p01-t10-hybrid-connectivity-questions.html`

- **Built against:** the P01-T10 topic page of the same date.
- **114 questions:** Recall 67, Applied 20, Judgement 27. One per testable point, across 26 sections and failure cards; every anchor exists on the page and every label matches its heading or failure-card title (checked by script).
- **Applied numbers differ from the page's examples:** 15 tunnels on one gateway, 5 × £0.0114 × 730 = £41.61; tunnel overhead 184 − 134 = 50 bytes; 73-byte overhead → 1,427-byte inner MTU; local preference 150 with a longer AS path against 100 with a shorter one; `Active` in a summary line; 340 pings lost at 0.5 s = 170 s; keepalive 10 / hold 30 → 20–30 s outage; hold times 30 and 9 → 9; longest-prefix match with a /24 and a /25 (.200 to the acquired company, .10 to Azure); Local against metered at 35,000 GB (metered £1,000.96, Local saves £85.94) and 12,000 GB (metered £561.66); 100 Mbps unlimited against metered break-even ≈ 18,564 GB; 100 Mbps flat out = 32,850 GB a month; 99.99% = 4.38 minutes a month; 8,000 GB × £0.0191 = £152.80; a /16 announced over the circuit against a /24 over the VPN; 4,500 prefixes on a Standard circuit; two AWS VPN connections US$73.00; £520 × 36 = £18,720; a /24 inside a /16 captures 256 addresses. All recomputed by hand and in code where arithmetic.
- **Shuffle:** seeded (2026120210), answer positions A 29, B 29, C 28, D 28. After rewriting 48 option sets, no correct option is the longest by more than three characters.
- **Checks:** keyboard-only full run (keys 1–4 and Enter) at 1440 px and 390 px and with browser storage blocked answered all 114 with no script errors and no horizontal scroll; every feedback link pointed at a page anchor (26 distinct); alternating keyed and wrong answers scored 57 / 114 as expected.

## 2026-12-04 · P01-T11 topic page · `p01-t11-dns.html`

- **Tier and length:** Working. 5,332 prose words (`wordcount.py`), 15,956 words in all. Hero estimate ≈ 3 h. Prerequisites P01-T06, P01-T09 and P01-T10. Next topic P01-T12.
- **Scope:** the name tree, zones and delegation (NS records, glue, registrar and registry); stub, recursive and authoritative servers, root hints and QNAME minimisation; caching, TTLs and negative caching (RFC 2308, RFC 9520); record types (A, AAAA, CNAME and the apex rule, alias records, MX, TXT for SPF and DMARC, CAA, NS, SOA, PTR, SRV); primary and secondary servers, the SOA serial, NOTIFY and zone transfer; split-horizon, private zones, the .internal TLD and why not .local; Azure-provided DNS (168.63.129.16), Private DNS zones and DNS Private Resolver with forwarding rulesets; Route 53 equivalents; why DNS sits behind so many outages; DNSSEC and dangling records at concept level. Cut to later topics: private endpoints and their DNS in depth (P04-T08), HTTP (P01-T12), TLS and certificates (P01-T13). Cut as out of scope: EDNS detail, DNS over HTTPS and TLS beyond a mention, DNSSEC key management, resolver and server internals, dynamic updates.
- **Sections:** 01–12 per S4. Worked examples: RVW's public records reviewed and designed (apex alias, www CNAME to the CDN, MX, SPF, DMARC, CAA, a dangling campaign CNAME found); predicting and planning a cut-over (TTL 3,600 s lowered one old TTL ahead, worst case then 60 s); designing hybrid name resolution between RVW's sites and Azure (conditional forwarders on-premises to a Private Resolver inbound endpoint; outbound ruleset for the on-premises zone; Bicep alias record and PowerShell forwarder shown, not run). Failure modes: users on the old system after a move; new record still "not found" (negative caching); answer depends on which name server is asked (serial not raised); staff cannot reach what customers can (split-horizon); forgotten name serving someone else's content; DNS host move failing for some users (old DNSSEC DS record left at the registrar). Anti-patterns: TTL 60 on everything; rvw.local for the internal network; records added by hand in the portal. Scenarios: utilities (old zones deleted 6 h after a name-server change, up to 42 h at risk), health (integration engine that cached a name for ever, about 7,750 messages queued), public sector (domain renewal notice nobody read). Diagrams: lab, name tree, lookup path, hybrid resolution.
- **Lab:** Docker Engine 29.9.3. `p11lab` = `ubuntu:26.04` (26.04.1) after `apt-get upgrade`, plus bind9, bind9-dnsutils and bind9-utils 9.20.24, iproute2, iputils-ping, tcpdump, nftables and procps; built from the Dockerfile's RUN commands in a container with the sandbox's apt sources switched to HTTPS through its proxy (sandbox detail; `docker build` itself not run, as on earlier pages). Two networks: internet 198.51.100.0/24 (root .10, TLD .20, ns1 .30, ns2 .31, CDN edge .40, resolver .53, home client .100) and office 10.4.1.0/24 (corpdns 10.4.1.53, also on the internet network at .54, and pc 10.4.1.15). Zones: a lab root and example., ribblevalewater.example (serial 2026120401, negative-caching time 300 s), cloudedge.example, and the split internal view with rvw.internal. Helper `rr.sh` edits a record on ns1, raises the serial and reloads. BIND's notify-delay (5 s) means a secondary lags a rapid change, so the project waits 10 s after each change. The office network was first 10.40.x and overlapped RVW's Azure hub (10.40.0.0/22, P01-T06); it was moved to 10.4.1.0/24 and the split capture re-taken.
- **Captures (4 Dec 2026, real, `/home/claude/p11/cap/`):** `dig +trace` from the lab root (`cap1_trace`); a cached and uncached dig with the resolver's tcpdump (`cap2`); every record type and the CNAME-at-apex refusal (`cap3`); one authoritative server down (804 ms) and both down (SERVFAIL, EDE 22, 10 s), made with nftables drop rules because a stopped named refused at once (`cap4`); an unprepared and a prepared cut-over (`cap5a`, `cap5b`); negative caching of a record created after a "not found" (`cap6`, re-taken on a fresh lab, serial 01 → 02); a forgotten serial (`cap7`, re-taken, 02 → 03); split-horizon answers from the office and home clients (`cap8`); the dangling CNAME (`cap9`). Code blocks are rendered from the capture files by build/`build.py`; markers match output lines only unless tagged as a command line. 18 code blocks, 85 markers, each matched by a table row.
- **Not executed:** the Bicep alias record, the PowerShell conditional forwarder and every Azure and AWS behaviour (described from documentation). `docker build` itself (as above).
- **Project, executed in the build lab:** `project_run.sh` ran every step from a clean lab, including the TTL change and cut-over, negative caching, the forgotten serial and the split answers; step 6 was reworded to match the order in `cap5b` and re-run; teardown left bridge, host and none.
- **Figures (`/home/claude/p11/calc.py`):** Azure DNS for RVW: 4 public zones £1.53, 40 M public queries £12.20, 30 private zones £9.91, 200 M private queries £61.00, Private Resolver (inbound, outbound, one ruleset) £276.41, total £361.05 a month, £4,332.61 a year; two D2s_v5 DNS VMs £123.52 a month for comparison; AWS Resolver endpoints US$365.00 (£280.77) a month; TTL table for one name and 2,000 resolvers: 3,600 s £0.44, 300 s £5.27, 60 s £26.35 a month; anti-pattern 50 names, 72 M → 4,320 M queries a month, £21.96 → £811.30; .local rename 2 engineers × 60 days × £600 = £72,000 (illustrative); negative cache 300 s against BIND's 10,800 s cap; delegation TTL 172,800 s = 48 h; scenarios 48 − 6 = 42 h and 3,100 × 2.5 = 7,750 messages. Prices from the Azure Retail Prices API in GBP and USD (Zone 1), 4 Dec 2026, at £1 = US$1.30. While writing this entry, `calc.py`'s anti-pattern still used 400 names from a draft; it was corrected to the page's 50 names, which give the page's figures.
- **Checks:** first-use sweep in reading order: "explained below" glosses replaced with real explanations; IN class, header section counts, TTL, A record, Traffic Manager, CDN, privatelink, Zone 1, Terraform, DoH, rndc and +nodnssec explained at first use; diagram labels simplified. Wording corrections: Linux caching (no system-wide cache by default), Java's caching attributed to OpenJDK, the PDNS private-sector date removed, "can often get" a certificate. Marker cross-check: 85 markers, 85 rows. Headless Chrome at 1440 px and 390 px: no script errors (fonts request only, blocked in the test), no horizontal scroll, every anchor and sub-navigation id resolves, no SVG overflow, no duplicate ids; four diagrams inspected.
- **Register:** new rows under Products and specifications: Azure DNS prices; Azure DNS zones, records and alias records; Azure-provided DNS and Azure Private DNS zones; Azure DNS Private Resolver; AWS Route 53 prices and Resolver endpoints; Java DNS caching defaults. Under Lab and set-up tooling: DNS lab tools and BIND behaviour. Under Law and standards: the .internal TLD; DNS negative caching standards; DNS delegation TTLs; NCSC Protective DNS. P01-T11 added to Used in for Lab Linux standard, Docker, the exchange rate, Azure Standard_D2s_v5/D4s_v5/D8s_v5 prices, IPv6 documentation prefixes and NCSC Cyber Assessment Framework. Header 117 → 128 verified, 1 assumption, 11 to verify; checked 4 Dec 2026.
- **Noted, not changed:** the register's Certifications table holds many product and networking rows (from P01-T07 onwards) that belong under Products and specifications. They were left in place for a separate tidy-up so this change stays limited to P01-T11.
- **Next:** the P01-T11 question bank.

## 2026-12-05 · P01-T11 question bank · `p01-t11-dns-questions.html`

- **Built against:** the P01-T11 topic page of 4 December 2026.
- **133 questions:** Recall 72, Applied 34, Judgement 27. One per testable point, across 29 sections and failure cards, in page order; every anchor exists on the page and every label is taken from its heading or failure-card title by script.
- **Applied numbers differ from the page's examples:** delegation TTL 172,800 s = 2 days; 1,800 − 25 = 1,775 s left in a cache; NXDOMAIN cached for the smaller of an SOA TTL of 900 and a negative-caching time of 600; a lookup at 09:00 with 900 s negative caching expires about 09:15 whatever time the record is created; TTL 7,200 s → up to 2 hours stale; TTL 1,800 s → about 15 minutes on average; a 2-minute requirement → TTL at most 120 s at the switch; TTL 14,400 s → lower at least 4 hours ahead; 1,000 resolvers at TTL 60 for 30 days = 43.2 million queries; one name at TTL 300 with 1,000 resolvers = 8.64 million queries, £2.64; 20 names at TTL 60 = 60 times the queries of TTL 3,600, 1,728 million, £416.02 with the tiered rate; 54 of 600 records dangling = 9%; 40 Azure DNS zones £10.68; 1,500 million queries £381.25; Private Resolvers in two regions £552.82; a three-address Route 53 Resolver endpoint US$273.75; delegation TTL 86,400 s with old zones deleted after 4 hours → up to 20 hours at risk; 2,000 messages a day for 3 days = 6,000; serial 2026120403 → 2026120501 on the next day; MX preferences 10 and 20; a zone-file target without its final dot; flags qr aa rd; a 300 s A record behind a 3,600 s CNAME. All recomputed in code.
- **Shuffle:** seeded (2026120511), answer positions A 34, B 33, C 33, D 33. After rewriting 46 option sets, no correct option is the longest by more than three characters.
- **Checks:** keyboard-only full run (keys 1–4 and Enter) at 1440 px and 390 px and with browser storage blocked answered all 133 with no script errors and no horizontal scroll; every feedback link pointed at a page anchor (29 distinct); alternating keyed and wrong answers scored 67 / 133 as expected.
- **Register:** no new rows; every price and limit used is in the rows added with the topic page.
- **Builder:** the bank's stylesheet and player script were reconstructed from the P01-T10 bank, so P01-T11 looks and behaves the same; the questions, shuffle and length checks are in `/home/claude/p11/bank/`.

## 2026-12-05 · P01-T12 topic page · `p01-t12-http.html`

- **Tier and length:** Working. 4,705 prose words (`wordcount.py`), about 13,000 words in all. Hero estimate ≈ 3 h. Prerequisites P01-T05, P01-T08, P01-T09 and P01-T11. Next topic P01-T13. A first draft had 3,840 prose words; the gap was in Section 01 (URLs and query strings, REST and resource design, lost updates with If-Match and 412, CORS and preflight, choosing status codes, cache keys and purges, the three kinds of timeout), which was filled with in-scope material rather than longer explanations.
- **Scope:** messages (URL parts, request and status lines, headers, CRLF, bodies, Content-Length and chunked encoding); methods with safe and idempotent semantics, idempotency keys, REST at concept level, conditional writes; header groups, content negotiation, compression, cookies, Authorization schemes, CORS; status-code classes and attributing a response to the caller, a gateway or the server (Server header, error format, timing, request IDs, gateway logs with upstream status); problem details (RFC 9457); redirects 301/302 against 307/308; caching (Cache-Control directives, private and shared caches, ETag and conditional requests, 304, Vary, heuristic freshness, cache keys, purge); keep-alive, the three timeouts, HTTP/1.1, HTTP/2 and HTTP/3 compared. Cut to later topics: TLS and certificates (P01-T13), load balancers, CDNs and WAFs as components (P01-T14), identity and tokens (P05), API design in depth and OpenAPI (P10), asynchronous patterns and callbacks (P11). Cut as out of scope: HTTP/2 and HTTP/3 framing detail, WebSockets and server-sent events, range requests, cookie internals beyond the security attributes, content negotiation of languages.
- **Sections:** 01–12 per S4. Worked examples: attributing six failed partner calls (caller, gateway or server, with evidence); designing caching headers per resource with an OpenAPI 3.2 fragment for /tariffs; the timeout chain (API 20 s < Application Gateway 25 s < Front Door 30 s < client 35 s) and the retry contract by status code. Failure modes: 504 at a timeout with the work done anyway; 413 before the server; stale content after a change; writes lost through 301 redirects; 429 storms from callers ignoring Retry-After. Anti-patterns: every response a 200; everything a POST; personal data in URLs. Scenarios: utilities (account page cached by a CDN with no Cache-Control), health (pathology orders duplicated by POST retries after 504), public sector (intermittent 502s from a Node.js keep-alive timeout shorter than an AWS load balancer's). Diagrams: lab, which hop writes which codes, cache decision.
- **Lab:** Docker Engine 29.9.3. `p12lab` = `ubuntu:26.04` (26.04.1) after `apt-get upgrade`, plus nginx 1.28.3, curl 8.18.0, python3 (interpreter 3.14.4), tcpdump 4.99.6, netcat-openbsd 1.234, iproute2 6.19.0, iputils-ping, procps and ca-certificates; built from the Dockerfile's RUN commands in a container with the sandbox's apt sources switched to HTTPS through its proxy, then committed (sandbox detail; `docker build` itself not run, as on earlier pages). Networks internet 203.0.113.0/24 (client .100, gw .4) and spoke 10.40.16.0/24 (gw .4, api .20). `api.py` is a 150-line HTTP/1.1 API with real status codes, problem details, ETags, an idempotency-key store, 301 and 308 redirects, a chunked export, an 8-second report and a maintenance switch. `gw.conf` is nginx with request IDs, `proxy_pass_header Server`, a cache for /tariffs, a 2 r/s burst-4 limit answered with 429, a 64 KB body limit, a 3 s response timeout, and HTTP/2 on port 81.
- **Lab defects found while building, fixed before the captures used on the page:** (1) the API answered 301 without reading the request body, so the unread body on the kept-open connection was parsed as the next request and the redirected request failed with 400; the API now always reads the body (noted on the page beside the project). (2) Captures hit the gateway's rate limit before the rate-limit capture; spacing added. (3) The slow report's completion was not logged because writing to the connection the gateway had closed raised BrokenPipeError; the API now logs "caller had gone; response not delivered", which is what the page shows.
- **Captures (5 Dec 2026, real, `/home/claude/p12/cap/`):** a request typed with nc and the raw response; curl -v through the gateway; five methods with an idempotent retry and a 405; a chunked export through cat -A; eleven failing requests with status, time and writer (401, 403, 404, 415, 400 from the API; 413 and 429 from the gateway; 500 from the API; 504 after 3.004 s and 502 in 0.8 ms from the gateway; 503 with Retry-After: 120 from the API); a 500 problem body against nginx's 504 page; the gateway log (status and upstream status) against the API log for the same request IDs, with the API's 200 after 8,001 ms not delivered; MISS, HIT, 304 from the gateway and from the API, EXPIRED after 61 s, and an uncached private, no-store account; 301 (405 after redirect, final method GET) against 308 (201, POST kept); connection reuse and an HTTP/2 response. Code blocks are rendered from the capture files by build/`build.py`; the status block shows the long -w format once as $W. 11 code blocks, 70 markers, each matched by a table row.
- **Not executed:** Azure Front Door, Application Gateway, API Management, AWS load balancers and API Gateway, CDN cache rules and purges, Application Insights and PowerShell's Invoke-WebRequest are described from documentation. The OpenAPI fragment was validated with openapi-spec-validator 0.9.0 but not deployed.
- **Project, executed in the build lab:** `project_run.sh` ran steps 2–10 from a clean lab: the API accepted a request without Host (200) and the gateway refused it (400); two POSTs without a key made readings 1 and 2, two with one key made only reading 3; 405 with Allow: GET; 504 at 3.004 s with the API's 200 at 8,000 ms not delivered; MISS, HIT, HIT and no cache status on the account; 405 with GET after the 301 and 201 with POST after the 308; with `proxy_read_timeout 10s`, 200 in 8.0 s; teardown left bridge, host and none.
- **Figures (`/home/claude/p12/calc.py`):** 5 million lookups a day = 57.9 a second; 30 edge caches at max-age 60 and 300 → at most 43,200 and 8,640 origin requests a day (hit ratios 99.14% and 99.83%); incident peak 600 req/s at 150 per VM → 5 VMs (N+1) £308.79 a month against 2 cached £123.52 (D2s_v5 £0.0846 an hour, 730 h); 3,000 GB a month at 20 KB → (3,000 − 100) × US$0.087 = US$252.30 ≈ £194.08, compressed to a quarter 750 GB → US$56.55 ≈ £43.50, saving £150.58 a month, £1,806.92 a year; Application Gateway WAF v2 £250.46 a month fixed, £290.61 at 5 capacity units; 2% of 1.2 million calls = 24,000 hidden failures a day, 720,000 a month; 1.2 million requests × 90 days = 108 million log lines a hop, 432 million on four hops; scenarios 25 min × 76 = 1,900 views, 70 × 2 = 140 duplicate orders, 0.3% of 1.1 million = 3,300 errors; chunk sizes 0x10 = 16 and 0x19 = 25 bytes; rate limit 1 + 4 = 5 of 8 pass. Prices from the register, at £1 = US$1.30.
- **Checks:** first-use sweep in reading order (fixed URL before use, Front Door, gRPC, RFC, Application Insights, VM and VNet, Node.js, Core Rule Set, capacity units, egress, AWS); wording corrections (a 429 may carry Retry-After; some errors such as 404 can be cached without being told; Front Door honours origin headers where caching is enabled on the route; CORS preflight conditions; the 304 saving stated for large responses); marker cross-check 70 = 70; headless Chrome at 1440 px and 390 px: no script errors (fonts request only, blocked in the test), no horizontal scroll, every anchor and sub-navigation id resolves, no SVG overflow, no duplicate ids; three diagrams inspected.
- **Register:** new rows under Products and specifications: Azure Front Door origin response timeout; Azure API Management forward-request timeout; Application Gateway WAF request size limits; Application Gateway access log fields; AWS load balancer and API Gateway timeouts; Node.js HTTP server keep-alive. Under Lab and set-up tooling: HTTP lab tools and behaviour. Under Law and standards: HTTP standards; Idempotency-Key header (still a draft, -09 of 21 November 2026; recheck); GDS API technical and data standards. P01-T12 added to Used in for Lab Linux standard, Docker, the exchange rate, D2s_v5/D4s_v5/D8s_v5 prices, Azure network component prices, Azure internet egress price, Application Gateway 502 causes, Azure networking components by layer, OpenAPI Specification and Python. Header 128 → 138 verified, 1 assumption, 11 to verify; checked 5 Dec 2026.
- **Next:** the P01-T12 question bank.

## 2026-12-05 · P01-T12 question bank · `p01-t12-http-questions.html`

- **Built against:** the P01-T12 topic page of the same date.
- **135 questions:** Recall 78, Applied 35, Judgement 22. One per testable point, across 29 sections and failure cards, in page order; every anchor exists on the page and every label is taken from its heading or failure-card title by script.
- **Applied numbers and outputs differ from the page's examples:** a URL with port 8443 and a fragment; Content-Length 250; chunk size 0x1a = 26; an idempotency key repeated on a POST (one reading); a stale If-Match (412); a gateway 413 read from a -w line; 504 at exactly 20.0 s; 502 in under 1 ms; problem details against an HTML error page; gateway log lines status=500 upstream=500 and status=504 upstream=504 time=30.002 with the server's 200 41000ms; a 3 r/s burst-2 limit with 10 requests (3 pass); 302 with curl -L (GET); private, max-age=600 at a CDN; 304 from a gateway's own copy; a 22-second request with Application Gateway's 20 s default; retries of 1 + 4 = 5 s; one year = 31,536,000 s; 10 caches at max-age 600 = 1,440 and 20 at 120 = 14,400 origin requests a day; 900 req/s at 200 per VM = 6 VMs, £370.55 a month; a 3 MB body against the WAF's 2 MB limit; 1% of 3 million = 30,000 hidden failures a day; 500,000 × 30 days × 3 hops = 45 million log lines; 2,000 GB egress £127.15, compressed £26.77; an Application Gateway log with HttpStatus 504 and no ServerStatus; 40 × 3 = 120 duplicate orders; a 120 s load balancer idle timeout needing a longer application keep-alive. All recomputed in code.
- **Shuffle:** seeded (2026120512), answer positions A 34, B 34, C 34, D 33. After rewriting 26 option sets, no correct option is the longest by more than three characters.
- **Checks:** keyboard-only full run (keys 1–4 and Enter) at 1440 px and 390 px and with browser storage blocked answered all 135 with no script errors and no horizontal scroll; every feedback link pointed at a page anchor (29 distinct); alternating keyed and wrong answers scored 68 / 135 as expected.
- **Register:** no new rows; every fact used is in the rows added with the topic page.

## 2026-12-05 · P01-T13 topic page · `p01-t13-tls-certificates-and-public-key-cryptography.html`

- **Tier and length:** Working. 4,945 prose words (`wordcount.py`, rewritten in this session to the review's rules: <p> and <li> in Sections 01–12, callouts and ol.diag included; cards, tables, code, figures, dl.defs, ol.chain and the project box excluded), 15,428 words in all. Hero estimate ≈ 3 h. Prerequisites P01-T05, P01-T08, P01-T11 and P01-T12. Next topic P01-T14.
- **Scope:** TLS's three guarantees; hashes, HMAC and why fast hashes do not suit passwords (deferred to P05); symmetric encryption, AES, AEAD/AES-GCM, PBKDF2 and salt; key pairs, RSA and elliptic curves, ECDHE key exchange and forward secrecy, digital signatures, relative speed; post-quantum hybrid key exchange (X25519MLKEM768) at concept level; X.509 certificates field by field, CSRs, SAN, EKU, Basic Constraints, DV/OV/EV; trust stores, roots, intermediates and chains, public and private CAs; the TLS 1.3 handshake, cipher suites, session tickets and 0-RTT, TLS 1.2 and the deprecated versions; the four common failures (out of date including client clocks, name mismatch, untrusted chain, no common version) with each client's wording; mutual TLS; lifetimes under CA/Browser Forum SC-081, ACME, platform-managed renewal, revocation, Certificate Transparency and CAA, expiry checks and key mismatch. Cut to later topics: identity, tokens and password storage (P05); load balancers, CDNs and WAFs as components (P01-T14); secrets management and Key Vault in depth (P05). Cut as out of scope: cipher internals and modes beyond CBC against GCM, Diffie–Hellman mathematics, TLS record layer and extensions beyond SNI and ALPN, certificate policies and name constraints, OCSP stapling, DANE, ECH (P01-T05 covers it), code signing and S/MIME.
- **Sections:** 01–12 per S4. Worked examples: certificate specification for RVW's customer API across Front Door, Application Gateway, App Service, the billing partner's listener and an internal service, with an illustrative Key Vault certificate policy (8 markers); mutual TLS design for the billing partner (decision table); six TLS failures diagnosed to a check and an owner. Failure modes: expiry outage; missing intermediate (browser works, code fails); renewed but old certificate served; older clients after a policy change; partner's renewed client certificate without clientAuth; wrong private key. Anti-patterns: verification switched off; one wildcard key everywhere; ten-year internal certificates. Scenarios: utilities (loggers whose clocks reset after battery changes), health (expired 2006 private root), public sector (integration pinned to an old root after the April 2026 DigiCert distrust). Diagrams: lab, chain of trust, TLS 1.3 handshake, TLS termination on RVW's API path.
- **Lab:** Docker Engine 29.9.3 in the build sandbox (Firecracker microVM, kernel 6.18.44, cgroup v1). `ubuntu:26.04` pulled 5 Dec 2026 (digest sha256:a8417def3fc3…, a newer image than the 1 Dec digest), reporting Ubuntu 26.04.1 LTS. `p13lab` = that image after `apt-get upgrade`, plus OpenSSL 3.5.5 (package 3.5.5-1ubuntu3.8), nginx 1.28.3, curl 8.18.0, python3 (3.14.4), tcpdump 4.99.6, iproute2, iputils-ping, procps, ca-certificates 20261130 (112 roots) and faketime 0.9.10; built from the Dockerfile's RUN commands in a container with the sandbox's apt sources switched to HTTPS through its proxy, then committed (sandbox detail; `docker build` itself not run, as on earlier pages). One network, spoke 10.40.16.0/24: web .20 and client .100. `pki.sh` builds an EC P-384 root (10 years), an EC P-256 issuing CA (pathlen:0, 5 years), a 90-day server certificate with two SAN names, an expired certificate (2 August to 30 November 2026, set with `-not_before/-not_after`), a separate partner client CA and client certificate, and a self-signed "rogue" client certificate. `tls.conf` serves port 443 correctly, 8443 expired, 9443 leaf only, 10443 TLS 1.3 only, and 11443 with `ssl_verify_client on`.
- **Lab defect found while building, fixed before the captures used on the page:** the first `up.sh` copied server.key to the client; the server key was removed from the copy list so only the root and the partner's own key reach the client.
- **Captures (5 Dec 2026, real, `/home/claude/p13/cap/cap01–cap15`):** SHA-256 of two one-character-different strings and an HMAC; AES-256-CBC with PBKDF2 (33 → 64 bytes, Salted__, bad decrypt with a wrong passphrase); openssl speed (AES-256-GCM 15,292,279k bytes/s at 16 KiB; RSA 2048 3,329 sign/s, 45,024 verify/s; ECDSA P-256 44,240 sign/s, 14,200 verify/s); EC signature verified and failed after one digit changed; the server certificate decoded (key and signature hex shortened to one line each, disclosed in the header); openssl verify OK, error 20 and error 10; the trust store before and after `update-ca-certificates` (1 added); curl -v handshake (TLSv1.3 / TLS_AES_256_GCM_SHA384 / X25519MLKEM768, three certificate levels); s_client chain and verdict; the four failures in curl (exit 60 with codes 10 and 20, name mismatch, exit 35 with alert protocol version) and -k returning 200; the same in s_client (codes 10, 62, 21, alert 70); faketime client five weeks slow (code 9); mutual TLS (400 no certificate, 400 untrusted certificate, 200 with the partner's, and the log's NONE, FAILED:self-signed certificate, SUCCESS); expiry checks with -checkend and on the wire; public-key hashes and nginx key values mismatch. curl's four-line advice after each error is omitted, disclosed in each header. Code blocks are rendered from the capture files by build/`build.py`, so every output line matches its file; 101 markers, each matched by a table row (checked per block).
- **Separate measurement, not a page capture:** `openssl speed rsa2048 rsa4096` in `p13lab`: RSA 2048 2,808 and RSA 4096 476 signatures a second, used in the misconception on key size and recorded in the register.
- **Not executed:** the Key Vault certificate policy (illustrative; field names from the Key Vault REST API; not deployed or schema-validated). Front Door, Application Gateway, API Management, App Service, Key Vault, ACM and AWS Private CA behaviour is described from documentation. Windows commands in Section 08 (certutil, Get-ChildItem Cert:, Test-NetConnection) were not run. Client error strings for Chrome, Java, .NET and Python in Section 01's table are from documentation and knowledge, not captured; only the curl and OpenSSL wording was captured.
- **Project, executed in the build lab:** `project_run.sh` ran steps 2–10 from a clean lab (all except building and removing the image): certificate read; verify OK and error 20; curl 200 and s_client showing X25519MLKEM768 and code 0; the four failures as above and -k 200; 9443 fixed with the full-chain file and `nginx -s reload`, then 200; mutual TLS 400, 400, 200 with the three log verdicts; expiry loop printing 89 and −5 days; teardown left bridge, host and none.
- **Figures (`/home/claude/p13/build/calc.py`):** AES 15.3 GB/s on one core; ECDSA signs 13.3 times faster than RSA 2048, RSA verifies 3.2 times faster; one RSA signature (300 µs) against 4.6 MB of AES; renewals for 60 public certificates at 398/200/100/47 days = 55/110/219/466 a year, manual at 2 h and £75 an hour = 110 h £8,254 / 219 h £16,425 / 438 h £32,850 / 932 h £69,894; Key Vault renewal fees at £2.2875 = £125.87 / £250.48 / £500.96 / £1,065.88 (1.5% of the manual cost at 47 days); Key Vault policy renewing at 60% of six months ≈ day 110, about 70 days' margin; 12 partners at 90 days ≈ 49 renewals a year; wildcard on 25 servers at 47 days = 194 installs, 97 h, £7,281; 140 internal certificates × 2 h = 280 h, £21,000; 40,000 records × 7 days = 280,000; 4.5 h × 700 payments = 3,150; AWS Private CA US$400 = £307.69 a month, US$50 = £38.46; loggers 420 of 3,500 (12%) × 96 × 9 days = 362,880 readings; RSA 4096 2,808 ÷ 476 ≈ 6. Prices from the Azure Retail Prices API (GBP, UK South, Key Vault) and AWS pricing pages, 5 Dec 2026, at £1 = US$1.30.
- **Checks:** first-use sweep in reading order by an automatic acronym sweep and a read-through (fixed: CA before its definition in the lab paragraph, API, s_client in the lab diagram, ASCII, CPU in a block header, IETF/RFC, Java/.NET/Python, Front Door, App Service, AWS and ACM in the comparison table, HashiCorp Vault, DigiCert and GlobalSign, CDN, WSL in Section 08, apex domain, SSL profile, middleboxes, webhooks, sha256sum/openssl dgst, genpkey/pkey, wc -c, ASN1 OID/NIST CURVE, GMT, h2, secBits, peer signature lines). Marker cross-check per code block. Headless Chrome at 1440 px and 390 px: no script errors (fonts request only, blocked in the test), no horizontal scroll, every anchor and sub-navigation id resolves, no SVG text outside its viewBox, no duplicate ids; four diagrams inspected, and the chain and handshake diagrams re-laid out after the first render (a label line and an arrow crossed text).
- **Process notes:** this session's sandbox held none of the earlier build workspace, so `wordcount.py`, the page builder and the bank builder were rewritten. The page's CSS was assembled from the curriculum's design-system CSS (page width set as in the template) plus the template v1.3-SA component CSS, and the scripts are the template's; the result was compared visually, not byte for byte, with P01-T12. The Ubuntu trust store count (112) replaced an earlier draft's "about 150" after checking the image.
- **Register:** see the register entry below.

## 2026-12-05 · P01-T13 question bank · `p01-t13-tls-certificates-and-public-key-cryptography-questions.html`

- **Built against:** the P01-T13 topic page of the same date.
- **148 questions:** Recall 75, Applied 45, Judgement 28. One per testable point, across 33 sections and failure cards, in page order; every anchor exists on the page and every label is taken from its heading or failure-card title by script.
- **Applied numbers differ from the page's examples:** 50 bytes encrypted with the lab's openssl enc settings = 80 bytes; 9,000 handshakes a second = 1 core for ECDSA and 3 for RSA 2048; 78 ms with TLS 1.2 = 234 ms to the first request (156 ms with 1.3); checkend 604800 = 7 days; 40 certificates at 100 days = 146 renewals; 90-day certificate renewing at 70% = day 63, 27 days' margin; validity at most 3 months from March 2027; 18 partners at 60 days ≈ 110 renewals; 50 certificates at 47 days = 388 renewals, £58,245 manual and £887.55 in Key Vault fees; 25,000 records × 10 days = 250,000; 30 servers at 100 days ≈ 110 installs; AWS Private CA US$400 × 12 ÷ 1.30 = £3,692; 3 h × 900 payments = 2,700; 300 loggers × 96 × 5 = 144,000; RSA 4096 ≈ 6 times slower. Output-reading questions use new values (a TLS_AES_128_GCM_SHA256 / X25519 / RSASSA-PSS line, Not Before a day ahead, a 2 March device clock, a wildcard SAN, an Application Gateway-style 400). All recomputed in code.
- **Shuffle:** seeded (2026120513), answer positions A 37, B 37, C 37, D 37. After rewriting 117 option sets in three passes, the correct option is the longest by more than three characters in 2 of 148 (Q23, Q44).
- **Checks:** keyboard-only full run (keys 1–4 and Enter) at 1440 px and 390 px and with browser storage blocked answered all 148 with no script errors and no horizontal scroll; every feedback link pointed at a page anchor (33 distinct); alternating keyed and wrong answers scored 74 / 148 as expected.

## 2026-12-05 · Register rows for P01-T13

- **`volatile_facts.html`:** new rows under Products and specifications: Azure Front Door managed TLS certificates; Application Gateway TLS policy, Key Vault certificates and mutual authentication; Azure Key Vault certificate prices; AWS certificate services and prices; Let's Encrypt service changes; Azure TLS 1.0 and 1.1 retirement; DigiCert Global Root CA distrust. Under Lab and set-up tooling: TLS lab tools and behaviour. Under Law and standards: Public TLS certificate lifetimes (CA/Browser Forum SC-081); Chrome Root Program: server-only public certificates; TLS and certificate standards; NCSC: Using TLS to protect data; NCSC post-quantum migration timelines; ICO: encryption in transit. P01-T13 added to Used in for Lab Linux standard, Docker (captures on 29.9.3), Official runtime images and the exchange rate. Header 138 → 152 verified, 1 assumption, 11 to verify; checked 5 Dec 2026.
- **Rebuilt, not patched:** the register's body was re-emitted in this session with the new rows inserted; its CSS comes from the curriculum's design system, as before, and the existing rows' text is unchanged.
- **Open:** Chrome Root Program dates: secondary sources give 15 June 2026 for server-only leaf certificates, while CAs citing policy v1.8 give 15 March 2027; the page and register use v1.8's dates and the row is flagged recheck. Front Door's 72-hour propagation figure comes from a Microsoft Q&A answer, not product documentation. The Certifications table still holds many product and networking rows that belong under Products and specifications (noted at P01-T11); the P01-T13 rows were placed in the right sections and the tidy-up remains open.
- **Next:** P01-T14 Load balancers, proxies, CDNs and WAFs.

## 2026-12-05 · P01-T14 topic page · `p01-t14-load-balancers-proxies-cdns-and-wafs.html`

- **Tier and length:** Working. 5,603 prose words (`wordcount.py` to the review's rules), 16,204 words in all. Hero estimate ≈ 3 h. Prerequisites P01-T05, P01-T07, P01-T12 and P01-T13. Next topic P01-T15. Built as "topic file only" at the user's request; the question bank and register rows followed later the same day (entries below).
- **Scope:** reverse and forward proxies; frontends, pools and the two decisions a load balancer makes; layer 4 pass-through (DNAT with conntrack) against full proxies; health checks (interval × fall, rise, shallow against readiness checks, fail-open and fail-closed), retries and redispatch; algorithms (round robin, least connections, hashing, weights); session affinity by address and by cookie; draining and deregistration delay; global load balancing by DNS and anycast; CDNs (hit ratio, origin offload, cache keys, Set-Cookie and private, versioned file names, purges, stale-on-error); WAFs (SQL injection and XSS, the OWASP CRS, anomaly scoring, paranoia levels, detection and prevention, false positives and narrow exclusions, what a WAF cannot see); DDoS at layers 3–4 against layer 7; placement and origin lock-down (service tag plus X-Azure-FDID, Private Link); client addresses through proxies (X-Forwarded-For, PROXY protocol, X-Azure-ClientIP). Cut to later topics: API gateways and API Management (P10), service meshes and Kubernetes ingress (P04), bot management in depth and identity at the edge (P05). Cut as out of scope: TCP/UDP load-balancing internals beyond DNAT, GSLB product comparisons, CRS rule authoring.
- **Sections:** 01–12 per S4. Worked examples: RVW's edge design (Front Door Premium with managed WAF rules and Private Link, internal layer 4 load balancer, stateless servers) as an illustrative YAML specification; load-balancer settings with detection and drain arithmetic; WAF tuning from detection to prevention with a Front Door exclusion (illustrative JSON). Decision: four options A–D costed (£489.39, £527.62, £484.69, £766.06 a month). Failure cards: shallow check; deep check that empties the pool; probes blocked; affinity that breaks caching; trusting the wrong X-Forwarded-For entry; deployment 502s; WAF false positive after an upgrade; origin bypass. Anti-patterns: WAF instead of a fix; two WAFs; four layers in series. Scenarios: status-page surge, rate limit behind shared proxies, long-lived connections that never rebalance. Five diagrams.
- **Lab:** Docker Engine 29.9.3 in the build sandbox. `p14lab` = `ubuntu:26.04` (26.04.1 LTS) after `apt-get upgrade`, plus HAProxy 3.2.25, nginx 1.28.3 with libnginx-mod-http-modsecurity 1.0.3 and libmodsecurity3 3.0.14, modsecurity-crs 3.3.8, nftables 1.1.6, conntrack 1.4.9, socat 1.8.1.1, curl and python3; built from the Dockerfile's RUN commands and committed, as on earlier pages. Networks internet 203.0.113.0/24 and spoke 10.40.16.0/24: client, edge (nginx: TLS-less HTTP proxy, cache, ModSecurity), lb (HAProxy, and nftables for the layer 4 pass-through), app1–app3 (`app.py`).
- **Lab defects found while building, fixed before the captures used on the page:** the DNAT pass-through hung because Docker's raw-table rules dropped direct access and host masquerade rewrote sources (fixed with `gateway_mode_ipv4=nat-unprotected` on both networks and masquerade off on internet, recorded in the register); `pkill -f app.py` killed its own bash -c wrapper (now `pkill python3`); background processes started with & under docker exec died (now `docker exec -d`); libmodsecurity3 rejects `IncludeOptional`, so the CRS files are included explicitly; /whoami showed only the first X-Forwarded-For header (now `headers.get_all`); HAProxy's affinity cookie made every response uncacheable at the edge, so affinity moved to be_forms for /move only — kept as capture 8 and failure card f-affinity.
- **Captures (5 Dec 2026, real, `/home/claude/p14/cap/cap01–cap10`):** layer 4 pass-through and source addresses; a server killed (detection 4.18 s and 6.06 s at 2 s × 3; three 503s at 2,002 ms without redispatch, none with it); client addresses through layer 4 and layer 7 proxies and a forged X-Forwarded-For; round robin 8.137 s against least connections 2.259 s with one slow server (app3 received 2 of 60); health-check timing; shallow against readiness checks; draining (200 from app1 after 5.0 s) against an abrupt stop (502 after 1.16 s, SH--); affinity and its effect on caching; CDN (199 HIT of 200, 50 MISS with ?v=, a STALE copy 64 s old); WAF (rules 942100 and 949110 in detection and prevention, false positive on 942350 from "; update", exclusion id 10001). `cap04` timings changed between runs; the page was updated to the kept run ("about 3.6 times"). 98 markers, each matched by a table row.
- **Not executed:** the Front Door, Application Gateway, Azure Load Balancer, ALB, AWS WAF and Azure DDoS Protection behaviour is from documentation; `edge-design.yaml` and `fd-waf-exclusion.json` are illustrative and not deployed or schema-validated; Azure CLI commands in Section 08 were not run.
- **Project, executed in the build lab:** `project_run.sh` ran steps 2–10 from a clean lab: who sees which address (four cases including a forged header), kill a server, detection at 2 s × 3 (2 × 503, about 4.17 s) and 1 s × 2 (1 × 503, about 2.06 s) with redispatch off, shallow then deep checks, round robin then least connections, drain, cache and WAF steps; teardown left bridge, host and none.
- **Figures (`/home/claude/p14/build/calc.py`):** options A–D monthly costs above; a second WAF £290.61 a month, £3,487 a year; health-check failure windows Application Gateway 90 s → 9,000 failed requests, ALB 60 s → 6,000; drain arithmetic 20 requests per server, 6,240 a year; DDoS Network Protection £2,264.62 against IP Protection £153.08 a month; AWS WAF US$29 (£22.31); scenarios 1,333 requests a second, 86.7% refused, 375 against 2,625. Prices from the Azure Retail Prices API and AWS pricing pages, 5 Dec 2026, at £1 = US$1.30.
- **Checks:** first-use sweep; marker cross-check per code block; headless Chrome at 1440 px and 390 px with no script errors, no horizontal scroll, every anchor resolving and no SVG text outside its viewBox; two diagrams re-laid out after overlaps.
- **Register:** the T14 rows were prepared with the page but their upload was refused at the time (the user had asked for the topic file only); uploaded with the P01-T15 rows (entry below).

## 2026-12-05 · P01-T14 question bank · `p01-t14-load-balancers-proxies-cdns-and-wafs-questions.html`

- **Built against:** the P01-T14 topic page of the same date.
- **139 questions:** Recall 88, Applied 38, Judgement 13, across 36 sections and failure cards in page order; every anchor exists on the page and labels come from headings or failure-card titles by script.
- **Applied numbers differ from the page's examples:** numgen inc mod 4, ninth connection → first entry; 5 s × 2 → 10 s; 3 s × 4 → 9–12 s; 400 req/s over four servers for 8 s → 800 failures; 12 drains × 300 s = 60 min; hit ratio 498/500 = 99.6%; anomaly scores 3 + 3 = 6 (blocked) and 2 (passes); rate limit 8 req/s for a minute against 300; 150 edges × 2 probes a minute → 432,000 a day; 500 req/s × 0.1 s over five servers = 10 in flight, 150 failures a week; 10 s × 3 × 50 req/s = 1,500; Front Door 50 M requests = £57.00 and 2,000 GB = £125.80; DDoS at 10 and 20 addresses (US$1,990 against 2,944; 3,980 against 2,944); AWS WAF 2 ACLs, 10 rules, 50 M requests = US$50; 40,000 users every 20 s = 2,000 req/s; 100 edges at 60 s = 1.7 origin req/s; 3 proxies × 120 against 1,800 a minute = 80% refused. Each checked by hand.
- **Shuffle:** seeded (2026120514), answer positions A 35, B 35, C 35, D 34. After three passes rewriting option sets (81, then 31, then 6 flagged), no correct option is the longest by more than three characters.
- **Tooling:** the bank builder is now one parameterised kit (`/home/claude/bankkit:` `cfg.py`, `bank.py`, `bank_html.py`, `bank_test.py`, with the unchanged bank_extra.css and bank_player.js), run as python3 `bank.py` 14; question sources and option patches live in each topic's bank/ folder.
- **Checks:** keyboard-only full run at 1440 px, 390 px and with storage blocked: all 139 answered, no script errors, no horizontal scroll, 36 distinct feedback links; alternating answers scored 70 / 139 as expected.

## 2026-12-05 · P01-T15 topic page · `p01-t15-a-web-request-end-to-end.html`

- **Tier and length:** Working. 4,218 prose words (`wordcount.py`), 12,686 words in all; the first draft was 3,465 prose words, so the queueing and round-trip sections (c-queue, c-rounds) and three paragraphs were added to reach the S5 range. Hero estimate ≈ 3 h. Prerequisites P01-T08, P01-T11, P01-T12, P01-T13 and P01-T14. Closes Phase 01; next topic P02-T01 Programs, languages and runtimes.
- **Scope:** the request path hop by hop (browser caches, DNS, TCP, TLS, edge, load balancer, application, connection pool, database, return, rendering); request IDs and Server-Timing; nested timing and subtraction; the request as packets; round trips against work; cold against warm (resolver cache, edge cache, connection reuse); query plans, scans against indexes and growth with data; connection pools and their exhaustion; queueing (ρ ÷ (1 − ρ)) and headroom; cutting round trips (resumption, 0-RTT, HTTP/3, preconnect, 103 Early Hints, one host name); the browser's dependent steps, waterfalls and Core Web Vitals; failure at each hop by author and time; timeouts and retries along the path; percentiles and the tail; request IDs against distributed tracing (W3C Trace Context, OpenTelemetry, sampling). Cut to later topics: application performance and runtimes (P02), database design and replication (P03), observability platforms in depth (P12), front-end architecture (P02). Cut as out of scope: browser rendering internals, HTTP/3 and QUIC internals, queueing theory beyond the single-queue model.
- **Sections:** 01–12 per S4. Worked examples: narrating RVW's account page end to end on its production design (Front Door, Private Link, internal load balancer); a latency budget for a first visit on 4G (297 ms, 61% round trips; 207 ms returning; about 3.2 s unindexed), with its three assumptions labelled; a failure-point map for the design review. Decision: index against bigger server against edge caching against combined calls. Failure cards: pool exhaustion; the renewed certificate that never went live; averages fine, customers complaining; cold after deployment; fast in testing, slow with real data; nobody can say where the time went. Anti-patterns: the average target; tuning what you own; the long chain. Scenarios: utilities (month-start exports sharing a pool), retail (a fraud check's tail), health (six services in series). Three diagrams.
- **Lab:** Docker Engine 29.9.3. `p15lab` = `ubuntu:26.04` (26.04.1 LTS) after `apt-get upgrade`, plus postgresql-18 18.6, python3-psycopg 3.3.2 with psycopg_pool, bind9 9.20.24, nginx 1.28.3, HAProxy 3.2.25, OpenSSL 3.5.5, curl 8.18.0, tcpdump 4.99.6, python3 3.14.3. Eight containers on internet 198.51.100.0/24 and spoke 10.40.16.0/24: client, resolver and ns1 (BIND, static-stub zone because the lab has no root), edge (nginx: TLS from the lab CA, static files, cache, `$request_id`, trace log, keepalive 16 to the load balancer, `proxy_read_timeout 5s`), lb (HAProxy, least connections, /ready check, request ID in its log format), app1/app2 (`api.py`: pool of 4, 3 s wait, Server-Timing, request ID in an SQL comment), db (PostgreSQL 18, 50,000 accounts × 40 readings). `up.sh` publishes the edge on 127.0.0.1:8443 for the browser step.
- **Lab defects and findings while building, fixed before the captures used on the page:** a 40 ms delayed-ACK step in the tail, from the API writing headers and body separately (fixed by one write; wbufsize 64 KB; explained in the page's code table); nginx kept serving the old certificate after `nginx -s reload` because docker cp preserved the file's modification time and inode and nginx 1.27.4+ inherits SSL objects across reloads (`ssl_object_cache_inheritable`) — confirmed in nginx's documentation, fixed in `capture.sh` by touching the file, and kept as failure card f-reload; `cap07` was contaminated by reports still running from `cap06` (added sleep 12); the uutils `tail -3` form failed (now `tail -n 3`); browser runs sometimes showed a connect time of 0, so a run with a non-zero connect was kept.
- **Captures (5 Dec 2026, real, `/home/claude/p15/cap/cap01–cap08`):** one request through every hop by its ID (curl 95.0 ms: DNS 2.9, TCP 0.2, TLS 7.9; edge 84 ms, HAProxy 82, API 81.4, database parse 1.157 + bind 0.749 + execute 77.154 ms); the same request as packets (ClientHello 1,587 bytes, server flight 1,980, response 381 bytes about 101 ms later); cold and warm (TTL 294, MISS 17.8 ms against HIT 13.9 ms first byte, a reused connection opening 0 connections); scan 77.540 ms against index 0.099 ms (about 780×); one fault per hop (exit 6; exit 60; 502 in 14 ms; HAProxy 503; the API's JSON 503 then HAProxy's after 15 s; 504 at 5.0 s with the report finishing 3 s later); ten reports exhausting the pool (account 503 after 3.0 s, home page 25 ms); 200 requests p50 11, p90 14, p99 18, max 79 ms; the account page in headless Chrome for Testing 158.0.8127.88 (CSS at 26.2 ms, account API at 44.9 ms with 3.3 ms in the database, cached tariffs waiting 0.3 ms, DOMContentLoaded 57.5 ms). The browser capture was taken from the build host with the lab CA trusted, disclosed in its header. 59 markers, each matched by a table row.
- **Not executed:** RVW's production path (Front Door, Private Link, internal load balancer) and its 30 ms, 5 ms and 100 ms figures are assumptions, labelled as such in the budget; OpenTelemetry and Application Insights are described, not deployed; the Windows and browser developer-tools steps were not scripted beyond the headless run.
- **Project, executed in the build lab:** `project_run.sh` ran steps 2–10 from a clean lab: one request traced (75.7 ms total, 64.5 ms in the database), packets, cold and warm, the index (59.6 ms scan → 4.9 ms API database time), every fault (exit 6, exit 60, 502, 503, 503, 503, 504 at 5.0 s, all restored 200), pool exhaustion (503 after 3.0 s, home page 200), the browser page over 8443, teardown leaving bridge, host and none.
- **Figures (`/home/claude/p15/build/calc.py`):** budget 297 ms (180 ms, 61%, round trips), returning 207 ms, unindexed 3,244 ms; RVW scale 76 M rows → about 2.9–2.95 s; ten sequential calls 1 − 0.99¹⁰ = 9.6%, twenty 18.2%; six services at 99.9% → 99.4%, about 4.3 h a month against 43 min; logs 30 M requests × 5 hops × 300 bytes = 45 GB a month; utilities scenario 400 × 20 s ≈ 2.2 connection-hours, 8 of 20 connections left in a burst of 12; retail 2.1 s on a tail hit; queue wait at 80/90/95% = ×4/×9/×19. Two inconsistencies found in review were fixed: server work stated as 8 and as 12 ms (the budget's 12 ms is all edge and server work; the narration's 8 ms is the API's alone), and the utilities scenario's arithmetic.
- **Checks:** first-use sweep; marker cross-check per code block; headless Chrome at 1440 px and 390 px with no script errors, no horizontal scroll, every anchor resolving and no SVG text outside its viewBox.

## 2026-12-05 · P01-T15 question bank · `p01-t15-a-web-request-end-to-end-questions.html`

- **Built against:** the P01-T15 topic page of the same date.
- **137 questions:** Recall 90, Applied 31, Judgement 16, across 34 sections and failure cards; anchors and labels checked by script.
- **Applied numbers differ from the page's examples:** curl connect 0.004 / tls 0.019 / first byte 0.140 → 121 ms server side and 15 ms TLS; nested 120/115/112/100 ms → API added 12 ms; a dependent call on a 40 ms round trip; MISS 19 ms against HIT 12.5 ms; 60 ms scan on 3 M rows → about 0.9 s on 45 M; 54 → 0.12 ms = 450×; two pools of 5 → 10 exports; utilisation 75% → ×3, 60→80% → ×1.5→×4, 98% → ×49; LCP 2.9 s against 2.5 s; 504 at 8.0 s; 1 − 0.99⁵ ≈ 4.9%; 1 − 0.98¹⁰ ≈ 18%; mean of 99 × 10 ms and one 2 s ≈ 30 ms; budget 7 × 25 + 15 + 120 = 310 ms (56% round trips), returning saves 75 ms; five services at 99.9% ≈ 99.5%; four at 99.5% ≈ 14 h a month; 20 M requests × 4 hops × 250 bytes = 20 GB; pool of 25 less a burst of 10 = 15; checkout 0.8 − 0.07 + 1.4 ≈ 2.1 s.
- **Shuffle:** seeded (2026120515), answer positions A 35, B 34, C 34, D 34. After three passes (61, 18, then 7 flagged), no correct option is the longest by more than three characters.
- **Navigation:** next link points to `p02-t01-programs-languages-and-runtimes.html`, matching the topic page's footer.
- **Checks:** keyboard-only full run at 1440 px, 390 px and with storage blocked: all 137 answered, no script errors, no horizontal scroll, 34 distinct feedback links; alternating answers scored 69 / 137 as expected.

## 2026-12-05 · Register rows for P01-T14 and P01-T15

- **`volatile_facts.html`, P01-T14 (13 rows):** Products and specifications: Azure Front Door Standard and Premium prices; Azure Front Door caching behaviour; Azure Front Door origin security, probes and headers; Azure Front Door (classic) and CDN (classic) retirement; Load balancer health-check defaults; Load balancing algorithms, affinity and draining; Azure WAF managed rule sets; Azure DDoS Protection prices and scope; AWS WAF prices (new pricing model from 1 February 2027 noted). Lab and set-up tooling: Edge lab tools and behaviour. Law and standards: PCI DSS v4.0.1 requirement 6.4.2; NCSC: Denial of Service guidance; UK GDPR maximum fines. P01-T14 added to Used in for Lab Linux standard, Docker, the exchange rate, Azure network component prices, Azure internet egress price, Azure Load Balancer health probes, Docker routing between bridge networks, Azure networking components by layer, NCSC Cyber Assessment Framework and Python.
- **P01-T15 (5 rows, sources rechecked 5 Dec 2026):** Law and standards: Core Web Vitals thresholds (web.dev); W3C Trace Context (Level 1 Recommendation 6 February 2020, republished 23 November 2021; Level 2 a Candidate Recommendation Draft of 28 March 2024). Products and specifications: nginx SSL object reuse across reloads (`ssl_object_cache_inheritable`, 1.27.4, modification time and file index); Azure Monitor Application Insights and OpenTelemetry. Lab and set-up tooling: End-to-end lab tools and behaviour (PostgreSQL 18.6, psycopg 3.3.2, BIND 9.20.24, Chrome for Testing 158.0.8127.88 and the observed behaviours). P01-T15 added to Used in for Lab Linux standard, Docker, Python, NCSC Cyber Assessment Framework, UK GDPR maximum fines, HTTP standards, TLS and certificate standards, TLS lab tools and behaviour, DNS lab tools and BIND behaviour, the exchange rate, Azure Front Door caching behaviour and Load balancer health-check defaults.
- **Header:** 152 → 170 verified, 1 assumption, 11 to verify (182 rows); checked 5 Dec 2026. The project's copy was confirmed to be the 152-fact version this update was built on before it was replaced.
- **Open:** Front Door's default probe interval differs between Microsoft sources (row flagged); AWS WAF prices change on 1 February 2027; Application Insights' distro naming is in transition; the Certifications table still holds product and networking rows that belong elsewhere (open since P01-T11).
- **Next:** all 15 P01 topic pages and question banks are built. The phase's other S3 outputs (drill pack onwards) and the S16 cross-file check are still to do before P01 is declared done; P02-T01 follows them.

## 2026-12-05 · Independent review and corrections: P01-T06 to T15

- **Review:** pages and banks for P01-T06 to T15 checked by reviewers that did not build them. T13–T15 were reviewed by fresh agents; T06–T12 by forks of the build session, which are less independent. Every finding was checked against the page, the capture or the source before it was accepted.
- **Applied and uploaded (T13–T15):**
  - T13 page: openssl speed marker rows now match the capture (AES-256-GCM 13,873,496k, about 13.9 GB/s; RSA 2048 3,081 sign / 55,294 verify, 325 µs, about 4.5 MB; ECDSA P-256 47,961 sign / 14,313 verify, about 16× RSA's signing rate, verify about a quarter of RSA's); decision step says "about 16 times"; curl message quotes target IPv4 address '10.40.2.7'; mTLS renewals 12 partners at 60 days ≈ 73 a year; misconception RSA 4096 run labelled as a separate run; ICO and CloudFront glossed at first use; wildcard anti-pattern "at 30 minutes each". `calc.py` constants brought into line with the capture. Bank: Q12, Q20, Q21, Q23, Q44, Q148.
  - T14 page: option D relabelled (Front Door Premium + Application Gateway WAF v2 in place of the internal Load Balancer); "dominates" sentence replaced with the £190 delivery figure; ALB algorithms include weighted random; DDoS rapid response and cost protection are Network Protection only; Private Link service on the internal load balancer; deregistration delay wording; Zone 1 covers Europe and North America; OWASP expanded at first use; detection-window note; logs-cleared disclosure; AWS WAF from 1 Feb 2027 US$25.30 (£19.46); Docker header notes 29.10.1 current, not re-run. Bank: Q48, Q77, Q119 (£312.40 → £3,748.80).
  - T15 page: resumption saves no round trip in TLS 1.3; Log Analytics £2.196/GB after 5 GB free, about £88 a month, £1,054 a year; retail scenario 0.9 − 0.08 + 1.2 = 2.0 s; budget wording; AWS narration; psycopg_pool glossed; Docker note; Python 3.14.4. Bank unchanged.
- **Checks after the fixes:** answer positions T13 37/37/37/37, T14 35/35/35/34, T15 35/34/34/34; no correct option longest by more than 3 characters; no duplicate options; keyboard runs 74/148, 70/139, 69/137 with no errors; all three pages clean at 1440 and 390 px; Working-tier word counts 4,970, 5,668 and 4,320.
- **Verified but not yet applied (T06–T12):** the project tool returns these files only inline, so they could not be edited in the workspace in this session. Pending: T06 bank Q15 (two correct answers: option A → 10.8.102.0/22); T07 NCSC gloss; T08 TLS gloss moved to first use and 20 × 2 × 40.86 = 1,634 ms; T09 "10 bytes below the 1,360", Q103 rebuilt on a 10 s interval, getent gloss, Q66 numbers; T10 VPN NAT needs VpnGw2AZ or above (three places, +£183.74 a month), £4,013.87, -w 230; T11 internal load balancer cross-reference to P01-T14, zone pricing counted separately for public and private zones (page, Q117 and register), Q14 distractor, Q45/Q51 numbers, Q65 relabelled Recall (73 Recall, 26 Judgement); T12 "three were RVW's … two the partner's", Node.js keep-alive default version-dependent (page, Q133, register), Retry-After row, OpenAPI marker 6, ICO wording, CDN gloss, Q87 (30 days = 2,592,000 s), Q98 (2 then 6 s = 8 s), `api.py` comment.
- **Register updates pending:** T13 OpenSSL speed row; Node.js keep-alive; VPN NAT SKU; Azure DNS zone pricing wording; Log Analytics price (new row); AWS WAF 2027 figure; T15 Python 3.14.4; Docker note for T14 and T15; upstream versions in the T15 tools row.
- **Next:** apply the T06–T12 fixes and register updates, re-run the bank and page checks, then the P01 drill pack and the S16 cross-file check.

## 2026-12-05 · Corrections applied: P01-T06 to T12, and register update

- **Source:** the T06–T12 pages and banks attached by the learner; every fix listed as pending in the previous entry applied to copies, originals kept read-only.
- **Files changed (10):** T06 bank; T07 page; T08 page; T09 page and bank; T10 page; T11 page and bank; T12 page and bank. T06 page and the T07, T08 and T10 banks needed no change.
- T06 bank Q15 option A → 10.8.102.0/22, explanation updated.
- **T07 page:** NCSC expanded at first use.
- **T08 page:** TLS gloss moved to the 8883 sentence; 20 × 2 × 40.86 = 1,634 ms.
- **T09 page:** "10 bytes below the 1,360"; dig and getent glossed at the marker table. Bank: Q66 rebuilt (-s 1252 passes, -s 1253 fails → 1,280 bytes); Q103 rebuilt on a 10 s interval (tenth attempt at 90 s).
- **T10 page:** VPN Gateway NAT rules need VpnGw2AZ or above; bridge step resizes VpnGw1AZ to VpnGw2AZ, £183.74 a month more (£300.61 against £116.87); £4,013.87; -w 230.
- **T11 page:** internal load balancer → P01-T14; zone pricing counted separately for public and private zones. Bank: Q14 option C, Q45 (1,210 ms), Q51 host name, Q65 → Recall (hero 73 Recall / 26 Judgement), Q117 (40 public zones).
- **T12 page:** three RVW, one shared, two partner; Retry-After row; OpenAPI marker 6; ICO wording; Node.js keep-alive default version-dependent; CDN glossed; `api.py` log comment. Bank: Q87 (2,592,000 s), Q98 (2 then 6 s), Q133.
- **Checks after the fixes:** answer positions T06 24/23/23/23, T07 29×4, T08 29/28/28/28, T09 27×4, T10 29/29/28/28, T11 34/33/33/33, T12 34/34/34/33; no correct option longest by more than 3 characters except T06 Q63 and Q71, already flagged at the original build; no duplicate options; keyboard runs at 1440 px, 390 px and with storage blocked all clean; all seven pages clean at both widths; Working-tier word counts T07 4,404, T08 4,632, T10 5,786, T12 4,713 (T06 unchanged at 4,759; T09 and T11 changes a few words).
- **Register:** 170 → 172 verified, 11 → 10 to verify (183 rows). New row: Azure Monitor Log Analytics, £2.196/GB after 5 GB free (P01-T15). "Azure VPN Gateway NAT and peering rules" moved from Not yet web-verified to Products as "Azure VPN Gateway NAT rules" (VpnGw2AZ or above, +£183.74, Microsoft Learn, 5 Dec 2026). Updated: TLS lab speed figures; Node.js keep-alive (5,000 vs 65,000 ms by release, recheck); Azure DNS zone counting; AWS WAF 2027 example US$25.30 (£19.46); end-to-end lab Python 3.14.4 and upstream versions; Docker row notes P01-T14 and T15 captures on 29.9.3.
- **Reviewer independence:** the T06–T12 reviewers were forks of the build session; treat their sign-off as weaker than the fresh-agent review of T13–T15.
- **Uploaded:** register, T06 bank, T07 page. The other eight changed files (T08 page, T09 page and bank, T10 page, T11 page and bank, T12 page and bank) were handed to the learner for upload, because each project write of an existing doc returns the whole doc and would not fit in one session.
- **Next:** confirm the eight uploads, then the P01 drill pack and the S16 cross-file check.

## 2026-12-05 · Independent review of P01-T01 and P01-T02, and the P01 cross-file check (S16)

- **Reviewers:** fresh agents that had not built the pages, one each for P01-T01 and P01-T02, and one for the S16 cross-file check across all 30 P01 files and the register. Every finding was checked before it was applied: the two T01 errors against Microsoft Learn (disk types, updated 15 September 2026) and the AWS EC2 User Guide (T-series unlimited mode); the T02 scenario fault by decoding the bytes in Python.
- **P01-T01 page:** AWS T3/T3a/T4g launch in unlimited mode (bill, not slowdown), labelled against Azure B-series; AMD sizes with SMT off (AWS M7a/C7a/R7a, Azure Fasv6) named as exceptions, AWS CPU options settable after launch; many current sizes (Dsv5, Esv5, the page's own D4s_v5) have no temporary disk, v6 NVMe temp disks raw and encrypted by default; work-order database's move from D4s_v5 to E16-4s_v5 explained (25,600 IOPS, 600 MBps); "uncached", region, pay-as-you-go, Google Cloud, Ultra Disk, memory dump, snapshot, encryption at host, Docker flags, apt-get and fio options explained at first use; Fsv2 named for 2 GiB per vCPU; vmstat bi/bo are KiB/s; per-vendor licence counting; hierarchy figure "hours to a day" and a caption note on the last two rows; OS disk deletion default; Dsv5 disk bursting; one system name ("work-order system"); capture headers name the tool versions whose fields they match. Prose 4,628 → 4,946 words.
- **P01-T01 bank (45):** Q31 maximum 2,000 MB/s; Q06, Q11, Q23, Q24, Q39 rebuilt on new numbers (S8); Q32 names Dsv5/Esv5/Fsv2; Q04, Q08, Q16, Q20 terms aligned with the page; Q12, Q14, Q15, Q17, Q42, Q44 correct options shortened.
- **P01-T02 page:** RVW scenario now shows Zo�/Si�n (Windows-1252 bytes read as UTF-8; the page had shown the opposite direction's mojibake); key term and line-endings text no longer call LF the internet's convention; SSH, printf, >, |, &&, uutils/Rust/GNU, docker images, repository and delivery pipeline explained at first use; curl --limit-rate 6M = 6 MiB/s, averaged; RFC 8259's closed-ecosystem scope; FTP text mode converts to the receiver's convention. Prose 4,515 → 4,590 words.
- **P01-T02 bank (66 → 67):** Q13, Q17, Q19, Q59, Q64 rebuilt on new numbers; Q52 stem states the tool counts in binary; ten correct options shortened; new Recall question on .gitattributes eol=lf after Q47 (questions renumbered from Q48); hero 67 questions, Recall 31.
- **Correct option too long (S8), other banks:** T03 Q31 and Q64, T04 Q35, T05 Q65 (introduced by the 1 December review), T06 Q63 and Q71 shortened. No bank in P01 now has a correct option longest by more than 3 characters.
- **Cross-file check (S16):** every recurring price, limit, version and RVW fact agreed across pages and the register except the address plan. Applied:
  - T10 hub-and-spoke diagram now uses T06's spokes (meter data 10.40.16.0/22, billing 10.40.20.0/23, test 10.40.128.0/22); T11 Private Resolver inbound endpoint moved from 10.40.1.4 (inside the Bastion subnet) to 10.40.3.4 in 10.40.3.0/28 (page ×3, bank ×1); T06 project spoke 10.20.8.0/22 → 10.40.24.0/22 with its drill addresses; T13 lab described as inside the meter-data spoke and its gateway address 10.40.2.7 → 10.40.16.7 (page and bank); T08 and T09 labs say their ranges are stand-ins.
- **First use across the phase:** HTML (T12), jitter (T10, T12), delayed acknowledgements and head-of-line blocking (T15). Cross-references corrected: CDN → P01-T14 (T12, T13), Front Door → P01-T05 (T13). T10 lists P01-T09 as a prerequisite. T12's next-topic title given in full.
- **Repeated lessons:** T14's rate-limit scenario lesson and T15's reload card prevention rewritten so they no longer repeat T05's and T13's cards.
- **Register:** Premium SSD v2 maximum 2,000 MB/s; Azure vCore customisation generally available August 2026 (reviewer's source, recheck kept); exchange-rate Used in drops T07 and T15; CAF and VPN MTU rows add T10; Docker note covers T07–T15; lab tools row gives Python package and interpreter; two rows added to Not yet web-verified (NIS Regulations 2018 and the amending Bill; UK GDPR duties used on topic pages). Header 172 verified, 1 assumption, 12 to verify.
- **Checks after the fixes:** all 15 banks parse, hero pills match the JSON, answer positions spread (T02 now 17/17/17/16), no duplicate options, no over-long correct options; keyboard runs at 1440 px, 390 px and with storage blocked clean for every changed bank; every changed page and the register clean at 1440 and 390 px; cross-file links all resolve except P02-T01, not yet built.
- **Not applied, open:** T10's three scenarios, T12's "lab orders placed twice" scenario and T15's two scenarios each repeat a failure card or anti-pattern on the same page (S4) and need rewriting on new causes; six misconceptions (T01 ×2, T08, T09, T11, T14) restate a card on the same page; "text as in force" dates on UK GDPR citations (T01, T02) not added; procps-ng upstream version (reviewer reports 4.0.7) and the Welsh toolkit's must/should priority not confirmed; the AWS WAF 2027 fee figures in the register not re-checked.
- **Next:** the scenario rewrites above, then the P01 drill pack.

## 2026-12-05 · Repeated scenarios and misconceptions replaced (P01-T01, T08–T12, T14, T15)

- **Decision (learner):** replace the six scenarios and seven misconceptions that repeated a card, anti-pattern or another topic's lesson, keeping each scenario's sector; T15's "99.9%" misconception included.
- **Scenarios (new cause, same sector):**
  - T10 Utilities: "The circuit that was never more than a third full": a 54 GB 07:00 upload needing 720 Mbps on a 500 Mbps circuit, hidden by hourly averages (120 + 35 Mbps = 31%; 864 s at full rate).
  - T10 Retail: "The faster circuit that changed nothing": 1 → 10 Gbps circuit (+£2,260.09 a month) left replication at 2.1 h because the ErGw1AZ gateway carries about 1,000 Mbps; ErGw2AZ (+£150.82) gave 1.05 h.
  - T10 Public sector: "The recovery region the circuit could not reach": ExpressRoute Local at London (saving £3,431.31 a month) cannot reach a UK West recovery region; 3 TB over a 650 Mbps VPN = 10.3 h against a 4 h RTO.
  - T12 Health: "The bookings that only browsers could not make": a new custom header missing from the gateway's CORS allowed-headers list; preflight refused, about 2,300 bookings failed in 26 hours; test tools never preflight.
  - T15 Utilities: "The cookie banner that slowed every page": a render-blocking third-party script, 3 × 70 + 700 = 910 ms, LCP p75 2.2 → 3.1 s; fixed with defer.
  - T15 Health: "The clinic list that slowed at 90% busy": queueing, ρ ÷ (1 − ρ): 75 ms at 60% to 300 ms at 90%, 65 ms at 54% after adding servers.
- **Misconceptions (new beliefs):** T01 "Turning on SMT doubles a server's capacity" and "A disk's MB/s rating tells you how fast a database will run on it"; T08 "When a program closes a connection, the connection is gone at once" (TIME_WAIT, 60 s); T09 "A connection to an address that does not answer fails within a few seconds" (135 s); T11 "DNSSEC encrypts DNS"; T14 "A purge removes old content from every edge at once"; T15 "TLS 1.3's zero round-trip mode can be switched on for every request" (replay).
- **Teaching added where a new item relied on it:** T10 gateway ratings in the price table (1,000 / 2,000 / 10,000 Mbps); T15 render-blocking scripts, async and defer, in "What the browser does"; first-use glosses for head-end, RTO, correlation ID and real-user page-load monitoring.
- **Banks:** T10 Q110–Q112, T12 Q131, T15 Q132 and Q134 rewritten for the new scenarios (answer positions kept); one new Recall question per new misconception (T01 Q46–Q47, T08 Q114, T09 Q109, T11 Q134, T14 Q140, T15 Q138). Counts: T01 47, T08 114, T09 109, T11 134, T14 140, T15 138; hero pills updated.
- **Review:** a fresh reviewer checked the first drafts for distinctness, accuracy and bank soundness and found 2 errors and 9 other issues: the first T15 misconception (retries) repeated T09's anti-pattern; the first CORS mechanism contradicted the page (the calls were already preflighted); the first T15 health scenario repeated T08's new-connection-per-call anti-pattern; the cookie-banner first reading repeated an anti-pattern and render-blocking was not yet taught; the first T09 belief (nc) repeated a T05 card; the T14 purge advice contradicted T12's card; plus first-use gaps and wording. All applied. Sources checked: Microsoft Learn ExpressRoute FAQ (Local reach, updated 31 March 2026) and ExpressRoute virtual network gateways (ratings, updated 5 September 2026); MDN CORS.
- **Register:** ExpressRoute rows record Local's reach and the gateway ratings.
- **Checks:** all 15 banks parse, pills match, answer positions spread, no duplicate or over-long correct options; keyboard runs clean for every changed bank at 1440 px, 390 px and with storage blocked; all changed pages and the register clean at both widths; prose T10 5,786, T12 4,713, T15 4,365.
- **Open:** none from the S16 cross-file check except the unconfirmed items in the previous entry (procps-ng upstream version, Welsh toolkit priority, AWS WAF 2027 fees). Next: the P01 drill pack.

## 2026-12-06 · P01 drill pack · `p01-drills.html`

- **Delivery:** at the learner's request, built in the build session and sent directly; not written to the project. Paste this entry into `build_log.md` when the file is uploaded.
- **Built against:** the fifteen P01 topic pages and the build-log record of their figures (5 Dec 2026); syllabus S8 (phase drill pack), S14, S15.
- **Contents:** 110 questions in six timed sets: Subnet arithmetic 20 (15 min), Units and transfer times 20 (15 min), Which layer? rapid-fire 20 (10 min), Reading HTTP, TLS and DNS failure output 18 (15 min), Selection drills 12 (15 min, every option carries a "why it fits / why not" line), Mixed rapid-fire 20 (10 min: 12 new questions on T01, T03, T04, T08, T10–T15 plus 8 drawn from the subnet, units and output sets, seed 7). A seventh set, Missed last time, holds every question missed or left unanswered in any set; it is stored in `localStorage` under `sa-missed` as `{"p01":[ids]}` (hits under `sa-missed-hits`), and a question leaves after two correct answers. Best scores under `sa-drills-p01`, with an in-memory fallback when storage is blocked.
- **Generated in code (`gen_calc.py`, seed 20261206):** every subnet answer computed with Python `ipaddress` (network and broadcast addresses for 10.40.33.77/27, 172.20.141.9/20, 192.168.7.200/29, 10.12.90.130/23, 10.40.18.70/26, 172.30.200.5/21, 10.8.3.250/30; Azure usable counts for /27, /25, /23; smallest prefix for 25, 60 and 250 instances; alignment, splitting, overlap, summary, mask, RFC 1918 and AWS/Google Cloud reserved counts, each asserted). Units set: 500 GB at 100 Mbps = 11.1 h; 20 GiB at 50 Mbps = 57 min; 30 TiB at 400 Mbps = 7.6 days; 200 Mbps = 25 MB/s; 12,500 Mbps ≈ 1.56 GB/s; 1 TB ≈ 931 GiB; Base64 of 3,000,000 bytes = 4,000,000; 6,550,355 bytes/s ≈ 52.4 Mbps; 1,500 km ≈ 15 ms round trip; 64 KiB at 40 ms ≈ 13.1 Mbps; 500 Mbps × 30 ms ≈ 1.88 MB; 20 calls × 3 round trips × 35 ms = 2,100 ms; 5 s × 3 = 15 s detection; ρ = 0.9 → 9 service times; 0.999⁴ ≈ 99.6%; TTL 3,600 → lower an hour ahead; NAT Gateway £0.0343 × 730 = £25.04 (Azure Retail Prices, UK South, Dec 2026, illustrative); 1,000/s × 65 s = 65,000 SNAT ports; path MTU 1,372 + 28 = 1,400; MSS 1,360. Values differ from the topic pages' worked examples and banks.
- **Hand-written sets:** layer set answers spread 5/5/5/5 across layers 2, 3, 4 and 7 with options in fixed layer order; output-reading stems use curl 8, OpenSSL 3.5 and dig output in the formats captured on P01-T09, T11–T13 and T15 (illustrative, not re-captured).
- **Checks:** four distinct options per question; answer positions spread (S, U 5/5/5/5; O 5/5/4/4; D 3/3/3/3; mixed 6/5/5/4); after rewriting 49 option texts, no correct option is longer than the longest distractor by more than 3 characters. Every topic link uses an anchor present on its page (section anchors from template v1.3-SA; T06 `c-arith`, `c-cidr`, `c-cloud`, `c-special`, `c-plan`, `f-misaligned`; T15 `c-fail`, `c-queue`, `c-tail`). Headless Chrome 1440 px, 390 px and with storage blocked: every set run through by keyboard (1–4, Enter), alternating right and wrong answers scored half of each set as keyed, no script errors, no horizontal scroll; the timer was run out on the layer set (10:00, 19 unanswered counted as missed); the Missed set populated (55) and the theme toggle worked.
- **Not executed:** the output snippets were written in the captured tools' formats, not re-run for this pack.
- **Open:** P01-T15's question bank script still has `PAGE='p01-t13-…'` and `KEY='sa-qb-p01-t13'`, so its feedback links open the T13 page and its best scores share T13's key; check T14's bank for the same copy error. Sibling links in the top bar point at P01 outputs not yet built (runs 2–11).

## 2026-12-06 · P01 decision cheat sheet · `p01-cheat-sheet.html`

- **Delivery:** built in the build session and sent directly; not written to the project.
- **Built against:** the fifteen P01 topic pages as recorded in the build log (5 Dec 2026); syllabus S13.
- **Contents:** for each topic P01-T01 to T15, the idea to carry and its decision rules in "if … then …" form (94 rules, 5–7 per topic), each linked to its topic section; 12 selection tables (storage measures, units, VM against container, components by layer, prefix sizes with Azure usable counts, transport compared, connectivity options, DNS record types, HTTP status classes, the four TLS failures with curl and OpenSSL codes, edge components). Phase sections: 21 numbers to know with units, and 10 provider differences (Azure, AWS, Google Cloud) that change a design.
- **Self-testing:** a search box that filters every rule, number and provider row and hides topics with no match; a sticky contents bar of topics that highlights the current one; a Hide answers button per topic and for the numbers (a button with `aria-expanded` and `aria-controls`) that covers the "then" column; each covered cell is revealed by click, Enter or Space. Printing shows every answer and every row.
- **Checks:** every in-page anchor resolves; topic links use section anchors from template v1.3-SA, plus T06 `c-plan` and `f-misaligned` and T15 `c-queue`. Figures match the build log: SNAT about 64,512 ports per address, TIME_WAIT 60 s, Linux connect timeout about 135 s, MSS = MTU − 40, path MTU = payload + 28, queue wait ρ ÷ (1 − ρ), Core Web Vitals thresholds, Azure/AWS 5 and Google Cloud 4 reserved addresses. Headless Chrome at 1440 px and 390 px: no script errors, no horizontal scroll; all 16 hide toggles worked by keyboard, a covered cell revealed by Enter, and a search for "TTL" left 23 rows in three topics.
- **Not verified on the pages themselves:** finer sub-section anchors on topics other than T06 and T15 were not read, so those links point to the section level (for example `#fails`).
- **Open:** Google Cloud entries come from general knowledge, not from a P01 page (P01 teaches Google Cloud only by comparison); recheck at the quarterly review. The T15 question bank defect from the drill-pack entry is still open.

## 2026-12-06 · P01 pattern and service reference · `p01-reference.html`

- **Delivery:** built in the build session and sent directly; not written to the project.
- **Built against:** `volatile_facts.html` (172 verified rows, checked 5 Dec 2026; read from the project, not changed), the build log's figures for P01-T01 to T15, and syllabus S13.
- **Contents:** 93 entries across all fifteen topics: services and tiers (D4s_v5, constrained-vCPU sizes, Premium SSD v2, Container Apps, Load Balancer, Application Gateway, Front Door, Azure Firewall, NAT Gateway, VPN Gateway, ExpressRoute, Azure DNS, Private DNS, DNS Private Resolver, Route 53, Key Vault, ACM and Private CA, DDoS Protection, WAF), settings and limits (reserved addresses, dedicated subnets, UDRs, NSG priorities, idle timeouts, MTU and MSS, TTLs and negative caching, health checks, draining, Docker pools), protocols (TCP, UDP, QUIC, BGP, DNS record types, HTTP methods, TLS 1.3, X.509, Trace Context), status codes (HTTP classes, 502, 504, the 4xx set, redirects, NXDOMAIN, SERVFAIL, REFUSED) and error strings (exit codes, "connection refused", "timed out", "no route", OpenSSL verify codes, curl exit codes). Each entry: what it is, when to reach for it, cost or limit with date, a gotcha, and the topic link.
- **Views:** by topic (15 groups) and by design question (27 questions, e.g. "Which connectivity option for 300 Mbps to Azure with fast failover?", "Who wrote this error?"); every entry appears under at least one question. A search box filters the current view; the contents bar switches with the view.
- **Checks:** every figure taken from the register or the build log and cross-checked against the cheat sheet and drill pack (NAT Gateway £0.0343/h, 64,512 ports per IP, VpnGw1AZ £116.87, ExpressRoute 500 Mbps £221.13 and Local 1 Gbps £915.02, Front Door bases £26.69/£251.63, DNS Private Resolver endpoint £137.25, Core Web Vitals, queue figures). Topic links use template section anchors plus T06 `c-arith`, `c-special`, `c-cloud`, `c-plan`, `c-ipv6` and T15 `c-steps`, `c-trace`, `c-browser`, `c-tail`, `c-queue`, `f-pool` (taken from page or bank anchors). Headless Chrome at 1440 px and 390 px: no script errors, no horizontal scroll in either view; view switch works by keyboard; a search for "504" found 2 entries by topic and 3 in the question view; every contents-bar link resolves.
- **Size:** 168 KB, about twice the other aids, because the question view repeats entries; relevant to the 2 MB project cap when uploaded.
- **Open:** Front Door's default probe interval differs between Microsoft sources (register row flagged); the Node.js keep-alive default differs by release; AWS WAF prices change on 1 February 2027. The T15 question bank defect is still open.

## 2026-12-06 · P01 guided labs · `p01-labs.html`

- **Delivery:** built in the build session and sent directly; not written to the project.
- **Contents:** a lab image (Lab 0) and five labs, each with objective, topic IDs, needs and cost, numbered steps with every command and every file in full, a check after each significant step, a troubleshooting table and a teardown ending in a nothing-left check. (1) Two VMs under load, local hypervisor or Azure (T01, T03, T04). (2) Subnetting RVW's hub and a customer-portal spoke by hand, checked with ipcalc and P01-T06's `plan_check.py` (T06, T07, T11). (3) An authoritative BIND server and a resolver for `ribblevalewater.example`, with dig, TTL countdown, NXDOMAIN caching, a reload and a cache flush (T11, T09, T05). (4) A private CA (EC P-384 root, P-256 issuing CA with `pathlen:0`, 90-day server certificate with two SAN names), nginx TLS, then an expired certificate and a name mismatch (T13, T12, T09). (5) One request end to end through lab 3's resolver, lab 4's edge and a Python API, with curl -v, curl -w, tcpdump, joined logs, a refused (502) and a silent (504) upstream, and a browser waterfall (T15, T08, T12, T14). 48 code blocks.
- **Address plan in lab 2:** consistent with the topic pages: hub 10.40.0.0/22 with AzureFirewallSubnet 10.40.0.0/26 (firewall 10.40.0.4, as P01-T07's UDRs), GatewaySubnet 10.40.0.64/26, AzureBastionSubnet 10.40.1.0/26, shared services 10.40.2.0/24, resolver inbound 10.40.3.0/28 (10.40.3.4, as P01-T11) and outbound 10.40.3.16/28; spokes meter-data 10.40.16.0/22, billing 10.40.20.0/23, leakage 10.40.24.0/22 (P01-T06), new portal spoke 10.40.28.0/22 largest first (web 10.40.28.0/23, Application Gateway 10.40.30.0/24, endpoints 10.40.31.0/26). Lab containers use 10.40.16.0/24 as a stand-in for the meter-data spoke, as P01-T13 and T15 do.
- **Executed (6 Dec 2026, Docker Engine 29.9.3, build sandbox):** `p01lab` = `ubuntu:26.04` (26.04.1, digest `sha256:a8417def3fc3…`) after `apt-get upgrade`, built from the Dockerfile's packages in a container with the sandbox's apt sources switched to HTTPS through its proxy, then committed (sandbox detail; `docker build` itself not run). Versions: BIND 9.20.24, OpenSSL 3.5.5, nginx 1.28.3, curl 8.18.0, tcpdump 4.99.6, ipcalc 0.51, Python 3.14.4, stress-ng 0.20.01, fio 3.41, procps 4.0.4, sysstat 12.7.7. Labs 2–5 ran end to end and every output shown is a capture: plan_check 0 problems (exit 0) and 2 on the broken copy (exit 1), 4,608 of 32,768 addresses used, 10.40.64.0/18 free; dig `flags: qr aa`, TTL 60 → 40 after 20 s, NXDOMAIN with SOA 294 s left, authoritative `.21` while the resolver held `.20` until `rndc flushname`; TLS 1.3 / TLS_AES_256_GCM_SHA384 / X25519MLKEM768, verify codes 0, 20, 10 and 62; curl -w DNS 0.9 ms, TCP 1.0 ms, TLS 4.4 ms, first byte 55.4 ms against the API's 50.1 ms; 1,590-byte ClientHello; 502 in 4 ms, 504 at 3.008 s. The teardown commands were run and left only `bridge`, `host` and `none`.
- **Lab defects found while building, fixed before the captures used:** the committed image carried the sandbox's `HTTPS_PROXY`, so curl went to 127.0.0.1 (re-committed with it empty, labs re-run); the API's echoed `X-Request-ID` duplicated the edge's (`proxy_hide_header` added); a stopped upstream took nginx's 60 s default connect timeout (`proxy_connect_timeout 3s`); the first portal spoke draft was not largest first (re-placed).
- **Finding for the curriculum:** BIND served an edited zone after `rndc reload` without a serial change (the lab says so: the serial matters to secondaries). curl 8.18.0 words certificate failures as `SSL certificate OpenSSL verify result: certificate has expired (10)` and an IP mismatch as `matches target ipv4 address`, not the older `SSL certificate problem:` form.
- **Corrections made in this run to earlier outputs (re-sent):** `p01-drills.html` O04, O05 and O06 output lines changed to the curl 8.18.0 wording above (answers, options and positions unchanged; keyboard runs still score half as keyed); `p01-cheat-sheet.html` TLS failure table's curl column changed the same way. If P01-T09, T13 or T15 pages quote the older `SSL certificate problem:` form, check them at the cross-file check (run 11).
- **Not executed:** lab 1's VM creation, memory step, Windows and Azure steps (the Linux CPU and disk commands ran in a container and are shown as reference; the container's memory limit did not trigger the OOM killer on this cgroup v1 host, so no memory capture); lab 3's optional `dig +trace` (no internet DNS in the sandbox); lab 5's browser step. Azure costs from the register: D2s_v5 Linux £0.0846/h, Windows £0.1548/h, public IP £0.0038/h, illustrative; disk cost stated as pence without a figure (no register row): add a managed-disk price row at the quarterly review.
- **Checks:** scripts syntax-checked with `bash -n` (shellcheck not installed); headless Chrome at 1440 px and 390 px: no script errors, no horizontal scroll, every in-page anchor resolves.

## 2026-12-06 · P01 unguided tickets and key · `p01-tickets.html`, `p01-tickets-key.html`

- **Delivery:** built in the build session (started early at the learner's request) and sent directly; not written to the project.
- **Tickets page:** a shared context pack (people, sites, applications, networks, clouds, public web estate) and the inherited address register from P01-T06's worked example (`10.0.0.0/12` on-premises, OT DMZ `192.168.50.0/24`, two AWS accounts on `172.31.0.0/16`, `azure-uksouth 10.40.0.0/16`, the `10.8.0.0/16` analytics VNet, the supplier's `10.40.64.0/20`), plus facts already on the topic pages: hub firewall `10.40.0.4` (T07), resolver inbound `10.40.3.4` (T11), spokes 10.40.16.0/22, 10.40.20.0/23, 10.40.24.0/22, 10.40.128.0/22 (T06, S16 cross-file check), scheduling database `172.19.40.12` (T06 Docker card), ExpressRoute 500 Mbps with VPN backup (T10 option B), the public names apex, www, account, status, campaign (T11), DigiCert (T11 CAA). New context facts introduced here, to be kept consistent in later phases: outstations report over a mobile operator's private network from `100.64.0.0/20`; a remote-access VPN for staff; three field contractors; UK West planned as the recovery region. Tickets RVW-101, RVW-102 and RVW-103 give context, requirements, acceptance criteria and deliverable only (S6).
- **Key:** for each ticket a reference answer, a checklist mapped to each acceptance criterion, common pitfalls, a 0–2 rubric (pass at 6 of 8 with no zero) and a flaw-catalogue review note. RVW-101: an inline SVG context diagram (inspected in a screenshot; three label and line faults fixed) and one page of notes with six open questions. RVW-102: top-level plan (on-premises `10.0.0.0/12`; Azure UK South `10.40.0.0/16`, UK West `10.41.0.0/16` mirrored, future `10.42.0.0/15`, so Azure summarises as `10.40.0.0/14`; AWS `10.44.0.0/16` with new VPCs `10.44.0.0/20` and `10.44.16.0/20`; supplier translated to `10.45.0.0/20` on a VpnGw2AZ gateway, +£183.74 a month; remote VPN `10.46.0.0/20`; container hosts `10.47.0.0/16` via `default-address-pools`), a 25-row register checked by P01-T06's `plan_check.py` (0 problems, exit 0, Python 3.13 in the build sandbox), a separate check that no top-level block overlaps `172.31.0.0/16`, `100.64.0.0/20`, `172.17.0.0/16` or `192.168.0.0/23` and that only UK South overlaps the supplier's range (removed by translation), headroom computed in code (UK South prod 85.9%, 27 free /22s; non-prod 96.9%; UK West prod 90.6%; AWS 87.5%), decisions for each inherited problem and one example ADR. RVW-103: a 21-line edge description following P01-T14's approved option A and P01-T11's DNS design, with a detection column; alternatives B and C judged acceptable, D not without reason; cost about £489 a month (T14 figures, Dec 2026, illustrative).
- **Checks:** facts cross-checked by project search against P01-T07, T11 and T14 (firewall address, edge design record, option costs); Load Balancer probe wording corrected to the register (an HTTP probe marks a server down on its first non-200 answer). Headless Chrome at 1440 px and 390 px for both files: no script errors, no horizontal scroll, every anchor resolves, no SVG text outside its box.
- **Open:** links to `p01-capstone.html` and `p01-interrogations.html` resolve once those are built (runs 7 and 11).

## 2026-12-06 · P01 broken artefact critique and key · `p01-critiques.html`, `p01-critiques-key.html`

- **Delivery:** built in the build session (started early at the learner's request) and sent directly; not written to the project.
- **Artefact:** "How a web request works: the customer portal", presented as an AI-generated draft for RVW's support knowledge base: 12 numbered paragraphs and a small path diagram, seeded with exactly six flaws (S10, Phase 01 brief): inverted diagnostic signals §3 (refused/timed out swapped) and §11 (502/504 swapped); wrong mechanisms §5 (TLS 1.3 "two round trips") and §9 (TTL "tells the authoritative server how long to keep the record"; lowering it at the moment of change); unit errors §6 (2.4 MB at 20 Mbps = 0.12 s; correct 0.96 s) and §8 (5,900 km ÷ 200 = 30 ms called a round trip; correct about 59 ms, Azure measures about 78 ms UK South–East US). The other statements (caches and resolver, TCP reuse, SNI in clear, signature and SAN checks, Front Door's separate connection and client-address header, private/no-store, ETag and a body-less 304, gateway-written error pages, request IDs, ICMP) were each checked against the topic pages and the register so they can be scored as false alarms.
- **Page:** instructions, a 25-minute timer (start, pause, reset; a five-minute warning; stops at 0:00), the artefact, a findings sheet and a scoring table (found, fix, severity, false alarms; out of 18).
- **Key:** each flaw with paragraph, catalogue type, severity (three critical, three major), why it matters, the fix and the topic link; the arithmetic recomputed in Python (0.96 s; 29.5 and 59.0 ms); the correct paragraphs listed. **Phase 01 critique threshold set here** (the syllabus gives none): at least 5 of 6 found, all three criticals found with correct fixes, at most one false alarm, at least 13 of 18, within 25 minutes. The exit verification uses the same threshold.
- **Checks:** headless Chrome at 1440 px and 390 px for both files: no script errors, no horizontal scroll, every anchor resolves; the timer was run with a virtual clock to the five-minute warning (4:59) and to the end (0:00, "Time is up").
- **Open:** the Phase 01 threshold should be added to the syllabus's Phase 01 block at the next syllabus edit, so the exit verification and this key cite one source.

## 2026-12-06 · P01 scenario interrogations and key · `p01-interrogations.html`, `p01-interrogations-key.html`

- **Delivery:** built in the build session (started early at the learner's request) and sent directly; not written to the project.
- **Contents (S9):** two interrogations defending RVW-103: A, a senior network engineer (why this load balancer, TLS termination and connections, probe volume and detection, timeout chain, Front Door against Application Gateway alone, a UK South outage, a TTL cut-over that went wrong, Private Link's worth); B, an information security officer (where traffic is decrypted and UK residency, certificate expiry, CAA if the CA changes, what the WAF misses, the 14-day detection period, origin bypass, per-address rate limits behind shared addresses, IP addresses in logs under UK GDPR). Eight questions each, tagged clarify, challenge or pressure; the design under question is the learner's own RVW-103, with the RVW-103 reference from the tickets key as fallback.
- **Mechanics:** questions are revealed one at a time by a button (`aria-controls`, `aria-expanded`), each starting a two-minute countdown with a stop button; the ladder cannot be read ahead; partner mode (`aria-pressed`) shows all sixteen for a study partner, and printing shows all. A self-scoring sheet per ladder: accuracy, trade-off reasoning, composure, concision, design changed when it should (0–2 each; pass 7 of 10 with no zero).
- **Key:** for every question, the points a strong answer covers, common weak answers, and where "I don't know yet; here is how I'll find out" is right (five questions: number of probing edge locations, the portal's RTO, edge termination outside the UK, future CAs, the shared-address distribution, the log retention period). It names three questions where the fallback design should change: no second origin for a UK South outage; per-address limits behind shared addresses; edge termination outside the UK not yet agreed with the DPO.
- **Checks:** figures and behaviours checked against the topic pages and the register (Front Door probes about two a minute per edge, Azure HTTP probe down on first non-200, Front Door 45-day rotation with the CNAME condition, options A £489.39 and C £484.69, internal Load Balancer £13.94, DigiCert root move before 15 April 2026, Log Analytics £2.196/GB). One weak-answer line in the first draft asserted a Front Door retry behaviour the curriculum does not document; it was replaced. Headless Chrome at 1440 px and 390 px: no script errors, no horizontal scroll, anchors resolve; nothing visible before the first reveal, eight reveals by keyboard ended the ladder ("Ladder complete"), the timer read 1:30 after 30 s on a virtual clock, partner mode showed all 16.
- **Open:** from P07 the syllabus requires at least one interrogation on the learner's own capstone work; this one already defends the learner's RVW-103.

## 2026-12-06 · P01 whiteboard warm-up and key · `p01-whiteboards.html`, `p01-whiteboards-key.html`

- **Built:** 15-minute warm-up "From address to page": Head of Digital prompt with deliberate ambiguity (first or returning visit, which page, network, hosting, sign-in, target, failure points); seven questions revealed only on request with a running count (asking none is scored); timer with four phases (clarify 0–3, sketch 3–8, deepen 8–12, summarise 12–15); injected change at 10:00 (expired certificate on www); six-line rubric out of 12, pass 9 with no zero.
- **Key:** inline SVG sequence over seven lifelines, 13 numbered steps; budget table matching P01-T15 (6 × 30 ms = 180 ms, 61% of 297 ms; returning 207 ms); seven-hop failure map; injected-change answer (TLS at the edge, nothing reaches WAF or origin, served-certificate expiry probe, Front Door managed-cert CNAME condition); three acceptable alternatives and four unacceptable ones; per-line scoring guidance.
- **Checks:** figures recomputed in code (180, 0.606, 207). Playwright at 1440 and 390 px: no page errors, no horizontal scroll, all in-page anchors resolve. Timer on a virtual clock: inject hidden at 9:59 (phase "Deepen"), shown at 10:01, "Time is up" at 0:00; ask counter counts each question once.
- **Corrections during the run:** removed an untrue "first draft" sentence from the key's review note; replaced an unverified T15 anchor (#ex-budget) with the template's Section 04 anchor (#examples).

## 2026-12-06 · P01 break-fix pack, key and scripts · `p01-breakfix.html`, `p01-breakfix-key.html`, `p01-breakfix-scripts.zip`

- **Built:** a five-container lab (depot client 10.4.20.10; firewall bf-fw 10.4.20.254 / 10.40.16.254; ns1 10.40.16.53; portal edge 10.40.16.10; account API 10.40.16.20:8080) on routed Docker networks (`gateway_mode_ipv4=nat-unprotected`, masquerade off, default routes removed). Six scenarios with break and reset scripts: BF1 missing return route, BF2 rule R20 changed to DROP, BF3 portal A record → decommissioned 10.40.16.12 (serial bumped), BF4 certificate expired yesterday (same key and names), BF5 depot-side MTU 1280 with the hardening rule dropping ICMP unreachables, BF6 API process stopped (502). Randomiser `break-random.sh` (exclusions; base64 record in `.state/choice`; refuses a second fault), `reveal.sh`, `reset-all.sh`, `check.sh` (three journeys, OK/FAIL only), `up.sh`, `down.sh`.
- **Pack:** setup, estate inventory with topology SVG and firewall rule register, six symptom cards (no hints in the text; two contain a character's deliberate wrong reasoning, "ping works so it isn't the network") with time boxes 15–30 min and three-rung hint ladders, a Mystery card, a fault-note template and scoring out of 10 (−1 per hint).
- **Key:** per scenario cause, captured evidence, discriminating check, tested fix and prevention; a five-row matrix separating the four timeouts.
- **Executed (6 Dec 2026, Docker Engine 29.9.3):** image `p01lab:bf` = `p01lab` plus iptables 1.8.11 (nf_tables). Every break run twice then check (3/3 journeys fail for BF1–BF5, 1/3 for BF6); every reset run twice then check (all OK); reset on a clean lab exits 0. Randomiser, exclusion and reveal tested. Zip extracted to an empty folder and run there (up, BF3, check, reset, down). Alternative BF5 fixes tested on a fresh lab: allowing ICMP fragmentation-needed, and TCP MSS clamping alone. All evidence in the key is captured output.
- **Findings recorded:** nginx 1.28.3 kept serving the old certificate after `nginx -s reload` when the file had been overwritten in place in the same second (same inode, same modification time); a changed mtime or a new file renamed into place fixed it. The BF4 scripts write a new file and rename it. curl 8.18 `-v` under the MTU fault shows "Client hello" sent and no "Connected" line; `time_connect` reads 0 because the connection never completes TLS. The first `up.sh` used the invalid prefix 10.4.0.0/12 for on-premises (fixed to 10.0.0.0/12, matching RVW's on-premises range) and plain bridge networks, which did not forward between bridges (fixed with the routed-network options above).
- **Corrections during the run:** key evidence first showed `--max-time 10` against a 6-second capture (command corrected); review note said no lines were removed although some were (reworded); BF6 fix uses `nohup` so the API survives the shell closing; matrix heading said three timeouts, there are four.
- **Not executed:** a learner's interactive session; Windows or macOS hosts (scripts need Linux with bash, base64 and shuf).

## 2026-12-06 · P01 exit verification and key · `p01-exit.html`, `p01-exit-key.html`

- **Built:** 90-minute pass/fail exit test in four timed parts matching the four exit criteria: A explain a web request without notes (15 min: a first-visit narration with failure points, three short mechanism questions); B subnet a range without tools (15 min: UK West leakage DR spoke 10.41.24.0/22 for 180 VMs, 60 database instances, 40 endpoints, Azure's 5 reserved, at least 25% free, plus four quick questions); C diagnose and fix two lab faults from different layers in the break-fix lab (35 min; fault 2 chosen by `break-random.sh` with the first fault's layer group excluded: network path bf1/bf2/bf5, name resolution bf3, TLS bf4, application bf6); D critique a fresh artefact, a draft edge design note with six seeded flaws (25 min). Sticky 90-minute timer showing the current part; result table quoting the syllabus pass rule.
- **Key:** Part A 12-step model answer with a failure point per step, A2 model answers and ten mechanical errors that fail the part; Part B plan and answers computed with Python `ipaddress` (analytics 10.41.24.0/24, database 10.41.25.0/25, endpoints 10.41.25.128/26; free 10.41.25.192/26 and 10.41.26.0/23, 576 of 1,024 = 56%; 32 /27s; first 10.41.25.132, last 10.41.25.190, 59 usable; 10.41.24.0/21 overlaps ukw-portal-dr 10.41.28.0/22); Part C accepted and insufficient cause statements per scenario; Part D flaws (critical §3 TTL raised before a change, §6 managed-certificate renewal independent of the CNAME with no monitoring, §8 WAF modes inverted; major §4 TTL 3,600 as 3.6 minutes, §9 Standard Load Balancer ending TLS and routing paths, §11 /22 as 4,096 addresses), correct paragraphs, and the threshold carried over from the critique key; retake variants for A and B (B's answer computed and asserted), Part C by the randomiser, Part D by a reviewer.
- **Checks:** build-time assertions that both Part B ranges are free in the RVW-102 key plan, plans have no overlaps and keep 25% free, and the quick answers hold. Playwright at 1440 and 390 px: no page errors, no horizontal scroll, all in-page anchors resolve. Timer on a virtual clock changes part at 75:00, 60:00 and 25:00 remaining and stops at 0:00.
- **Not executed:** a timed sitting of the test.

## 2026-12-06 · P01 capstone · `p01-capstone.html`

- **Built:** the capstone page: repository layout (text formats only), set-up commands (private remote via `gh repo create`, folders, `.gitignore`, `tools/plan_check.py`, `tools/verify.sh`), one branch and pull request per ticket with ticket-numbered commits, tag `p01-complete`, and an eight-line acceptance checklist.
- **Executed:** the whole sequence as a dry run in a local repository with Git 2.43 (no remote, so the `gh` and `push` steps were not run): verify.sh listed the missing tickets part-way and ended "Ready to commit." with plan_check "25 entries checked, 0 problem(s)" on the RVW-102 key plan; the log shown on the page is that run's output. Playwright at 1440 and 390 px: no page errors, no horizontal scroll, all in-page anchors resolve.
- **Correction during the run:** verify.sh printed a Python traceback when plan.csv was not there yet; it now skips plan_check until the file exists.
- **Still to do:** the cross-file check across all P01 outputs, and the corrected PAGE/KEY in the T15 (and possibly T14) question bank.

## 2026-12-06 · Correction: P01-T14 and P01-T15 question-bank links · `fix_qbank_links.py`

- **Confirmed** by reading both project files: `p01-t14-…-questions.html` and `p01-t15-…-questions.html` both carry `PAGE='p01-t13-tls-certificates-and-public-key-cryptography.html'` and `KEY='sa-qb-p01-t13'`. Every "Section" link in those two banks opened the T13 page, and their best scores were saved under T13's key (overwriting or mixing with T13's).
- **Delivered:** `fix_qbank_links.py`, which sets each `pNN-tNN-…-questions.html` file's PAGE to its own topic page and KEY to `sa-qb-pNN-tNN`, keeps a `.bak` of any file it changes, and leaves correct files alone. Full corrected copies were not written out, to save quota: the files are about 90 KB each and only two lines differ.
- **Tested** on stand-in files carrying the faulty lines: T13 reported OK, T14 and T15 fixed, a second run changed nothing.
- **After the fix:** best scores a learner already recorded for T14 or T15 sit under T13's key in their browser; clearing T13's best scores once (or simply re-running T13's sets) resets them.
- **Not checked:** the T01–T12 banks were not read; the script corrects them too if any have the same fault.

## 2026-12-06 · P01 cross-file check across the phase outputs (S16)

- **Scripted over all 17 output files** (`xcheck.py`): every link to another output and every in-page anchor resolves; no external request except Google Fonts; every page dark by default with the `plan-theme` toggle; no "SSL certificate problem" wording (all curl 60 lines use the 8.18 form); no invalid 10.4.0.0/12 prefix; no placeholders.
- **Figures agree across files:** 297 ms / 207 ms / 180 ms; T14 option A £489.39 (option C £484.69); Front Door Premium base £251.63 and Standard £26.69; Application Gateway WAF v2 £250.46 (= £0.3431 × 730 h, recomputed); firewall 10.40.0.4 and resolver inbound 10.40.3.4 in the labs and both ticket files.
- **Flags reviewed and accepted:** "Evaluation Center" (Microsoft product name) and `<center>` in captured nginx output, not US spelling in prose; US$ prices in the reference appear with the £1 = US$1.30 note; `$` in the capstone is shell syntax; `#'+s.id+'` in the reference is script, not a link.
- **Links into topic pages:** T06 `c-arith`, `c-special`, `c-cloud`, `c-ipv6`, `f-misaligned`, T14 `ex-edge` and T15 `c-steps`, `c-trace`, `c-fail`, `f-pool`, `c-queue`, `c-browser`, `c-tail` confirmed from the topic pages or their banks. **T06 `c-plan`** (used by the reference and cheat sheet) was not confirmed by search; check it once in the browser.
- **Topic pages, by project search only (not full reads):** T13's captures use the curl 8.18 wording; searches for the old "SSL certificate problem:" form returned no hit in T09, T13 or T15. Search is not exhaustive.
- **Phase 01 outputs complete:** 11 of 11 delivered in the entries above.

## 2026-12-06 · P02 build plan · `claude/p02_build_plan.md`

- **New project doc:** a plan for every P02 output (40 files). It covers each topic's scope, deferrals, overlaps with P01, labs, projects and register rows; the practice outputs; the build order; and the decisions taken. It is a plan, not a build record: each output still gets its own entry here.
- **Decisions (learner, 6 Dec 2026):**
  - D1: P01's phase outputs are already built (runs 1–11c above), so P02 can start.
  - D2: Lab 2 and P02-T06 use a local containerised RVW open-data mock with pagination and fault switches. One optional step calls a real UK open-data API. Page captures come from the mock only.
  - D3: Python environments are taught with `venv` + pip as the main path. uv is taught in full alongside it, with both command sets in the labs.
  - D11: the P02-T08 file name is corrected (entry below).
- **Still open in the plan:** D4 (T03 hands-on project), D5 (T09 storage before T10), D6 (where the build kit lives), D7 (the front-end architecture deferral in P01-T15, which no P02 topic covers), D8 (adding P02-T11 to the quarterly re-check), D9 (the assistant for Lab 5) and D10 (the critique pass threshold).

## 2026-12-06 · Spec change: P02-T08 file name

- **Decision (learner):** the Topic Index entry looked truncated, so it is corrected.
- **`sa_curriculum.html`, Topic Index, Phase P02:** `p02-t08-what-an-api-is-and-api.html` → `p02-t08-what-an-api-is-and-api-styles.html`. It was the only occurrence in the document (checked by script). No other text changed.
- **Effect:** no P02 file had been built, so nothing else needed renaming.

## 2026-12-06 · P02 plan decisions D4–D10, and spec change: P02-T11 quarterly re-check

- **Decisions (learner, 6 Dec 2026), recorded in `claude/p02_build_plan.md`:**
  - D4: P02-T03 gets a hands-on project: write, split and estimate five stories for "customer submits a meter reading", with acceptance criteria and a definition of done (about 45 minutes, no tools).
  - D5: P02-T09's API stores readings in memory behind a small repository class; P02-T10 swaps it for PostgreSQL without changing the routes.
  - D6: the build kit (`wordcount.py`, page builder, `bankkit/`, `xcheck.py`, `fix_qbank_links.py`, template CSS and JS) moves to a private GitHub repository, cloned at the start of each build session. The learner creates the repository and adds it to the session.
  - D7: P01-T15's deferral of "front-end architecture (P02)" is re-pointed to out of scope; applied in the corrections entry below.
  - D8: P02-T11 joins the quarterly re-check (entry content below).
  - D9: Lab 5 and the P02-T11 project have tool-agnostic core steps with a mapping table (Copilot, Claude Code, Cursor, Codex), plus a full Claude Code track: install, `CLAUDE.md`, permissions, credentials out of reach, plan-first prompting, diff review, tests and a review record, with plan and cost in pounds checked on the build day.
  - D10: the P02 critique passes at 7 of 8 flaws found, all criticals found with correct fixes, at most one false alarm, within 40 minutes.
- **`sa_curriculum.html`, S16:** "Re-check the fast-moving topics every quarter: P13 (…" → "Re-check the fast-moving topics every quarter: P02-T11 (AI coding assistants and agents: products, plans, free tiers and data-handling settings), P13 (…". Checked to match once; no other text changed.
- **Open:** add the Phase 01 and Phase 02 critique thresholds to the syllabus's phase blocks in one edit.

## 2026-12-06 · Corrections: P01-T15 page and build-log entry (D7)

- **P01-T15 page:** the `api.py` marker 3 row read "… in the hope of sending it with data,, found while building this page." → "… in the hope of sending it with data. This was found while building this page." It was the only change, checked to match once, and the file still parses. The page holds no scope note, so it needed no change for D7.
- **Build log, 2026-12-05 · P01-T15 topic page, Scope line:** "Cut to later topics: application performance and runtimes (P02), database design and replication (P03), observability platforms in depth (P12), front-end architecture (P02). Cut as out of scope: browser rendering internals, …" → "Cut to later topics: application performance and runtimes (P02), database design and replication (P03), observability platforms in depth (P12). Cut as out of scope: front-end architecture (no topic in the syllabus teaches it; P04-T12 and P05-T02 cover only the edge and sign-in for single-page apps), browser rendering internals, …". The earlier entry is left as written and this replacement records the change, as S14 requires.
- **P01-T15 question bank:** not checked here, because the bank isn't in the project. The page never mentions front-end architecture, so the bank is unlikely to need a change. Confirm with a search when the bank is next open.

## 2026-12-06 · Process change: build log kept in the build-kit repository

- **Decision (learner):** the project tool can only replace a doc in full, and a log this size (about 200 KB) came back from it as text, not as a file. Appending would mean retyping the whole log, which risks silent changes to the record.
- **New arrangement:** the master copy of `build_log.md` is in the private repository `habibmalik-SolutionArchitect/sa-build-kit`. Each build session clones it and adds entries with `tools/append_log.py`. The script refuses to run unless the existing bytes stay an exact prefix of the new file, and it prints both SHA-256 hashes. The session then commits and pushes, and uploads the file to the project from disk as a read-only mirror. The repository copy is the record; the project copy is for reading.
- **Seeded:** from the copy the learner attached on 6 Dec 2026 (199,812 bytes, 65 entries, ending with "Spec change: P02-T08 file name"). This entry and the two before it were the first appended with the script.
- **Repository contents:** `build_log.md`, `tools/append_log.py`, `CLAUDE.md` (how a session uses the repository) and `README.md`. The build kit's other scripts (`wordcount.py`, the page builder, `bankkit/`, `xcheck.py`, `fix_qbank_links.py`) were lost with earlier sandboxes and are not here yet. Each is added when it is next rebuilt, at the latest during P02-T01.
- **`sa_curriculum.html`:** unchanged. S16 still names `build_log.md` as the only build record, and that remains true.

## 2026-12-06 · RVW meter-reading data model · `claude/rvw_data_model.md`

- **New project doc:** the single definition of an account, a meter and a reading for P02 onwards. It covers fields and types, four RVW validation rules (illustrative), the sample data, API conventions (resources, cursor pagination, problem details, status codes) and which P02 topic uses which part. It meets plan item §5.1.
- **Consistent with P01:** the sample data is the P01-T15 lab's generator unchanged (50,000 accounts × 40 readings, 30 days apart, 31 January 2023 to 15 April 2026; reading n = 100,000 + a + 9,000 × n litres). Recomputed in Python, account 40012345's 40th reading is 472,345 litres, the figure on the P01-T15 page. `register_litres` stays an integer, as P01-T15's `litres` is. Errors use RFC 9457 problem details and idempotency uses the `Idempotency-Key` header, both as in P01-T12.
- **Deliberate difference:** `account_number` is text, where P01-T15's lab stored `account_id` as an integer. P02-T05 teaches that difference as a format trap.
- **Correction before upload:** the first draft gave the last reading date as 14 April 2026. 1 January 2023 + 1,200 days is 15 April 2026.

## 2026-12-06 · P02 toolchain check: latest versions and Python 3.15 wheels

- **Latest releases on PyPI, 6 Dec 2026 (`pip index versions`):** pip 26.3, uv 0.13.13, FastAPI 0.165.2, Pydantic 2.14.4 (pydantic-core 2.50.5), Uvicorn 0.55.0, Starlette 1.10.0, httpx 0.29.0, requests 2.34.2, respx 0.23.1, pytest 9.2.0, pytest-mock 3.17.0, coverage 7.18.0, Ruff 0.17.6, mypy 2.4.1, PyYAML 6.0.4, lxml 6.2.1, defusedxml 0.7.1, psycopg 3.3.9 (psycopg-binary 3.3.9, psycopg-pool 3.3.3), openapi-spec-validator 0.9.0, openapi-python-client 0.30.0, pip-tools 7.7.0, pre-commit 4.7.0, Hypothesis 6.170.29.
- **Python 3.15 wheels:** every compiled package (pydantic-core, lxml, psycopg-binary, PyYAML, coverage, mypy, httptools, uvloop) publishes cp315 wheels for manylinux x86-64 and aarch64. Ruff and watchfiles ship version-independent wheels. The plan's §5 risk (a library without 3.15 wheels) did not occur.
- **Executed:** CPython 3.15.2 installed with uv 0.13.13; every package above installed into one virtual environment and imported without error. psycopg uses its binary implementation. `uuid.uuid7` is present. A FastAPI smoke test returned 201 for a valid body and 422 for `register_litres: -1`.
- **Findings for the pages:**
  - FastAPI 0.165.2 generates OpenAPI **3.1.0**, while the register's current specification is 3.2.0 and P01-T12's fragment is 3.2. P02-T09 must say which version it writes and why.
  - The sandbox's preinstalled uv 0.11.32 offered only Python 3.15.0b4 (a beta), because an old uv carries an old list of Python builds. After upgrading to 0.13.13 it offered 3.15.2. This is a candidate failure card for P02-T04: "uv installed a beta Python".
- **Not checked here:** the `python:3.15-slim` and `postgres:18` image tags (no Docker daemon in this session); Java, .NET and Node.js LTS versions; GitHub Actions minutes; AI assistant plans. Each is checked on the day of the topic that uses it.
- **Register:** no rows added yet. The P02 library rows are added with the P02-T04 page, when their figures are first published.

## 2026-12-06 · Process change: Docker every session, repository as main store · sa-build-kit

- **Requirement (project owner):** "always have docker running in session, from now on write files to github also treating it as main/backup storage for the project".
- **Docker:** added `tools/start_docker.sh`, which starts `dockerd` if it is not running and confirms it answers; safe to repeat. Recorded in `CLAUDE.md` as standing requirement 1: run it at the start of every session. Docker Engine 29.9.3 running in this session.
- **Main store:** recorded in `CLAUDE.md` as standing requirement 2. Every project file is written to disk, committed to `project/` in this repository and pushed, then uploaded to the project from disk, never retyped.
- **Mirrored now:** `sa_curriculum.html` (SHA-256 5311e6ef…), `claude/p02_build_plan.md` (a4571c4c…), `claude/rvw_data_model.md` (8a1e7d1f…), plus `build_log.md` as before. `project/MANIFEST.md` lists every project file and its status.
- **Not yet mirrored:** `claude/rvw_estate.md`, `volatile_facts.html`, `how_to_study.html`, `topic_template.html` and `p01-t02-data-representation-and-units-questions.html`. The project returns them as inline text only, so they wait for the owner to attach them. The P01 topic pages and banks are not in the project and also wait to be attached.

## 2026-12-06 · Project files mirrored to the repository · `project/`

- **All nine project docs are now in the repository**, completing standing requirement 2. Added today from copies the owner pasted or attached: `how_to_study.html`, `topic_template.html`, `volatile_facts.html`, `p01-t02-data-representation-and-units-questions.html` and `claude/rvw_estate.md`.
- **Checks on each copy:** valid UTF-8; LF line endings; no byte-order mark, non-breaking spaces, zero-width characters or tabs; the same non-ASCII characters as the project copy. The owner also pasted `sa_curriculum.html`: it matched the repository copy byte for byte except for a missing final newline, which shows that pasting keeps the content and can drop only the final newline.
- **One repair, by rule:** the pasted `rvw_estate.md` had a single space on each of its 11 blank lines and no final newline, where the project copy has empty lines and ends with a newline. The spaces were removed and the newline added; no other byte was changed.
- **Same bytes in both places:** each file was uploaded back to the project from the repository, and the version hash the project returned was checked against the file's SHA-256.
- **Still not in the project or the repository:** the P01 topic pages, question banks (except P01-T02's) and the other P01 outputs. They are added when the owner attaches them.

## 2026-12-06 · Process change: a folder per phase in the repository · `project/pNN/`

- **Decision (owner):** each phase gets its own folder in the repository to keep it organised.
- **Layout:** every file named `pNN-…` lives in `project/pNN/`; the shared docs (`sa_curriculum.html`, `how_to_study.html`, `volatile_facts.html`, `topic_template.html`) and `project/claude/` stay where they were. `p01-t02-data-representation-and-units-questions.html` moved to `project/p01/`; `project/p02/` created for the P02 build.
- **The claude.ai project stays flat:** phase outputs are uploaded under their bare file names, because pages link to each other by bare file name and folders would break those links. The project copies are unchanged by this move.
- **New scripts:** `tools/check_layout.py` fails if a `pNN-` file is outside its phase folder, a non-phase file is inside one, or two files share a name (tested with one misplaced file of each kind: 2 problems, exit 1; real layout: 8 files, 0 problems). `tools/flatten.sh` copies `project/` into a git-ignored `flat/` folder so links work when the pages are opened locally.
- **`CLAUDE.md`:** standing requirement 2 now gives the folder rule, the flat upload rule, and when to run the two scripts.

## 2026-12-06 · Process change: end-of-phase subfolder; P01 topic pages and banks in the repository · `project/p01/`

- **Decision (owner):** each phase folder gets an `end-of-phase/` subfolder. Topic pages and question banks (`pNN-tNN-…`) stay at the top of `project/pNN/`; every other phase file (drill pack, cheat sheet, reference, labs, tickets, critiques, interrogations, whiteboards, FinOps, break-fix, exit verification, capstone, and their keys and scripts) goes in `project/pNN/end-of-phase/`. Created for P01 and P02. `tools/check_layout.py` enforces it from the file name (tested: a drill pack at the phase top and a topic file in `end-of-phase/` were both reported, exit 1; a lab file in `end-of-phase/` passed). `CLAUDE.md` and `project/MANIFEST.md` updated.
- **P01 topic pages and banks:** the owner uploaded the other 29 of the 30 files to `project/p01/` through GitHub (commit 4f7ff92); the P01-T02 bank was already there and is unchanged. Checked: valid UTF-8, LF line endings, no byte-order mark, non-breaking or zero-width characters; every bank's `PAGE` and `KEY` name its own topic, so the T14/T15 fault recorded on 6 Dec 2026 is fixed in these copies, and the T01–T12 banks never had it; the P01-T15 marker 3 correction is present. Layout check: 37 files, 0 problems.
- **Not uploaded to the claude.ai project:** these 29 files were never in the project. Together they are 3.6 MB of HTML, more than the project's 2 MB knowledge limit on their own, so they are kept in the repository only.
- **Still to come:** the P01 end-of-phase outputs, into `project/p01/end-of-phase/`.

## 2026-12-06 · P01 end-of-phase outputs in the repository · `project/p01/end-of-phase/`

- **Uploaded by the owner** through GitHub (commit f591c3e): all 19 P01 end-of-phase outputs (drills, cheat sheet, reference, labs, tickets and key, critiques and key, interrogations and key, whiteboards and key, break-fix, key and scripts zip, exit and key, capstone), the owner's study-order note, and `p01-build-log-entries.md`.
- **Renamed:** "Phase 01 order of the end-of-phase activities.pdf" → `p01-end-of-phase-order.pdf`, so the name has no spaces and the layout check places it. Content unchanged. It sets the order drills → labs → tickets → capstone → interrogations → critique → whiteboard → break-fix → drills again → exit test.
- **`p01-build-log-entries.md`:** the earlier hand-over file. Its first seven entries are in the log word for word; its "Run 8" to "Run 11c" drafts are in the log as the reworded entries for the whiteboards, break-fix, exit, capstone, question-bank link fix and cross-file check. Kept as a record; no log change.
- **Layout check:** 57 files, 0 problems. Phase 01 is now complete in the repository: 30 topic pages and banks and every end-of-phase output.

## 2026-12-10 · UK architect market audit · `claude/market_audit_2026-12.md`, `claude/market_audit_2026-12_coded_adverts.txt`

- **Requested by the learner:** a proper audit of UK Solution Architect demand, to test the curriculum's specialism choices and the route to Enterprise Architect and Head of Architecture. It replaces judgements made earlier in the same conversation from small samples.
- **Method:**
  - **Coded adverts:** 203 full adverts were read one page at a time in the learner's Chrome, with pauses to avoid bot checks. 191 came from CWJobs (105 contract, which was nearly every live contract architect advert on the day, plus 86 permanent) and 12 from LinkedIn. Each was coded on 13 fields: specialism, seniority, IR35, day rate, salary, clearance, sector, location, 24 skill areas and 9 certifications.
  - **Listing-level data:** 23 Civil Service Jobs vacancies.
  - **Trends:** ITJobsWatch shares for 14 architect titles and three-year trends for 24 skills.
  - **Leading indicators:** DOS 7, Tussell procurement trackers, Microsoft certification changes, the Cyber Security and Resilience Bill.
  - **Analysis:** `tools/audit/analyse_adverts.py` removes duplicates and non-IT titles, moves adverts with a day rate to contract, and reports shares with 95% margins of error.
- **Limits recorded in the report:**
  - Most adverts come from one board (CWJobs).
  - LinkedIn results were personalised (7 of 12 were integration roles), so they are reported separately.
  - Keyword coding captures mentions, not how central a skill is.
  - Sector tags are noisy.
  - Indeed's contract filter returns mostly fixed-term roles. Indeed and Civil Service Jobs showed human checks when browsed fast; slow browsing cleared them.
- **Main findings:**
  - Integration is in 55–64% of adverts and is the fastest-growing skill area, but products are named in only 2–9%.
  - In contracts outside London or remote, security is asked for more than data (42% against 26%).
  - AI is in 38% of permanent adverts against 16% of contracts.
  - Clearance is required in 48% of contracts.
  - Certifications are rarely named; the TOGAF certificate appears in 2% of adverts.
  - Median day rate £650 (n=45); outside IR35 in 31% of the contracts that state a status.
- **Correction made before upload:** the first version positioned the learner for "defence-adjacent" programmes. S15 excludes defence and conventional banking and insurance, so that phrase was removed. The report now notes that finance (36%, over-tagged) and defence (8%) adverts sit outside the learner's sectors.
- **Repository only:** `project/claude/market_audit_2026-12_itjw_trends.txt` (the trend data).

## 2026-12-10 · Spec change: curriculum changes from the market audit · `sa_curriculum.html`

- **Decision (learner):** apply the 21 changes in section 6 of `claude/market_audit_2026-12.md`. Applied by `tools/apply_market_audit_changes.py`; every replacement asserts its match count.
- **Depth changes, each on the phase entry, the Topic Index row and every Coverage Matrix cell:**
  - Full → Working: P13-T02 Retrieval design; P13-T14 LLMOps and evaluation in production; P14-T06 Agent evaluation and observability.
  - Working → Full: P03-T01 Data modelling; P03-T07 Master data, reference data and data quality; P03-T08 Data governance and classification; P05-T03 Entra ID architecture; P05-T05 Threat modelling; P05-T10 UK security frameworks; P04-T21 Migration strategies; P16-T03 Architecture strategy.
  - Awareness → Working: P05-T09 Security monitoring and response; P16-T08 Eligibility and clearance.
- **Scope changes:**
  - P05-T10 adds the Cyber Security and Resilience Bill and how a design authority records risk acceptance.
  - P16-T08 adds sponsorship through a first public-sector contract, and says to study the topic before the first applications.
  - P16-T07 Market positioning rewritten: generic Solution and Technical Architect titles as the main search; integration, security and data as differentiators; framework suppliers; clearance; the market outside London and for remote roles.
- **New topics (Working).** IDs were appended rather than renumbered, so existing references stay valid:
  - P03-T11 Analytical data modelling (`p03-t11-analytical-data-modelling.html`), placed in P03.2 after P03-T06.
  - P03-T12 Data platform architecture (`p03-t12-data-platform-architecture.html`), placed after P03-T11.
  - P09-T17 ERP and CRM transformation (`p09-t17-erp-and-crm-transformation.html`), placed in P09.2 after P09-T07.
  - Each is added to the Topic Index. Phase chips: P03 10 → 12 topics, P09 16 → 17. The P03 drill list gains grain and fact-or-dimension drills.
- **Certifications:**
  - Salesforce Certified MuleSoft Developer is now optional in the phases table, the certification table, the P11 certification target, the P16 credentials row and the Coverage Matrix.
  - TOGAF Practitioner stays optional, with the reason added: Enterprise Architect adverts ask for TOGAF knowledge far more often than the certificate.
- **Start Here:**
  - The target profile is now "a Solution Architect with deep integration design skills, backed by security and data architecture at design level, for public-sector, health and utilities organisations", with the audit's three findings and a pointer to the report.
  - The Full-depth list adds security architecture at design level, data modelling, quality and governance, migration strategies, and architecture strategy and roadmaps.
- **Coverage Matrix:**
  - New table "Specialism coverage (December 2026 market audit)" (`#cov-specialisms`), with seven rows and a sub-navigation entry.
  - The Fabric/Databricks row adds P03-T12.
  - The intro sentence points to the new table.
- **Footer:** Draft 0.4 → Draft 0.5.
- **Not changed:**
  - The opening paragraph still names AI and integration as the two specialisms the curriculum is built around, which remains true.
  - The Granularity Review appendix is a dated record and does not list the three new topics.
  - The 22 duplicate element ids that were already present are unchanged in count.
- **Checks:**
  - Every in-page link resolves.
  - The sub-navigation JSON parses.
  - Each changed topic shows its new tier.
  - Headless Chromium at 1440 px and 390 px: no page errors, no horizontal scroll.
- **Open for the build plan:** P03-T11, P03-T12 and P09-T17 need pages and question banks when P03 and P09 are built. The P03 and P09 tickets, drills and exit verifications should cover them. Topics moved to Full need Full-tier pages (S5 length and depth) when built.

## 2026-12-10 · Spec change: syllabus reordered for coherent learning · sa_curriculum.html

- **Requested by the learner:** "Fix the three, implement A-C. With D i would like to move the topic, coherent learning is the upmost priority. I need to learn it and not be confused, every topic most make sense from beginning to end, nothing should just immediately appear without proper introduction and scaffolding".
- **Script:** `tools/apply_reorder_2026_12_10.py` (content edits written with the old IDs, then one combined remap of topic IDs, phase numbers, tickets and capstone folders in a single pass, then the Topic Index, navigation and sub-navigation regenerated from the phase sections).
- **A. The Architect's Craft before Security and Delivery.** Craft P07 → P05, Security P05 → P06, Delivery P06 → P07. Tickets RVW-7xx → RVW-5xx, RVW-5xx → RVW-6xx, RVW-6xx → RVW-7xx; capstone folders `07-craft/` → `05-craft/`, `05-security/` → `06-security/`, `06-delivery/` → `07-delivery/`. Part A is now P01–P04 and Part B P05–P09.
  - Chips: Craft "Requires: P01–P04"; Security "Requires: P04, P05"; Delivery "Requires: P04–P06"; Patterns "Requires: P05–P07".
  - Live Whiteboards: full sessions now start in P05, so the Security and Delivery warm-ups become full 45-minute sessions (a housing association's tenant portal with an account takeover injected at minute 25; a council planning-application service's delivery path with a failed release injected at minute 25). P01–P04 keep warm-ups. Start Here step 7, S3, S9 and S11 updated to match.
  - Break-fix phase lists: (P01–P04, P06, P07, P10, P11, P13–P15). Certification preparation list: (P04, P05, P07, P08, P11, P13, P14, P16). The certification table puts TOGAF Foundation (after P05) before Terraform (after P07).
  - First-pass previews added in Craft: P05-T05 (security and operability NFRs ahead of P06 and P07; accessibility ahead of P09-T08); P05-T15 (fitness functions; P07 builds the pipelines that run them); P05-T16 (readiness for service and handover ahead of P07-T11). The Craft intro says why it comes first.
  - Security intro links back to P04-T04 and P05's method; P06-T04 Threat modelling draws its data-flow diagrams as in P05-T09. Delivery intro links back to P05's operability NFRs and P05-T15's fitness functions.
- **B. P09 split.** P09 is now "Enterprise Platforms and Sectors" (11 topics, `#phase-p09-enterprise-platforms-and-sectors`): P09.1 Enterprise platforms, P09.2 Sectors. Enterprise architecture and the commercial topics move into P16, now "Enterprise Architecture, Leadership and Interview Readiness" (14 topics, `#phase-p16-enterprise-architecture-leadership-and-interview-readiness`): P16.1 Enterprise architecture, P16.2 Commercial, P16.3 Leadership, P16.4 Getting hired.
  - P09 practice rewritten: drills (integration surfaces, fit-gap classification, Service Standard and DTAC, WCAG 2.2, regulators); labs (Salesforce, SAP BTP, Power Platform DLP, a BPMN fit-gap of the meter-to-bill process, a WCAG 2.2 AA test); tickets RVW-901 Platform integration surfaces, RVW-902 Billing replacement (the older SAP billing system), RVW-903 Customer portal assurance; a new critique, interrogation, FinOps and exit verification; the council housing whiteboard kept; capstone `09-platforms/`.
  - P16 practice: the old P09 capability-map lab and business-case work join the leadership and interview work. Tickets RVW-1601 Landscape and capability map, RVW-1602 Business case (now for the AI assistant programme of P13–P15, because the integration platform is built in P11 before this phase), RVW-1603 NHS tender, RVW-1604 Architecture strategy, RVW-1605 Final design authority; two critiques; exit verification one day (strategic and economic cases with an interrogation, plus the mock interview loop); capstone `16-enterprise/` then the finished portfolio.
  - First passes where earlier phases now meet commercial topics: P09-T05 licensing and lock-in (ahead of P16-T06); P11-T14 builds on P09-T05's selection method and meets procurement rules ahead of P16-T03; P14-T15 meets procurement ahead of P16-T03. S12 FinOps themes: licences and total cost of ownership (P09, P16).
- **C.** Data residency moves from P03 into P04 as P04-T15, after Monitoring, backup and recovery (P04-T14), and builds on P04-T03, P04-T11, P04-T12 and P04-T14. Data platform architecture moves from P03 into P08 as P08-T07, after Data patterns, and builds on P03-T06 and P08-T06; P08.2 is renamed "Distributed systems and data". P08 gains ticket RVW-805 Leakage data platform and a drill set. P03 intro says where the two topics went and why. Phase chips: P03 12 → 10, P04 22 → 24, P08 11 → 12.
- **D.** Security principles move from the Security phase into P04.1 as P04-T04, straight after the cloud model and shared responsibility; P04.1 is renamed "What a cloud is and how it is secured", and the Security phase's first subgroup is now "P06.1 Identity" (10 topics). P04 gains "which security principle?" and residency drills, and lab 4 records the region of every copy of the data.
- **The three pointer fixes (scope added so the P01 references land):** P06-T01 OAuth 2.0, OpenID Connect and SAML adds slow salted password hashing (Argon2id, scrypt, bcrypt, PBKDF2) and the preference for handing sign-in to an identity provider. P06-T03 Workload identities and secrets adds SSH keys and SSH certificates, and builds on P04-T07 Managed identities. The P06 drills add credential-storage questions.
- **Overlap fix:** P09-T06 ERP and CRM transformation now applies P09-T05's fit-gap and configure-against-customise method to a whole platform replacement, using P08-T12's cut-over patterns, instead of repeating them.
- **Scaffolding found during the check:** pipelines are used in the P02 break-fix and in Security before Delivery teaches them, so P02-T07 now introduces running tests in a continuous-integration pipeline at a first pass, ahead of P07.
- **Start Here:** phases table reordered and renamed; "The order is deliberate" rewritten for the new order and the first-pass convention; capstone table reordered, with the P08, P09 and P16 rows rewritten.
- **Hero:** "Version 0.4 (draft) · 30 November 2026", 26,538 words and 225 topics → "Version 0.5 (draft) · 10 December 2026", 28,850 words and 228 topics. The hero had not been updated with the footer in the previous entry. Word count method: whitespace-separated words of the visible text in the content area.
- **Granularity Review:** the old v0.3 IDs in the first column are unchanged; the linked new IDs follow the remap, and the intro says so.
- **Not changed:** P10–P15 topic numbering; every topic file slug after its ID; tiers.
- **Checks:** every phase's topics run T01 upwards with matching ids and chips; 228 topics; every in-page link resolves; the sub-navigation JSON parses and every id it names exists; duplicate element ids unchanged at 22; a scan of every topic and practice paragraph finds no reference to a later phase or topic that is not marked as a first pass or a stated later home; headless Chromium at 1440 px and 390 px with no page errors and no horizontal scroll.
- **Old → new topic IDs (93 changed; all others unchanged):**

| Old ID | New ID | Topic |
|---|---|---|
| P03-T07 | P03-T08 | Master data, reference data and data quality |
| P03-T08 | P03-T09 | Data governance and classification |
| P03-T09 | P03-T10 | UK GDPR and data protection for architects |
| P03-T10 | P04-T15 | Data residency and sovereignty |
| P03-T11 | P03-T07 | Analytical data modelling |
| P03-T12 | P08-T07 | Data platform architecture |
| P04-T04 | P04-T05 | Resource hierarchy and subscriptions |
| P04-T05 | P04-T06 | Entra ID and Azure RBAC |
| P04-T06 | P04-T07 | Managed identities |
| P04-T07 | P04-T08 | Azure network design |
| P04-T08 | P04-T09 | Private access to platform services |
| P04-T09 | P04-T10 | Compute on Azure |
| P04-T10 | P04-T11 | Storage and Key Vault |
| P04-T11 | P04-T12 | Databases on Azure |
| P04-T12 | P04-T13 | Edge and front doors |
| P04-T13 | P04-T14 | Monitoring, backup and recovery |
| P04-T14 | P04-T16 | Azure Policy and governance |
| P04-T15 | P04-T17 | Landing zones and the Cloud Adoption Framework |
| P04-T16 | P04-T18 | The Azure Well-Architected Framework |
| P04-T17 | P04-T19 | AWS core services |
| P04-T18 | P04-T20 | AWS multi-account and Well-Architected |
| P04-T19 | P04-T21 | Google Cloud and the three-cloud map |
| P04-T20 | P04-T22 | Hybrid and on-premises estates |
| P04-T21 | P04-T23 | Migration strategies |
| P04-T22 | P04-T24 | Cloud cost fundamentals |
| P05-T01 | P04-T04 | Security principles |
| P05-T02 | P06-T01 | OAuth 2.0, OpenID Connect and SAML |
| P05-T03 | P06-T02 | Entra ID architecture |
| P05-T04 | P06-T03 | Workload identities and secrets |
| P05-T05 | P06-T04 | Threat modelling |
| P05-T06 | P06-T05 | Application and API security |
| P05-T07 | P06-T06 | Network security architecture |
| P05-T08 | P06-T07 | Encryption and key management |
| P05-T09 | P06-T08 | Security monitoring and response |
| P05-T10 | P06-T09 | UK security frameworks |
| P05-T11 | P06-T10 | Operational technology security |
| P06-T01 | P07-T01 | DevOps and delivery principles |
| P06-T02 | P07-T02 | Pipelines |
| P06-T03 | P07-T03 | Infrastructure as code with Terraform |
| P06-T04 | P07-T04 | Bicep and ARM |
| P06-T05 | P07-T05 | Deployment strategies and release |
| P06-T06 | P07-T06 | DevSecOps and the software supply chain |
| P06-T07 | P07-T07 | Containers and images |
| P06-T08 | P07-T08 | Kubernetes for architects |
| P06-T09 | P07-T09 | Observability |
| P06-T10 | P07-T10 | Service levels |
| P06-T11 | P07-T11 | Service management and operational readiness |
| P07-T01 | P05-T01 | What a Solution Architect does |
| P07-T02 | P05-T02 | Architecture frameworks in practice |
| P07-T03 | P05-T03 | Discovery and stakeholder analysis |
| P07-T04 | P05-T04 | Functional requirements |
| P07-T05 | P05-T05 | Non-functional requirements and quality attributes |
| P07-T06 | P05-T06 | Constraints, assumptions, risks and dependencies |
| P07-T07 | P05-T07 | Trade-off analysis |
| P07-T08 | P05-T08 | Architecture decision records |
| P07-T09 | P05-T09 | Diagramming and modelling |
| P07-T10 | P05-T10 | High-level and low-level designs |
| P07-T11 | P05-T11 | Estimation and sizing |
| P07-T12 | P05-T12 | Design authority and architecture governance |
| P07-T13 | P05-T13 | Architecture principles and standards |
| P07-T14 | P05-T14 | Communicating architecture |
| P07-T15 | P05-T15 | Architecture in agile delivery |
| P07-T16 | P05-T16 | Design reviews and solution assurance |
| P08-T07 | P08-T08 | Resilience patterns |
| P08-T08 | P08-T09 | Scalability and performance |
| P08-T09 | P08-T10 | High availability and disaster recovery |
| P08-T10 | P08-T11 | Security patterns in design |
| P08-T11 | P08-T12 | Modernisation and migration patterns |
| P09-T01 | P16-T01 | Enterprise architecture and capability mapping |
| P09-T02 | P16-T02 | Application rationalisation and technology lifecycle |
| P09-T03 | P09-T01 | ERP: SAP S/4HANA |
| P09-T04 | P09-T02 | CRM: Salesforce and Dynamics 365 |
| P09-T05 | P09-T03 | Workday, ServiceNow and Oracle |
| P09-T06 | P09-T04 | Microsoft 365 and the Power Platform |
| P09-T07 | P09-T05 | SaaS selection and build against buy |
| P09-T08 | P09-T07 | UK government standards |
| P09-T09 | P09-T08 | Accessibility and digital inclusion |
| P09-T10 | P09-T09 | The NHS digital landscape |
| P09-T11 | P09-T10 | Utilities and critical national infrastructure |
| P09-T12 | P09-T11 | Islamic finance and takaful |
| P09-T13 | P16-T03 | Public procurement |
| P09-T14 | P16-T04 | Business cases |
| P09-T15 | P16-T05 | Pre-sales and bid architecture |
| P09-T16 | P16-T06 | Licensing and supplier management |
| P09-T17 | P09-T06 | ERP and CRM transformation |
| P16-T01 | P16-T07 | Influence and leadership |
| P16-T02 | P16-T08 | Running architecture governance and practice |
| P16-T03 | P16-T09 | Architecture strategy |
| P16-T04 | P16-T10 | Consulting skills |
| P16-T05 | P16-T11 | Solution Architect interviews |
| P16-T06 | P16-T12 | The architecture portfolio |
| P16-T07 | P16-T13 | Market positioning |
| P16-T08 | P16-T14 | Eligibility and clearance |

## 2026-12-10 · Change: P01 outputs pointed at the reordered syllabus · p01 topic pages, P01-T13 bank, p01-interrogations-key.html, p01-tickets-key.html, p01-whiteboards.html

- **Script:** `tools/apply_reorder_2026_12_10_p01.py`, 25 exact replacements in 14 files. Lab image names (`p04lab`, `p05lab`, …) are local to their pages and were not touched.
- **The three fixes:**
  - P01-T02: SSH "(P05)" → "(SSH keys and certificates: P06-T03)".
  - P01-T13 page: "Passwords need slow, salted algorithms designed for the job, covered with identity in P05." → "Passwords need slow, salted algorithms designed for the job (Argon2id, scrypt, bcrypt, PBKDF2), covered with sign-in in P06-T01, which also explains why handing sign-in to an identity provider is usually better than storing passwords at all." Bank Q07 explanation "(P05)" → "(P06-T01)".
  - P01-T13 page: "managed identity (P05)" → "(P04-T07)".
- **Renumbered references:** P01-T03 secret store ×2 "(P05)" → "(P04-T11)" (Key Vault); P01-T04 P06-T07 ×2 → P07-T07, P06-T08 → P07-T08, P04-T09 → P04-T10; P01-T06 AKS "P06" → "P07"; P01-T07 P04-T07 → P04-T08; P01-T09, P01-T10 "(P05)" → "(P06)"; P01-T11 P04-T08 ×2 → P04-T09, P06-T04 → P07-T04; P01-T12 bearer tokens ×2 "(P05)" → "(P06-T01)"; P01-T13 authorisation "(P05)" → "(P06)", bank Q72 "(P05)" → "(P06)"; interrogations key and tickets key "threat model (P05)" → "(P06)"; whiteboards "full whiteboard sessions start in P07" → "P05", "(Phase 05)" → "(Phase 06)".
- **Left as written:** `p01-build-log-entries.md` (a historical hand-over file); P01's references to P03, P04 (phase level), P08, P10, P10-T07 and P11, which are unchanged.
- **Checks:** P01-T13 bank still parses with 148 questions and answer positions 37/37/37/37; P01-T13 page and bank, P01-T02 page and the whiteboards render at 1440 px and 390 px with no page errors and no horizontal scroll. The P01-T02 bank in the project is unaffected.

## 2026-12-10 · Change: shared docs pointed at the reordered syllabus · volatile_facts.html, topic_template.html, claude/p02_build_plan.md, claude/market_audit_2026-12.md

- **Script:** `tools/apply_reorder_2026_12_10_docs.py`, 17 exact replacements in 4 files.
- **volatile_facts.html "Used in":** TOGAF "Start Here; P07; P16" → "Start Here; P05; P16"; Terraform Associate "P06" → "P07" and Terraform CLI "P06" → "P07"; Structurizr "P07" ×2 → "P05"; Procurement Act 2023 "P09" → "P16"; NCSC CAF "P05; P09" → "P06; P09". The NHS, WCAG, DCB and DSPT rows stay in P09.
- **topic_template.html:** "(P06-T04)" → "(P07-T04)".
- **claude/p02_build_plan.md:** full whiteboard sessions "from P07" → "from P05"; "(P06-T07)" → "(P07-T07)"; CI/CD pipelines and branch protection "(P06)" ×2 → "(P07)"; design authorities "(P07)" → "(P05)" and ITIL "(P06-T11)" → "(P07-T11)"; OAuth "(P05)" ×2 → "(P06)"; pipelines in depth "(P06)" → "(P07)"; "P04-T12 … P05-T02" → "P04-T13 … P06-T01". The plan's P02-T07 GitHub Actions step already matches the new P02-T07 scope.
- **claude/market_audit_2026-12.md:** a dated report, so its IDs are left as written; a note after the audit date says they are pre-reordering IDs and points to the mapping above.
- **MANIFEST.md:** the curriculum row notes the reordering.

## 2026-12-11 · Review: independent review of the 10 December reorder · sa_curriculum.html and related files

- **Requested by the learner:** an independent, read-only review by a fresh agent in a separate chat, using a brief written in this session. Report: `sa_curriculum_reorder_review_2026-12-10.md`, attached by the learner on 11 December 2026 (not stored in the repository).
- **Result:** every ID change from 10 December was correct (93 changed IDs, rebuilt independently from 8f61c6b). The reviewer found 2 critical, 8 major and 15 minor problems, all about coherence or record accuracy, and listed five judgement calls for the learner.
- **Checked before acting:** every quoted passage was found exactly once in the files; no P07 topic or practice item taught fitness functions; the page has 0 duplicate element ids.
- **Disposition:**
  - Applied: C1, C2, M1–M8, m1–m11, m13–m15.
  - m12 (folder names `09-platforms/` and `11-platforms/` read alike): resolved by the second reorder's folder names.
  - m11, second half (the P06 labs and exit do not exercise password hashing or SSH certificates): left as drill coverage, as the reviewer judged acceptable.
  - Judgement calls, decided by the learner on 11 December 2026:
    - RVW-1602: both options (a first pass in P12, and the P16 case reframed as the next funding stage).
    - Enterprise platforms move after the integration phases.
    - The old P16 splits into two phases.
    - TOGAF Foundation moves to after P16.
    - Version 0.6 (the reviewer's fifth point).
  - All of these are in the next two entries.

## 2026-12-11 · Spec change: review fixes and second reorder (Draft 0.6) · sa_curriculum.html

- **Script:** `tools/apply_reorder_2026_12_11.py`, using `tools/reorder2_map.py`.
  - Stage 1 applies the review fixes and stage 2 adds the new content, both written with the IDs as they stood.
  - Stage 3 is one remap of topic IDs, phase numbers, tickets and capstone folders. The Granularity Review's first column (version 0.3 IDs) is protected.
  - Stage 4 rebuilds the section order, chips, Start Here tables, hero, closing section, Topic Index, navigation and sub-navigation.
  - IDs below are the final ones.
- **New phase order:**
  - P09 is Integration Architecture (was P10) and P10 is Integration Platforms (was P11).
  - P11 is Enterprise Platforms and Sectors (was P09). It comes after integration, so each platform is met with its integration already understood.
  - P16 is Enterprise Architecture and Commercial (7 topics): P16.1 Enterprise architecture and strategy (P16-T01 to T03), then P16.2 Commercial (P16-T04 to T07).
  - P17 is Leadership and Getting Hired (7 topics, new phase, hue 70): P17.1 Leadership (P17-T01 to T03), then P17.2 Getting hired (P17-T04 to T07).
  - Architecture strategy moves from the leadership group to P16-T03, beside capability maps and rationalisation.
  - Part C is renamed "C · Integration and Enterprise Platforms" (P09–P11). Part E is P15–P17.
- **Tickets and capstone folders:**
  - Tickets: RVW-9xx → 11xx, RVW-10xx → 9xx, RVW-11xx → 10xx.
  - P16 tickets: RVW-1601 Landscape and capability map; RVW-1602 Business case for the next funding stage; RVW-1603 Consultancy exercise; RVW-1604 Architecture strategy.
  - P17 ticket: RVW-1701 Final design authority.
  - Folders: `09-integration/`, `10-integration-platforms/`, `11-enterprise-platforms/`, `16-enterprise/`, `17-portfolio/`.
- **Scaffolding for the move:**
  - SAP and Salesforce are first met in P10-T11 and P10-T12. These now teach what each platform is at a first pass, and P11-T01 and P11-T02 build on them for the platforms themselves: clean core and extension; governor limits and Dynamics 365.
  - P10-T14 Integration platform selection is now the first selection topic and the home of total cost of ownership over the life of a contract. P11-T05 applies its method to SaaS (review M4).
  - P08's RVW-801 and P09's whiteboard treat SAP and Salesforce as black boxes and name P10-T11 and P10-T12.
  - The P10 intro says P11 covers the platforms themselves.
  - The P11 intro, labs and RVW-1101 Platform landscape were rewritten: a Salesforce extension with governor limits and a BTP side-by-side extension, replacing labs that repeated P10's.
- **RVW-1602 (P16's business-case ticket):** P12-T09 and RVW-1202 add a one-page case for the top AI use case at a first pass. RVW-1602 is now the five-case business case for taking the AI assistants from pilot to full rollout, following RVW-1503 and building on RVW-1202.
- **P16 and P17 practice, rewritten:**
  - P16 exit (one day) tests TIME classification and keep/replace/retire, a procurement route with evaluation criteria, the strategic, economic and commercial cases with an interrogation, and the critique (review M7).
  - P17 exit (half day) is the mock interview loop.
  - Each phase has its own drills, labs, critique, interrogation, whiteboard and FinOps item.
- **TOGAF Foundation:** now sat after P16. The P05 certification target was removed. The certification table row moved beside Practitioner and says P16 adds the enterprise-level content. The phases table, the Coverage Matrix ("P16 (Foundation; Practitioner optional)") and the certification-preparation list (P04, P07, P08, P10, P13, P14, P16) were updated. "After P16" → "After P17" (3 places).
- **Review fixes:**
  - C1: P07-T02 runs fitness functions as pipeline gates; lab 1 adds one; P05-T15 names P07-T02.
  - M1: RVW-901 asks for a sequenced list of integrations at a first pass (P15-T10); the enterprise architect's questions are scoped.
  - M2: RVW-504, the P05 interrogation and the P05 exit mark security and operations as a first pass.
  - M3: P06-T05, the P06 critique and P06-T03 mark pipelines (P02-T07, P07-T02, P07-T06).
  - M5: P11-T07 spend controls (P16-T05).
  - M6: P15-T10 and RVW-1503 give cost and benefit per stage (P16-T05).
  - M7: P16-T05's outcome is "strategic, economic and commercial".
  - M8: RVW-402, RVW-403, the P08 lab (Service Bus, P10-T03), RVW-801, the P02 interrogation (P09-T05) and RVW-101 (P05-T09) are marked.
  - m1: P04-T04's position wording.
  - m2, m3: P02-T07 names P07-T02. P05-T05 names P06-T04, P07-T10, P08-T09, P08-T10 and P11-T08.
  - m4: P05-T13 (P08-T01) and P04-T13 (P09-T06, P10-T01).
  - m5: P16-T02, P16-T04 and P16-T07 build on earlier first passes.
  - m6: P04-T15 links to P03-T10.
  - m7: Start Here states the first-pass convention.
  - m8: the closing section gains "Security and delivery" and "Enterprise and commercial" rows, and Foundations is corrected.
  - m9: the P08 intro names P08-T07.
  - m10: the P11 FinOps names P10-T14 and P16-T07.
  - m11: the P04 exit states the region of every copy of the data.
- **Start Here:** phases table rebuilt for 17 phases; "The order is deliberate" rewritten; capstone table reordered with P16 and P17 rows; "seventeen" in the capstone text and the closing section.
- **Hero and footer:** Version 0.6 (draft) · 11 December 2026 · Phases P01–P17; 29,624 words; 17 phases; 228 topics; footer Draft 0.6. Word count method as before: whitespace-separated words of the visible text in the content area.
- **Checks:**
  - 17 phases, each running T01 upwards with matching ids and chips; 228 topics.
  - Ticket numbers sequential per phase; capstone folders as above.
  - Every in-page link resolves; the sub-navigation JSON parses and every id it names exists.
  - 0 duplicate element ids.
  - A scan of every topic and practice paragraph finds no reference to a later topic or phase that is not a marked first pass or a stated later home. This catches ID references only, not concepts used without an ID.
  - Headless Chromium at 1440 px and 390 px: no page errors, no horizontal scroll.
- **Old → new topic IDs (61 changed from the 10 December numbering; all others unchanged):**

| Old ID | New ID | Topic |
|---|---|---|
| P09-T01 | P11-T01 | ERP: SAP S/4HANA |
| P09-T02 | P11-T02 | CRM: Salesforce and Dynamics 365 |
| P09-T03 | P11-T03 | Workday, ServiceNow and Oracle |
| P09-T04 | P11-T04 | Microsoft 365 and the Power Platform |
| P09-T05 | P11-T05 | SaaS selection and build against buy |
| P09-T06 | P11-T06 | ERP and CRM transformation |
| P09-T07 | P11-T07 | UK government standards |
| P09-T08 | P11-T08 | Accessibility and digital inclusion |
| P09-T09 | P11-T09 | The NHS digital landscape |
| P09-T10 | P11-T10 | Utilities and critical national infrastructure |
| P09-T11 | P11-T11 | Islamic finance and takaful |
| P10-T01 | P09-T01 | Why integration fails |
| P10-T02 | P09-T02 | Enterprise integration patterns |
| P10-T03 | P09-T03 | Integration architecture approaches |
| P10-T04 | P09-T04 | API resource and contract design |
| P10-T05 | P09-T05 | API evolution and reliability |
| P10-T06 | P09-T06 | API management |
| P10-T07 | P09-T07 | API security |
| P10-T08 | P09-T08 | API governance |
| P10-T09 | P09-T09 | Event APIs and webhooks |
| P10-T10 | P09-T10 | GraphQL and gRPC in integration |
| P10-T11 | P09-T11 | Messaging fundamentals |
| P10-T12 | P09-T12 | Event streaming |
| P10-T13 | P09-T13 | Event design and contracts |
| P10-T14 | P09-T14 | Brokers compared |
| P10-T15 | P09-T15 | Data integration and change data capture |
| P10-T16 | P09-T16 | B2B and file integration |
| P10-T17 | P09-T17 | Canonical models and transformation |
| P10-T18 | P09-T18 | HL7 FHIR |
| P10-T19 | P09-T19 | HL7 v2 and NHS integration services |
| P10-T20 | P09-T20 | OT and IT integration for utilities |
| P10-T21 | P09-T21 | Integration observability and error handling |
| P10-T22 | P09-T22 | Integration testing |
| P11-T01 | P10-T01 | Azure API Management in depth |
| P11-T02 | P10-T02 | Logic Apps |
| P11-T03 | P10-T03 | Service Bus, Event Grid and Event Hubs in depth |
| P11-T04 | P10-T04 | Azure Functions for integration |
| P11-T05 | P10-T05 | Securing and networking Azure Integration Services |
| P11-T06 | P10-T06 | Operating Azure Integration Services |
| P11-T07 | P10-T07 | Anypoint Platform architecture |
| P11-T08 | P10-T08 | Mule 4 applications and DataWeave |
| P11-T09 | P10-T09 | API-led connectivity in MuleSoft |
| P11-T10 | P10-T10 | MuleSoft security and operations |
| P11-T11 | P10-T11 | SAP integration |
| P11-T12 | P10-T12 | Salesforce integration |
| P11-T13 | P10-T13 | Boomi and other iPaaS platforms |
| P11-T14 | P10-T14 | Integration platform selection |
| P11-T15 | P10-T15 | Integration operating model |
| P11-T16 | P10-T16 | Integration platform migration |
| P16-T03 | P16-T04 | Public procurement |
| P16-T04 | P16-T05 | Business cases |
| P16-T05 | P16-T06 | Pre-sales and bid architecture |
| P16-T06 | P16-T07 | Licensing and supplier management |
| P16-T07 | P17-T01 | Influence and leadership |
| P16-T08 | P17-T02 | Running architecture governance and practice |
| P16-T09 | P16-T03 | Architecture strategy |
| P16-T10 | P17-T03 | Consulting skills |
| P16-T11 | P17-T04 | Solution Architect interviews |
| P16-T12 | P17-T05 | The architecture portfolio |
| P16-T13 | P17-T06 | Market positioning |
| P16-T14 | P17-T07 | Eligibility and clearance |

## 2026-12-11 · Change: P01 outputs and shared docs pointed at Draft 0.6 · p01 files, volatile_facts.html, topic_template.html, claude/p02_build_plan.md, claude/market_audit_2026-12.md

- **Script:** `tools/apply_reorder_2026_12_11_files.py`. It applies the review fixes, then the remap. P01 files and plain-text docs use the upper-case phase remap only, so lab image names such as `p10lab` are untouched.
- **P01:**
  - P01-T02 page: "the security tokens in P10-T07 use it" → "the security tokens met in P06-T01 and validated in P09-T07 use it".
  - P01-T02 bank: "Security tokens (P10-T07) use it" → "Security tokens (P06-T01, validated in P09-T07) use it" (review m15).
  - Phase references renumbered: P01-T02 page ×3, P01-T05 ×1, P01-T12 page ×4, P01-T12 bank ×1 (P10 → P09, P11 → P10).
- **volatile_facts.html:** 13 "Used in" values renumbered (P09 → P11, P10 → P09, P11 → P10). The Procurement Act stays at P16 and TOGAF at "Start Here; P05; P16".
- **topic_template.html:** the sample topic is now P09-T11 Messaging fundamentals, with file names, anchors, the phase link and the next-topic link renumbered.
- **claude/p02_build_plan.md:**
  - Review C2: "(P10-T04, P10-T10)" → "(P09-T04 contracts, P09-T05 versioning, P09-T03 and P10-T09 API-led layers)".
  - Review m15: the float note now says no P03 topic teaches number representation, so P02-T04 teaches the practical rule and the reason for it.
  - 6 phase and 4 topic references renumbered.
- **claude/market_audit_2026-12.md:** review m13. The audit-date paragraph is restored as written ("…same day. It's built on a coded sample of 203 full adverts…"). The note is its own paragraph and now covers both reorders, with corrected examples (P09-T17 → P11-T06; P16-T03 is Architecture strategy again).
- **MANIFEST.md:** the curriculum row says Draft 0.6.
- **Checks:**
  - Layout check passes.
  - The P01-T02 bank parses with 67 questions and answers spread 17/17/17/16; the P01-T12 bank with 135 questions spread 34/34/34/33.
  - The changed P01-T02 and P01-T12 files and the template render at 1440 px and 390 px with no errors and no horizontal scroll.

## 2026-12-11 · Corrections to earlier entries (review m14)

- **2026-12-10 · Spec change: curriculum changes from the market audit,** and **2026-12-10 · Spec change: syllabus reordered for coherent learning,** Checks:
  - "The 22 duplicate element ids that were already present are unchanged in count." and "duplicate element ids unchanged at 22" → "The page has 0 duplicate element ids."
  - The 22 were `data-id` attributes on the navigation links, which share names with the section ids by design. The count was taken with a pattern that matched `data-id="` as well as `id="`.
- **2026-12-10 · Spec change: syllabus reordered…, D:** "the Security phase's first subgroup is now "P06.1 Identity" (10 topics)" → "the Security phase's first subgroup is now "P06.1 Identity" (3 topics; the phase has 10)".
- **Same entry, D:** "straight after the cloud model and shared responsibility" → "at the end of P04.1, after the cloud model and shared responsibility".
- **Same entry, B:** "RVW-1603 NHS tender" → "RVW-1603 Consultancy exercise (an NHS tender)".
- **Same entry, Checks:** "finds no reference to a later phase or topic that is not marked as a first pass or a stated later home" → "finds no topic or phase ID reference to later material that is not marked as a first pass or a stated later home; concepts used without an ID were not checked (the independent review found eight such gaps)".
- **Same entry, omissions, now recorded:**
  - P03-T11 Analytical data modelling became P03-T07, so that it follows P03-T06 directly.
  - The P09 and P16 intros and taglines were rewritten.
  - The P16 FinOps item was rewritten, and a P16 lab with net present value was added.
  - The closing section was not reviewed; this was fixed on 11 December.
  - The version stayed at 0.5; it is 0.6 from 11 December.

## 2026-12-11 · Review: second independent review, of Draft 0.6 (commit 67cb67a) · sa_curriculum.html and related files

- **Requested by the learner:** a read-only review of 67cb67a by a fresh agent in a separate chat, using the updated brief. Report: `sa_curriculum_review_2026-12-11.md`, attached by the learner (not stored in the repository).
- **Result:** no ID errors. The reviewer's own rebuild matched the 61 changed IDs; links, sub-navigation, chips, tickets, folders and rendering were all correct; the earlier log entries were unchanged. Findings: 2 critical, 6 major and 21 minor, mostly text that was renumbered but not rethought for the new order. Seven judgement calls.
- **Checked before acting:** every quoted passage was found in the files.
- **Judgement calls, decided by the learner on 11 December 2026:**
  - NHS context gets first-pass notes rather than a third renumbering.
  - RVW-1603 keeps the NHS tender and is renamed "Tender response".
  - P17's leadership topics get a ticket and an exit item.
  - RVW-1602 asks for all five cases in full, and P16-T05's outcome and the P16 exit are widened to match.
- **Judgement calls taken as the reviewer recommended:** P11's exit tests the platforms themselves; Start Here points to P17-T07 early; RVW-901 is renamed "Integration approach and standards".
- **All findings applied,** in the entry below.

## 2026-12-11 · Spec change: fixes from the second review · sa_curriculum.html, claude/p02_build_plan.md, claude/market_audit_2026-12.md, p01-t02-data-representation-and-units.html

- **Script:** `tools/apply_review2_2026_12_11.py`. Every replacement matches once; no IDs change.
- **Critical:**
  - C1: Coverage Matrix "Professional after P16" → "Professional after P17". The 11 December script replaced only the capitalised "After P16".
  - C2: `p02_build_plan.md` §9 "Teach the practical rule in T04 and leave the representation to P03." → "No P03 topic teaches number representation, so T04 teaches the practical rule and why binary floats cannot hold most decimal fractions exactly (see the P02-T04 entry above)."
- **Major:**
  - M1: P10-T14 now says selection is "taught here for the first time and building on P05-T07's weighted evaluation". Its outcome adds "by a method you can reuse for any product".
  - M2: P11-T02's scope adds Dataverse's APIs and events as Dynamics 365's integration surface. Its outcome is now to design a CRM extension within governor limits and choose between Salesforce and Dynamics 365. The P11 drills, exit item and pass line now test clean core, extension and governor limits instead of integration surfaces.
  - M3: P09-T19 adds the NHS's structure (trusts, integrated care boards, NHS England) at a first pass, ahead of P11-T09. P09-T18 glosses UK Core with a pointer to P11-T09. P11-T09 builds on P09-T19's national services. The P10 whiteboard's data-sharing rules name P03-T10 and P11-T09.
  - M4: the P16 exit adds a one-page architecture strategy defended to a design authority chair, and the pass line adds "a strategy that guides decisions". The P16 interrogation adds RVW-1604 defended to a chief information officer.
  - M5: RVW-1603 renamed "Tender response". New P17 ticket RVW-1702 Design review chair. The P17 interrogation adds a client discovery meeting. The P17 exit adds chairing a 20-minute design review, and its pass line adds "a design review that leaves actionable, owned conditions". The capstone commits RVW-1701 and RVW-1702.
  - M6: RVW-601 and RVW-703 now require RVW-504's security and operations sections to be updated, so the RVW-504 note's promise is kept.
- **Minor:**
  - m1: capstone intro ticket range ends at RVW-1702.
  - m2: P16-T05 names the first passes it builds on (P11-T07, P12-T09, P15-T10).
  - m3: P16-T05's outcome and the P16 exit now cover all five cases (the learner's choice).
  - m4: the P16 intro's list of first passes is completed.
  - m5: the closing section gains "Platforms and sectors" and "Leadership and hiring" rows.
  - m6: S12 FinOps themes reordered and corrected: P05 options, P08, P09 brokers, P10 iPaaS with total cost of ownership, P11 and P16 licences.
  - m7: first-pass notes name P06-T01, P09-T07, P12-T04, P09-T15 and P14-T14 instead of phases.
  - m8: RVW-402 is rewritten as the first decision record in P05, and the P05 decision-register lab includes it.
  - m9 and m10: P04-T04 and P04-T15 wording.
  - m11: the P15 intro says P09–P11, and its chip says "Requires: P10, P11, P14".
  - m12: RVW-1101 limits extension to SAP and Salesforce.
  - m13: P11-T10 builds on P06-T10 and P09-T20.
  - m14: P10-T03 adds Service Bus tiers, and the P09 FinOps names P10-T03.
  - m15: Coverage Matrix rows list P10 before P11, and the endpoints row now names P10-T11 and P10-T12.
  - m16: the Granularity Review reason for P16-T03 now reads "A distinct strategy artefact".
  - m17: the market audit's note cites "Spec change: review fixes and second reorder (Draft 0.6)".
  - m19: P01-T02 page "for P10" → "for P09-T16" and "; P09)" → "; P10-T03)". The bank has no such references.
  - m20: P07-T11 says ServiceNow is the usual tool, with P11-T03 covering the platform.
  - m21: `p02_build_plan.md` "performance testing (P08 or P12)" → "(P08-T09)".
- **Judgement calls applied:**
  - Start Here gains "One topic to read early" (P17-T07, clearance).
  - RVW-901 and the P09 capstone row say "integration approach and standards", so "strategy" is first used where P16-T03 teaches it.
- **Hero:** 29,624 → 30,025 words, same method. Version and date are unchanged.
- **Checks:**
  - 17 phases with matching ids and chips; tickets sequential in every phase.
  - 0 duplicate ids; every in-page link resolves; the sub-navigation parses; no "After P16" left.
  - The curriculum and the P01-T02 page render at 1440 px and 390 px with no errors and no horizontal scroll.
  - Layout check passes.

## 2026-12-11 · Corrections to the 11 December entries (second review m18)

- **"Change: P01 outputs and shared docs pointed at Draft 0.6":** "6 phase and 4 topic references renumbered" → "6 phase references renumbered; the C2 rewrite gives 4 topic IDs (no topic ID was renumbered by the remap)".
- **"Spec change: review fixes and second reorder (Draft 0.6)":**
  - "m6: P04-T15 links to P03-T10" → "m6: P04-T15 names P03-T10" (prose IDs are not links).
  - ""After P16" → "After P17" (3 places)" → ""After P16" → "After P17" (3 places; a fourth, lower-case instance was missed and is fixed in the entry above)".
- **Same entry:** small additions it did not itemise: RVW-1604's "consistent with RVW-1601 and RVW-1503", the P16 tender lab and the P16 whiteboard.

## 2026-12-15 · P02-T01 topic page · `p02-t01-programs-languages-and-runtimes.html`

- **Built as "content file only" at the learner's request.** The question bank and the register rows were not built (see "Register rows prepared, not applied" below).
- **Template and length:** template v1.3-SA, phase hue 262. Sections 01–12, ending at Common misconceptions; no build footer. 5,187 prose words (`tools/wordcount.py`, Working range 4,000–6,000). Hero estimate ≈ 3 h. Prerequisites P01-T03 and P01-T04. Next topic P02-T02. The page's CSS and scripts come from the P01-T15 page.
- **Scope:**
  - source code, machine code, compilers and interpreters, AOT, bytecode, virtual machines, runtimes, JIT and warm-up;
  - the four ecosystems: CPython and the GIL; Java, the JVM, JDK/JRE and Temurin; C#, .NET, IL, shared frameworks and .NET Framework; JavaScript, TypeScript and Node.js with its event loop;
  - LTS and STS policies;
  - libraries, direct and transitive dependencies, registries, package managers, manifests, lock files, semantic versioning and SBOM (pointer to P07-T06);
  - reading an unfamiliar project: entry point, build file, dependencies, configuration and precedence;
  - reading Java, C# and TypeScript at reading level;
  - hosting implications (image size, start-up, memory) and application performance and runtimes (warm-up, garbage collection, concurrency model, memory per copy), which P01-T15 deferred to P02.
- **Cut to later topics:** container hosting (P01-T04), building and publishing images (P07-T07), SBOM and supply chain (P07-T06), Python itself (P02-T04), testing and type-checking tools (P02-T07), AI assistants and invented package names (P02-T11). **Cut as out of scope:** language syntax beyond reading level, garbage-collector tuning, GraalVM Native Image and .NET Native AOT beyond a mention.
- **Sections:**
  - Worked examples: reading the .NET service as a stranger, including the image's `ASPNETCORE_HTTP_PORTS` and the project's `Urls`; ADR-021 choosing Python 3.15 and FastAPI for RVW's meter-reading API (illustrative); Container Apps sizing from the measurements.
  - Failure cards: TypeScript run by Node.js type stripping (`f-ts`); Java cold start after scaling from zero (`f-cold`); exit 137 with the heap set to the container limit (`f-oom`); port set in two places (`f-port`); drifting build without a lock file (`f-lock`).
  - Anti-patterns: SDK image in production; stack sprawl; Oracle JDK by default.
  - Scenarios: health (.NET Framework 4.8 needing Windows); public sector (supplier-built Node.js 18 services nobody could maintain); utilities (Python decoder given 4 vCPU and no faster).
  - Five misconceptions. One diagram (four paths from source to CPU).
- **Distinct from P01:** checked against the P01-T03, T04, T12 and T15 cards, anti-patterns and misconceptions. A draft misconception about base-image tags moving was replaced, because it repeated P01-T04's floating-tag anti-pattern. The warm-up text points to P01-T15's "slow for the first users" card rather than repeating its fix.
- **Lab (15 Dec 2026):**
  - Build sandbox: Docker Engine 29.10.1, Firecracker microVM with kernel 6.18.44 and 2 vCPUs.
  - Images pulled on the day: `python:3.15-slim` (Python 3.15.3, pip 26.3); `eclipse-temurin:25-jdk` and `25-jre` (Temurin 25.0.5.1+2, Ubuntu 26.04.1); `maven:3-eclipse-temurin-25`; `mcr.microsoft.com/dotnet/sdk:10.0` (SDK 10.0.405, runtime 10.0.16, Ubuntu 24.04 base) and `aspnet:10.0`; `node:26-slim` (Node.js 26.15.0, npm 11.21.3, Debian 13).
  - Four hello-meter-reading services: FastAPI 0.168.1 with Uvicorn 0.57.0 (14 packages locked in `requirements.txt`); Spring Boot 4.2.0 on Java 25 (Maven, 39 libraries in the tree, 34 jars packed); ASP.NET Core minimal API on .NET 10 (no NuGet packages); Express 5.3.0 with TypeScript 7.0.2 (65 production npm packages, 78 in all).
  - Every Dockerfile has a build stage and a runtime-only stage, and runs as `USER 10001`.
  - Sandbox detail, not a learner step: the images were built with `sbuild.sh`, which passes the session proxy's CA as a BuildKit secret and proxy build arguments. The learner's Dockerfiles are unchanged, and the secrets leave no file in the image.
- **Findings while building, fixed before the captures used on the page:**
  - TypeScript 7.0 refuses to build without `rootDir` when `outDir` is set (TS5011). `rootDir: "src"` was added to `tsconfig.json`.
  - Node.js 26 running `server.ts` directly failed on `import express, { Request, Response }`. The lab source now uses `import type`, and the image was rebuilt and re-measured. The failure is kept as card `f-ts` with its capture.
  - The first `javap` and `dis` captures were re-taken with accurate command lines, and only `to_m3` was disassembled.
  - The first Spring start-line capture had been reformatted by `sed`. It was re-taken raw.
- **Captures** (real, `labs/p02-t01/cap/` in this repository):
  - `c01` `javac`, `od` and `javap -c` (class-file version 0x45 = 69, Java 25).
  - `c02` Python `dis` of `to_m3` and the `.pyc` name.
  - `c03` .NET publish output, `runtimeconfig.json` and `--list-runtimes`.
  - `c04` Node.js type-stripping failure (six stack lines omitted on the page) and `c04b`, its fix.
  - Dependency trees: `c05` `pipdeptree`, `c06` `npm ls` (12 of 126 tree lines shown, plus counts), `c07` `mvn dependency:tree` (Maven's surrounding lines omitted) and `c08` `dotnet list package`.
  - `c09` `docker stats`.
  - `c10` the JVM's default heap under a 512 MiB limit (128 MiB, `MaxRAMPercentage` 25).
  - `c12` .NET's "Overriding HTTP_PORTS" warning.
  - `c13` the Spring start line at 1 and 2 CPUs (3.395 s and 1.768 s).
  - `c14` the reading steps on Spring PetClinic at commit `3be767b` (14 December 2026).
  - Code blocks are rendered from these files by `build/kit.py`. 15 marker tables, each matched to its blocks' markers by script. The page rebuilds byte for byte from the repository copy (SHA-256 `7b8e6a95…`).
- **Measurements:** `tools/measure.py`, 5 starts per image at `--cpus=1 --memory=512m`, then 4,000 requests on 4 connections from the same host. Start to first answer (median): Python 0.58 s, Java 4.54 s, .NET 0.42 s, Node.js 0.30 s. First request: 14.9, 214.6, 100.3 and 7.5 ms. Warm median: 1.81, 2.05, 1.41 and 0.44 ms; Java's 99th percentile was 40.8 ms. Memory idle → loaded: 38.5 → 38.8, 118.6 → 128.1, 18.5 → 33.4 and 22.0 → 38.7 MiB. Download (compressed): 64, 136, 98 and 92 MB; disk usage 259, 514, 342 and 380 MB (the containerd image store counts the stored layers and the unpacked copy). The page labels these figures as one small service's, on a shared two-core host.
- **Not executed:**
  - Building or running Spring PetClinic. A build of the cloned third-party repository was blocked by this session's safety controls, so the project's optional step 8 is marked "not executed for this page". Steps 1 and 3–6 (clone and read-only commands) were run.
  - Container Apps, Azure and Windows behaviour is described from documentation.
  - ADR-021 is illustrative.
  - Java start-up at 0.25 and 0.5 vCPU is stated as an extrapolation from the 1- and 2-CPU runs and labelled so.
  - The JVM non-heap OOM in `f-oom`, Java's AOT cache, ReadyToRun and Native AOT were not measured.
- **Figures (`build/calc.py`):**
  - Container Apps per replica-month at 730 h: active 0.25 vCPU with 0.5 GiB US$27.59 ≈ £21.23; 0.5/1 US$55.19 ≈ £42.45; 1/2 US$110.38 ≈ £84.90. Idle: £6.06, £12.13 and £24.26. Register row of 1 Dec 2026, £1 = US$1.30, free grant ignored.
  - 24 replicas £509.43 against £1,018.86 a month: £509.43 more, £6,113 a year.
  - Oracle Java SE Universal Subscription (Oracle pricing of 8 October 2026) for 1,500 employees: US$10,000 + 1,000 × US$147.20 = US$157,200 ≈ £120,923 a year.
  - Utilities scenario: 3,500 × 96 × 2 = 672,000 frames × 2 ms = 1,344 s; with four processes about 336 s.
  - Health scenario: the P01-T03 Windows premium (£102.42 a month per D4s_v5) × 3 × 12 ≈ £3,687 a year.
  - SDK against runtime image: 357 MB against 98 MB compressed.
- **Sources checked 15 Dec 2026:** Node.js release schedule (26 Active LTS from 28 October 2026, end of life April 2029); .NET support policy and .NET 11 announcement (10 November 2026; .NET 8 and 9 out of support the same day; .NET 10 and 11 supported to November 2028); endoflife.date for Temurin (25 LTS, 27 to March 2027); python.org (3.15.0 on 9 October 2026, 3.15.3 on 8 December 2026); NCSC Cyber Essentials v3.3 requirements (supported software, critical and high-risk updates within 14 days); Oracle Java SE pricing blog of 8 October 2026; PyPI, npm and Maven Central for library versions.
- **Checks:**
  - First-use sweep in reading order, by an automatic acronym sweep and a read-through. Fixed: HTTP, CPU, MiB, the diagram's JVM, IL, V8, CPython and compiler names (now named before the diagram), JDK before `javap`, Temurin, SAP, SDK, API (minimal API), the tree commands, `docker stats`, serverless, Cyber Essentials in Section 02, Container Apps and vCPU in the ADR, OOMKilled, GPL, README, pip and uv. The hero chips now spell out just-in-time compilation and long-term support.
  - Marker cross-check per code block: 15 tables, 0 mismatches.
  - Headless Chromium at 1440 px and 390 px: no script errors (only the fonts request, blocked in the test), no horizontal scroll, no duplicate ids, every anchor and sub-navigation id resolves, no SVG text outside its viewBox. The diagram and the hosting table were inspected; the table was widened after its first column wrapped.
- **Build kit:** `tools/wordcount.py` rebuilt (S5 method). It reproduces the logged counts exactly for P01-T10 (5,786), T12 (4,713) and T15 (4,365); section taglines count, as they did in those figures. The page's build files are in `labs/p02-t01/` with a README.
- **Register rows prepared, not applied (content file only):**
  - Python row: 3.15.3 (8 December 2026), and `python:3.15-slim` now gives 3.15.3.
  - New rows: Java LTS and Temurin 25.0.5.1 support dates; .NET support policy (.NET 10 LTS, .NET 11 STS, .NET 8 and 9 out of support 10 November 2026; aspnet:10.0 runtime 10.0.16); Node.js 26 LTS and the new annual release schedule from Node.js 27; Oracle Java SE Universal Subscription pricing (8 October 2026); runtime lab tools and behaviour (the measurements above, TypeScript 7.0.2 `rootDir`, Node.js type stripping, JVM `MaxRAMPercentage` 25, the ASP.NET Core `HTTP_PORTS` override, Spring Boot 4.2.0, FastAPI 0.168.1, Express 5.3.0).
  - Cyber Essentials row: add the security update management requirements.
  - Docker row: P02-T01 captured on Engine 29.10.1.
- **Next:** the P02-T01 question bank, then apply the register rows.

## 2026-12-15 · Change: P02-T01 project built and run (Spring PetClinic) · `p02-t01-programs-languages-and-runtimes.html`

- **Approval (learner, 15 Dec 2026):** "I approve building and running spring-petclinic at commit 3be767b in the build sandbox." This clears the block recorded in the P02-T01 page entry: running the cloned repository's own build had been stopped by the session's safety controls.
- **Executed:**
  - Build: `./mvnw -B package` in `eclipse-temurin:25-jdk`. The wrapper fetched Maven. 84 tests ran with 0 failures and 4 skipped (they need Docker inside the build container for MySQL and PostgreSQL). Build time 1:25 min. The jar is 66,818,765 bytes and holds 93 library jars.
  - Run: `eclipse-temurin:25-jre`, `--memory=1g`, one container at a time. A first run that started both containers at once was discarded, because they competed for the two-core host.
  - Results: at 1 CPU, `Started PetClinicApplication in 14.388 seconds (process running for 15.442)`, with the first answer at 16.3 s; 268 MiB after 200 requests. At 2 CPUs, 6.723 s (process 7.23 s), first answer 7.6 s.
  - Sandbox detail, not a learner step: the session's proxy port changed after a pause (46101 → 41971). `sbuild.sh` and the Maven settings were updated, and `JAVA_TOOL_OPTIONS` was set so that the wrapper's own download used the proxy and truststore.
- **Captures:** `labs/p02-t01/cap/c15_petclinic_build.txt` (build summary lines) and `c16_petclinic_run.txt` (Started lines and `docker stats`).
- **Page changes:**
  - Project step 8: "Write the stack card (deliverable below). Optional, not executed for this page: build and run it with … and time its start-up; the build downloads Maven and several hundred megabytes of libraries and takes several minutes." → new step 8, build it with the tests; new step 9, run it one container at a time at `--cpus=1`, then `--cpus=2`, reading the Started line and `docker stats`; and step 10, write the stack card and tear down.
  - Note under the project: "The clone and read-only steps above were run for this page; the optional build was not." → "Steps 1 to 9 were run for this page on 15 December 2026. The build and run below used the commands in steps 8 and 9, with the sandbox's proxy settings added (a build-environment detail, not a learner step)."
  - New code block from c15 and c16, with markers 6–10 explained in the project's marker table: test count, jar size, 1-CPU start, memory, 2-CPU start.
  - Project tag "60 minutes" → "75 minutes". Needs line "Docker only for the optional last step" → "plus Docker for steps 8 and 9". Heading "Read an unfamiliar Java project and write its stack card" → "Read, build and run an unfamiliar Java project, and write its stack card". Section 10 tagline "Read a real codebase you did not write" → "Read, build and run a real codebase you did not write". The deliverable's hosting line now asks for the learner's own measurements against the page's.
- **Correction to the P02-T01 page entry, "Not executed":** the first bullet, "Building or running Spring PetClinic … step 8 is marked "not executed for this page". Steps 1 and 3–6 … were run.", → "Spring PetClinic was built and run on 15 December 2026 after the learner approved it (entry above)."
- **Checks:**
  - `wordcount.py`: 5,213 prose words.
  - Marker cross-check: 0 mismatches.
  - Headless Chromium at 1440 px and 390 px: no script errors (fonts request only), no horizontal scroll, no duplicate ids, all anchors resolve.
  - The page rebuilds byte for byte from `labs/p02-t01/` (SHA-256 `8140145b…`).

## 2026-12-15 · P02-T01 question bank · `p02-t01-programs-languages-and-runtimes-questions.html`

- **Built against:** the P02-T01 topic page of the same date (SHA-256 `8140145b…`).
- **149 questions:** Recall 113, Applied 22, Judgement 14. They run across 31 sections, sub-sections and failure cards in page order. Every anchor exists on the page, and labels are taken from its headings or failure-card titles by script.
- **Applied numbers differ from the page's:**
  - Class file 0x41 → Java 21. `report.cpython-314.pyc`. 1,203,007 litres → 1203.007 m³.
  - Python 3.16 supported to October 2032; .NET 12 LTS to November 2030; next Java LTS 29 in September 2027.
  - npm count 41 → 40 packages. 52 − 7 + 1 = 46 jars.
  - Median of five starts 0.60 s. First request 180 ms against 2 ms warm = 90 times. Heap 25% of 2 GiB = 512 MiB; 75% of 1 GiB = 768 MiB. 420 against 120 MB = 3.5 times.
  - Container Apps: 1 vCPU and 2 GiB for 200 h, US$30.24 ≈ £23.26; idle 2 vCPU and 4 GiB for 100 h, US$8.64 ≈ £6.65. 18 replicas at the larger size cost £382.07 a month more.
  - SDK pull avoided (357 − 98) ÷ 357 ≈ 73%. Oracle for 800 employees: US$54,160.
  - Cyber Essentials fix released 3 March → apply by 17 March.
  - 12 s at 1 CPU → about 6 s at 2. 1,200,000 frames × 3 ms = 3,600 s, about 600 s on six processes.
  - All recomputed by hand and in code where arithmetic.
- **Shuffle:** seeded (2026121501), answer positions A 38, B 37, C 37, D 37. 74 option sets were rewritten in two passes. After that, no correct option is the longest by more than three characters, and every question has four distinct options.
- **Checks:** keyboard-only full run (keys 1–4 and Enter) at 1440 px, at 390 px and with browser storage blocked. All 149 were answered with no script errors and no horizontal scroll. Every feedback link pointed at the P02-T01 page (31 distinct anchors). Alternating keyed and wrong answers scored 75 / 149, as expected. With storage blocked, the page shows its "not keeping data" note. `PAGE` and `KEY` name this topic (`sa-qb-p02-t01`).
- **Build kit:** `tools/bankkit/bank.py` rebuilt. It uses the P01-T15 bank as the template for CSS, layout and player, and replaces the metadata, links, hue (262), storage key and data. Template links are checked not to survive. The question source and keyboard test are in `labs/p02-t01/bank/`.

## 2026-12-15 · Register rows for P02-T01 · `volatile_facts.html`

- **Applied by** `labs/p02-t01/register/apply_register.py`. Each change is an exact replacement that must match once.
- **Updated rows:**
  - Python: "3.15.2 (25 October 2026)" → "3.15.3 (8 December 2026)", plus the five-year support to October 2031, the free-threaded build and the experimental JIT. Used in + P02-T01; checked 15 Dec 2026.
  - Official runtime images: Python 3.15.3 (3.15.2 on 1 Dec); `eclipse-temurin:25-jdk` and `25-jre` (Temurin 25.0.5.1+2); `dotnet/sdk:10.0` (SDK 10.0.405) and `aspnet:10.0` (runtime 10.0.16); `node:26-slim` (Node.js 26.15.0, npm 11.21.3). Compressed sizes added. Source links for eclipse-temurin, MCR dotnet/aspnet and node added. Used in + P02-T01.
  - Docker: P02-T01 captured on 29.10.1. Used in + P02-T01.
  - Cyber Essentials requirements: security update management added (supported and licensed software, unsupported software removed, critical and high-risk fixes within 14 days). Used in + P02-T01; checked 15 Dec 2026.
  - Azure Container Apps consumption prices and the exchange rate: Used in + P02-T01.
- **New rows:**
  - Products and specifications: Java releases and Eclipse Temurin; .NET support policy and versions; Node.js release lines (Node.js 26 the last odd/even line; one major release a year from 27, each LTS); Oracle Java SE Universal Subscription prices (8 October 2026, flagged recheck).
  - Lab and set-up tooling: Runtime lab tools and behaviour (the P02-T01 measurements, PetClinic figures, the JVM heap default, TypeScript 7.0.2 `rootDir`, library versions).
- **Header:** 172 → 177 verified, 1 assumption, 12 to verify (190 rows); checked 5 Dec → 15 Dec 2026. Footer date 5 → 15 December 2026.
- **Check:** headless Chromium at 1440 px and 390 px: no script errors (fonts request only), no horizontal scroll, no duplicate ids, every anchor and sub-navigation id resolves.
- **Correction to the P02-T01 page entry:** "Register rows prepared, not applied (content file only)" → applied in this entry. The Node.js row also records the 27-onwards schedule, checked against the Node.js announcement "Evolving the Node.js Release Schedule".
- **Next:** P02-T02 Git and collaborative development.

## 2026-12-15 · P02-T02 topic page · `p02-t02-git-and-collaborative-development.html`

- **Template and length:** template v1.3-SA, phase hue 262. Sections 01–12, ending at Common misconceptions; no build footer. 4,244 prose words (`tools/wordcount.py`; the first draft had 3,967, so the sub-section "Commits worth reading later", on messages and tags, was added). Hero estimate ≈ 3 h. Prerequisites P02-T01 and P01-T03. Next topic P02-T03.
- **Scope:**
  - version control, repository, working tree, distributed clones, remotes, Git against GitHub, staging and committing;
  - the object model: blob, tree, commit, parents, SHA-1 hashes and the move to SHA-256 in Git 3.0;
  - branches and HEAD, fast-forward and three-way merges, merge base and merge commits;
  - conflicts and their resolution as a decision;
  - rebase and the rule about shared commits, squash merges;
  - revert against reset, and the reflog;
  - clone, fetch, pull and push, rejected pushes, `--force` against `--force-with-lease`;
  - commit messages and tags;
  - pull requests, branch protection (configured in P07), what a reviewer looks for and how to comment;
  - trunk-based development against long-lived branches, feature flags, release branches and hotfixes;
  - `.gitignore`, `.gitattributes` (pointing to P01-T02, not repeated), what never to commit;
  - secrets in history, the pickaxe, `git filter-repo`, revoke first, push protection.
- **Defer:** CI/CD pipelines and branch protection configuration (P07); the first automated check (P02-T07); the secret store (P04-T11); signing and the supply chain (P07-T06); data storage (P03). **Cut as out of scope:** submodules, worktrees, bisect, hooks, Git internals beyond objects and refs (packfiles, reftable), Git LFS.
- **Sections:**
  - Worked examples: a pull request description for the meter-replacement rule (illustrative); a review of Ben's `usage.py` change with six ordered comments; a leaked-key response timeline.
  - Decision: integration drift, 8 developers × 2 changes = 16 a day, so 16 changes to reconcile for a 1-day branch and 160 for a 10-day branch.
  - Failure cards: force push over a colleague's commits (`f-force`); fix lost in a conflict resolution (`f-resolve`); tracked `.env` despite `.gitignore` (`f-tracked`, with capture c11); work lost to `reset --hard` (`f-lost`).
  - Anti-patterns: long-lived feature branches; large PRs approved in minutes (1,500 lines in 20 minutes = 75 lines a minute); repository as file share (52 × 200 MB ≈ 10.4 GB).
  - Scenarios: health (reverting a merge, then merging the branch again); public sector (hotfix never merged back, 49 days); utilities (alarm threshold change unexplainable to the Drinking Water Inspectorate).
  - Five misconceptions. Two diagrams: the object model of the first commit, and trunk-based development against a long-lived branch.
- **Distinct from P01 and P02-T01:** checked against the P01 cards (T02's line endings, T13's certificates, T14 and T15) and P02-T01's lock-file card. The line-endings point refers to P01-T02 rather than repeating it.
- **Lab (15 Dec 2026):**
  - Image `p02t02lab`: `ubuntu:26.04` (26.04.1) after `apt-get upgrade`, plus git 2.53.0 (archive) and git-filter-repo 2.47.0, running as user `learner`. Upstream Git is 2.56.1 (10 November 2026), with 2.98.0-rc2 in testing. None of the commands used behaves differently between 2.53 and 2.56.
  - Docker Engine 29.10.1.
  - Sandbox detail, not a learner step: built from `Dockerfile.sandbox`, which switches apt to HTTPS through the session proxy and mounts the CA as a BuildKit secret with mode 0444 (apt's `_apt` user could not read the default 0400 mount; the first build failed on this).
- **Captures** (real, `labs/p02-t02/cap/`, produced by `lab/capture.sh` with fixed commit dates so every hash repeats):
  - c01: first commit `eff7ba7`, with `cat-file` of the commit, trees and blob; 7 objects.
  - c02: the same commit in a SHA-256 repository (`71290de0…`, 64 characters).
  - c03: fast-forward. c04: three-way merge, `ort`, two parents.
  - c05: conflict and resolution. The file was edited by script between the two `head` commands, as the header says.
  - c06: rebase (`d649cca` → `95eb15d`).
  - c07: revert, reset and reflog recovery.
  - c08: bare remote with two clones: rejected push `(fetch first)`, `pull` with rebase, `--force-with-lease` `(stale info)`. Prompts show whose clone each command ran in.
  - c09: secret removed but found by `git log -S`. c10: `git filter-repo` rewrite, and Ben's old clone still holding the key.
  - c11: tracked `.env`. c12: the reviewer's view.
  - Carriage returns are rendered as a terminal shows them (text after the last `\r`), which affects the rebase and filter-repo progress lines; c10's header says so.
  - Code blocks are rendered from the capture files by `build/kit.py`. 14 marker tables, each matched to its blocks' markers by script (0 mismatches).
- **Project, executed:** `lab/project/start.sh` reproduced hash `eff7ba7`. `project_run.sh` ran steps 3–8 as written: conflict and resolution; revert and reflog; rejected push and pull; the secret found by pickaxe; `.env` untracked; review diff. A first version of step 5 had both developers append to `README.md`, which made Ben's pull conflict; step 5 now has Ben add `NOTES.md`. A PR on GitHub is left to P02 Lab 1, as the build plan intends.
- **Figures:** GitHub Team 25 × US$4 = US$100 ≈ £76.92 a month, £923 a year; Secret Protection 25 × US$19 = US$475 ≈ £365 a month, £4,385 a year (GitHub pricing pages, 15 Dec 2026, £1 = US$1.30, illustrative). Timestamp 1797325200 = 15 December 2026 09:00 UTC. A branch file is 41 bytes.
- **Sources checked 15 Dec 2026:** kernel.org Git release files (2.56.1 of 10 November 2026; 2.98.0-rc0 to rc2); GitLab's "What's new in Git 2.56.0" and LWN on the 2.98/2.99/3.0 plan; GitHub pricing and plans; GitHub Docs on push protection and Secret Protection pricing; Git documentation for the reflog expiry and reverting a faulty merge.
- **Checks:**
  - First-use sweep in reading order. Fixed: HEAD in the object captures (now explained before them), UTC, CSV, LTS, UK GDPR and `cherry-pick`. Hero chips are spelled out.
  - Marker cross-check: 0 mismatches.
  - Headless Chromium at 1440 px and 390 px: no script errors (fonts request only), no horizontal scroll, no duplicate ids, all anchors and sub-navigation ids resolve, no SVG text overflow.
  - Both diagrams inspected; one label in the trunk diagram was moved off the heading above it.
  - The page rebuilds byte for byte from `labs/p02-t02/` (SHA-256 `28159d04…`).

## 2026-12-15 · P02-T02 question bank · `p02-t02-git-and-collaborative-development-questions.html`

- **Built against:** the P02-T02 topic page of the same date (SHA-256 `28159d04…`), with `tools/bankkit/bank.py` and the P02-T01 bank as template.
- **129 questions:** Recall 101, Applied 18, Judgement 10. They run across 33 sections, sub-sections and failure cards in page order. Anchors and labels are checked by script.
- **Applied numbers differ from the page's:**
  - 8 objects for 3 files plus a folder of 2. Timestamp 1797328800 = 10:00 UTC. 64 hex characters for SHA-256. A 41-byte branch file. `UU` read as unmerged.
  - 12 developers × 3 changes × 5 days = 180.
  - Reflog entry 30 days old still recoverable.
  - 2,000 lines in 25 minutes = 80 lines a minute; 52 × 300 MB ≈ 15.6 GB.
  - 40 users × US$4 ≈ £123.08 a month; 40 × US$19 ≈ £584.62.
  - The reviewed function dividing by zero for same-day readings.
- **Shuffle:** seeded (2026121502), answer positions A 33, B 32, C 32, D 32. 66 option sets were rewritten in three passes. After that, no correct option is the longest by more than three characters.
- **Checks:** keyboard-only full run at 1440 px, at 390 px and with storage blocked. All 129 were answered with no script errors and no horizontal scroll. Every feedback link pointed at the P02-T02 page (33 distinct anchors). Alternating answers scored 65 / 129, as expected. `PAGE` and `KEY` name this topic (`sa-qb-p02-t02`).

## 2026-12-15 · Register rows for P02-T02 · `volatile_facts.html`

- **Applied by** `labs/p02-t02/register/apply_register.py` (exact replacements, each matching once).
- **Updated:**
  - Git: "2.56.0 (September 2026); Git 3.0, with compatibility breaks, is planned next" → 2.56.1 (10 November 2026), 2.98.0 in release candidates, the plan of 2.98 in December 2026 then 2.99 (long-term support) with 3.0 in spring 2027, the 3.0 defaults (SHA-256, reftable), and the archive's 2.53.0. Used in + P02-T02; checked 15 Dec 2026; sources added; status "recheck for 2.98 and 3.0".
  - Docker: P02-T02 captured on 29.10.1.
  - Lab Linux standard and the exchange rate: Used in + P02-T02.
- **New rows:** GitHub plans and prices; GitHub secret scanning and push protection (Products and specifications); Git lab tools and behaviour (Lab and set-up tooling).
- **Header:** 177 → 180 verified, 1 assumption, 12 to verify (193 rows).
- **Check:** headless Chromium at 1440 px and 390 px: no script errors (fonts request only), no horizontal scroll, no duplicate ids, every anchor resolves.
- **Next:** P02-T03 Delivery lifecycles and agile working.

## 2026-12-15 · Change: P02-T02 real pull-request captures on GitHub · `p02-t02-git-and-collaborative-development.html`

- **Why:** the learner created the repository `habibmalik-SolutionArchitect/rvw-tools` (public) so that the pull-request material could be captured for real rather than shown as illustrative.
- **Method:** `labs/p02-t02/lab/github_run.sh`, then `github_rerun.sh`, run from the build session with Git 2.43.0 and `gh api` (REST only; GitHub's GraphQL API is not available from the session).
- **First run (captures kept in `labs/p02-t02/cap/run1/`, not used on the page):**
  - The session's proxy refused to set branch protection (HTTP 403, "Write access to this GitHub API path is not permitted through this proxy"). The script did not stop, so the test commit `114759c` "Quick fix straight to main" (adding `DEBUG = True`) was pushed to `main`, and pull request 1 (the page's meter-replacement description) was squash-merged as `c19d808` with no review. Both should have been refused.
  - `main` was corrected with a new commit through pull request 2 (`8549f2c`, squash), not by rewriting history. `main` then held no `DEBUG` line, and its two tests passed. `114759c` remains in the history.
  - The session signs every commit with an SSH key (signature stored in the commit object), so the first commit is `3142041`, not the page's `eff7ba7`, although its tree (`86139ba…`) is identical.
- **Second run, after the owner set a classic protection rule on `main` in Settings** (1 approval, stale approvals dismissed, no bypass for administrators; force pushes and deletions off, read back by API):
  - c13: direct push refused (GH006, "Changes must be made through a pull request", "(protected branch hook declined)"); forced push refused ("Cannot force-push to this branch").
  - c14: pull request 3 (`docs/contributing`, CONTRIBUTING.md) opened; `mergeable_state` "blocked"; the author's approval refused (HTTP 422, "Can not approve your own pull request"); merge refused (HTTP 405, "At least 1 approving review is required by reviewers with write access"); pull request 1 shown as merged with 0 review comments. Pull request 3 is left open: there is no second account to approve it.
- **Page changes:**
  - The lab section now says that the two GitHub captures come from the build machine with Git 2.43.0 and signed commits, so their identifiers will not match the learner's (signing in P07-T06).
  - Pull requests and code review: "P07 configures them, and P02-T07 adds the first automated check." → "The captures below show one such rule at work; P07 sets them up properly, and P02-T07 adds the first automated check." Added a paragraph on the rule and on `gh` and `gh api`, captures c13 and c14 with marker tables (4 and 5 markers), and one linking sentence.
  - Worked example header: "Pull request description · rvw-tools · illustrative" → "Pull request description · rvw-tools pull request 1 on GitHub · real, 15 Dec 2026". One sentence added, naming it as pull request 1.
  - Prose words: 4,244 → 4,434 (`tools/wordcount.py`).
- **Corrections to the entry "P02-T02 topic page" of the same date:** "A PR on GitHub is left to P02 Lab 1, as the build plan intends." → "Pull requests 1 and 3 were opened on GitHub from the build session (this entry); P02 Lab 1 still has the learner do the flow themselves." "14 marker tables" → "16 marker tables". "(SHA-256 `28159d04…`)" → "(SHA-256 `70f02dd1…`)".
- **Checks:** headless Chromium at 1440 px and 390 px: no script errors (fonts request only), no horizontal scroll, no duplicate ids, every anchor and sub-navigation id resolves. 16 marker tables, 0 mismatches. The page rebuilds byte for byte from `labs/p02-t02/` (SHA-256 `70f02dd1…`).

## 2026-12-15 · Change: P02-T02 question bank, six questions added · `p02-t02-git-and-collaborative-development-questions.html`

- **Added** (all anchored to `c-pr`): 4 Recall, 1 Applied, 1 Judgement, on the refused push, self-approval, `admins_included`, `mergeable_state` "blocked", what to do after GH006, and what pull request 1's unreviewed merge shows.
- **Corrections to the entry "P02-T02 question bank" of the same date:** "129 questions: Recall 101, Applied 18, Judgement 10" → "135 questions: Recall 105, Applied 19, Judgement 11". "answer positions A 33, B 32, C 32, D 32" → "answer positions A 34, B 34, C 34, D 33". "Alternating answers scored 65 / 129" → "Alternating answers scored 68 / 135". Built against the page of SHA-256 `70f02dd1…`.
- **Build:** `tools/bankkit/bank.py` with the arguments that reproduce the earlier bank byte for byte (checked first against the committed source); no correct option is the longest by more than three characters.
- **Checks:** keyboard-only full runs at 1440 px, at 390 px and with storage blocked: all 135 answered, no script errors, no horizontal scroll, 33 distinct anchors.

## 2026-12-15 · Change: register row for GitHub branch protection · `volatile_facts.html`

- **Applied by** `labs/p02-t02/register/apply_register_github.py`.
- **New row** (Products and specifications, after GitHub secret scanning and push protection): "GitHub branch protection (observed)", with the refusal messages and HTTP statuses from c13 and c14. Source: the captures, and GitHub Docs' "About protected branches", which confirms protected branches are free on public repositories and need a paid plan on private ones.
- **Header:** 180 → 181 verified, 1 assumption, 12 to verify (194 rows).
- **Check:** headless Chromium at 1440 px and 390 px: no script errors, no horizontal scroll, no duplicate ids, every anchor resolves.

## 2026-12-15 · P02-T03 topic page · `p02-t03-delivery-lifecycles-and-agile-working.html`

- **Template and length:** template v1.3-SA, phase hue 262. Sections 01–12, ending at Common misconceptions; no build footer. 4,881 prose words (`tools/wordcount.py`). Hero estimate ≈ 2 h 45 min. Prerequisite P02-T02. Next topic P02-T04.
- **Scope (build plan §6, all items):**
  - delivery lifecycles and the feedback loop; waterfall and stage gates (Royce, 1970);
  - the Agile Manifesto's values;
  - Scrum from the November 2020 Scrum Guide: accountabilities, the five events with timeboxes, three artefacts and their commitments;
  - Kanban from the Kanban Guide (May 2025): three practices, WIP limits, the four flow measures, lead time against cycle time, service level expectations;
  - Little's law as the calculation;
  - user stories, splitting, INVEST, acceptance criteria in Given/When/Then, the definition of ready and the definition of done;
  - estimation (story points, planning poker, velocity) and its abuse; forecasting from throughput;
  - SAFe at awareness level (ART, Planning Interval, PI planning, RTE, System Architect, enablers, runway) and its current versioning;
  - where the architect fits: architectural runway, enablers, spikes;
  - GOV.UK phases and the 14-point Service Standard, with the July 2026 GDS announcement.
- **Defer:** architecture governance and design authorities (P05; P05-T15 for architecture in agile delivery), ITIL (P07-T11), pipelines (P07), testing (P02-T07), threat modelling (P04), DPIAs in depth (P03-T10).
- **Sections:**
  - Worked examples: splitting the epic "field engineer records a meter replacement" into five stories, with the split method and an INVEST check for each; Little's law on the slow team (WIP limit 12 for a two-week target; 30 items ≈ 4.8 weeks); a spike (RVW-412) and an enabler (RVW-413) framed for offline handheld records.
  - Decision: three RVW teams of 8 (24 people): Scrum for the portal team, Kanban for the platform team, no release train (typical ART 50–125); a joint session every six weeks, 72 person-hours.
  - Failure cards: velocity inflation (`f-velocity`); "done" short of releasable (`f-done`); unlimited WIP (`f-wip`); exhausted runway (`f-runway`).
  - Anti-patterns: water-Scrum-fall; stories split by layer; adopting a whole scaling framework first (30 people × 2 days = 60 person-days a quarter).
  - Scenarios: financial services (14-month waterfall that passed every gate; first real use in month 13); public sector (alpha prototype reused as beta, failed the beta assessment on points 9, 11 and 14); retail (Kanban cycle time 2 days, lead time about 30).
  - Five misconceptions. Two diagrams: a Kanban board with WIP limits and the cycle-time and lead-time spans; the GOV.UK phases with the three assessments.
- **Distinct from P01, P02-T01 and P02-T02:** cards, anti-patterns, scenarios and misconceptions checked against those pages; none repeats.
- **No lab (build plan).** One real capture:
  - c01: `flow.py` over `board.csv` in `python:3.15-slim` (Python 3.15.3) on Docker Engine 29.10.1. Throughput 6.2 a week, average WIP 25.1, measured cycle time 29.3 days (4.2 weeks), Little's law 4.0 weeks, 85th percentile 48 days, oldest open item 41 days.
  - `board.csv` is illustrative, made by `gen_board.py` with seed 20261215. The page says so in the lab paragraph and the block header.
  - 3 marker tables (c01, the acceptance-criteria example and the spike example), each matched by script (0 mismatches).
- **Project:** 45 minutes, £0, as decided (D4). Write and split five stories for "customer submits a meter reading", with an INVEST table, Given/When/Then criteria (an exception in each), a definition of done, and relative estimates. Commit as `docs/stories.md` through a pull request. Not executed for the page: it is a writing exercise, and the answer is the learner's. The acceptance-criteria example on the page was changed from "submit a reading online" to a leak-alert story, so that it does not give away one of the project's five stories.
- **Consistency with the RVW model:** the leak-alert example and the stories are consistent with `rvw_data_model.md`: a replaced meter is a new serial starting at 0; lower readings are rejected; 2,000 litres a day flags `unusual`. New scenario detail, not in `rvw_estate.md`: field engineers use handhelds; about 900 meter replacements a month (illustrative).
- **Figures:**
  - 25.1 ÷ 6.2 = 4.0; 6.2 × 2 = 12.4; 30 ÷ 6.2 = 4.8.
  - Sprint cost 8 × £550 × 10 = £44,000; spike 2 × 3 × £550 = £3,300; PI planning 100 × 2 × £550 = £110,000. £550 a day is an illustrative blended rate, labelled so; it is not a register fact.
- **Sources checked 15 Dec 2026:**
  - scrumguides.org (2020 guide current; timeboxes, team size, commitments);
  - kanbanguides.org (May 2025 guide; practices and measures);
  - Scaled Agile: the AI-Native SAFe release (June 2026, alongside Core SAFe), release FAQs (no version numbers; courseware 2026.03), and the PI Planning page (two days, every 8–12 weeks);
  - GOV.UK Service Standard (14 points) and the Service Manual's phase pages;
  - Civil Service World, 14 July 2026 (GDS to rework the standard; no date).
- **Checks:**
  - First-use sweep in reading order. Fixed: RVW (now spelled out before first use), GOV.UK, runbook, swarming, refinement, pipeline, threat modelling, penetration test, time and materials, and an undefined "API gateway" (replaced). The hero chip "GOV.UK service phases" became "UK government service phases".
  - Headless Chromium at 1440 px and 390 px: no script errors (fonts request only), no horizontal scroll, no duplicate ids, all anchors and sub-navigation ids resolve, no SVG text overflow.
  - Both diagrams inspected; the beta box's label, crossed by the private/public divider, was split into two labels.
  - The page rebuilds byte for byte from `labs/p02-t03/` (SHA-256 `c09ef253…`).
- **Open:** the page's question-bank link (`p02-t03-delivery-lifecycles-and-agile-working-questions.html`) has no target until the bank is built in the next step.

## 2026-12-15 · Register rows for P02-T03 · `volatile_facts.html`

- **Applied by** `labs/p02-t03/register/apply_register.py` (exact replacements, each matching once).
- **Updated:** Python (Used in + P02-T03); Docker (P02-T03's capture on 29.10.1; Used in + P02-T03).
- **New rows:** Scrum Guide version; Kanban Guide version; SAFe versions and terms (all in Products and specifications); GOV.UK Service Standard and service phases (Law, regulation and public-sector standards).
- **Header:** 181 → 185 verified, 1 assumption, 12 to verify (198 rows).
- **Check:** headless Chromium at 1440 px and 390 px: no script errors, no horizontal scroll, no duplicate ids, every anchor resolves.

## 2026-12-15 · P02-T03 question bank · `p02-t03-delivery-lifecycles-and-agile-working-questions.html`

- **Built against:** the P02-T03 topic page of the same date (SHA-256 `c09ef253…`), with `tools/bankkit/bank.py` and the P02-T02 bank as template. Built in a separate step from the page, as the learner asked.
- **178 questions:** Recall 147, Applied 19, Judgement 12. They run across 33 sections, sub-sections and failure cards in page order. Anchors are checked by script. The first draft had 164 questions with only 10 Applied and 7 Judgement, so 14 were added, placed after their sections.
- **Applied numbers differ from the page's:**
  - Little's law: 30 open ÷ 5 a week = 6 weeks; 18 ÷ 3 = 6 a week; 4 × 1.5 = 6; 8 × 3 = 24; 40 open at 10 a week cut to 20 (4 weeks → 2).
  - Forecast: 40 items at 8 a week = 5 weeks. Lead and cycle time: 10-day wait plus 4 days (lead 14, cycle 4); work item age 20 days.
  - Teams: 4 × 7 × 2 = 56 person-hours; 40 × 2 = 80 person-days; 4 teams of 8 = 32, below a typical train.
  - Velocity 30 → 60 points with 12 items a sprint unchanged.
  - Costs at an illustrative £500 a day (the page uses £550): 6 × £500 × 10 = £30,000; 3 × 4 × £500 = £6,000.
  - Reference story of 3 points against one twice as big.
- **Shuffle:** seeded (2026121503), answer positions A 45, B 45, C 44, D 44. Option sets were rewritten in three passes (74, then 7, then 2). After that, no correct option is the longest by more than three characters.
- **Checks:**
  - Keyboard-only full runs at 1440 px, at 390 px and with storage blocked. All 178 were answered with no script errors and no horizontal scroll. Every feedback link pointed at the P02-T03 page (33 distinct anchors). Alternating answers scored 89 / 178, as expected. `PAGE` and `KEY` name this topic (`sa-qb-p02-t03`).
  - The keyboard-test script copied from P02-T02 compared feedback links with P02-T02's file name, so the first run reported a page mismatch. It now takes the page name from its argument (`labs/p02-t03/bank/bank_test.py`); `labs/p02-t02/bank/bank_test.py` is unchanged.
- **Closes** the open item in the entry "P02-T03 topic page" of the same date: the page's question-bank link now has its target.
- **Register:** no change.

## 2026-12-15 · P02-T04 topic page · `p02-t04-python-fundamentals.html`

- **Template and length:** template v1.3-SA, phase hue 262. Sections 01–12, ending at Common misconceptions; no build footer. 4,330 prose words (`tools/wordcount.py`). Hero estimate ≈ 3 h 15 min. Prerequisites P02-T01, P01-T02 and P01-T03. Next topic P02-T05.
- **Scope (build plan §6):**
  - types (int, float, str, bytes, bool, None, list, dict, tuple, set), mutability, strings, slicing, dates and aware UTC times;
  - control flow, comprehensions, functions, modules and packages, `python -m`, `if __name__ == "__main__"`;
  - exceptions (the parts of `try`, the exception hierarchy, custom exceptions, `raise … from`), files and context managers, naming the encoding (P01-T02);
  - classes at a basic level, dataclasses, type hints and type checkers; readable code (PEP 8, formatters, linters);
  - `argparse`, `logging`, standard output against standard error, exit codes (P01-T03);
  - str against bytes (P01-T02); Decimal for money and readings, why binary floats cannot hold most decimal fractions, one stated rounding rule;
  - D3: venv and pip as the main path (`pip freeze`, pip-tools with hashes); uv in full (`uv init`, `uv add`, `uv.lock`, `uv sync`, `uv run`, `uv python`), with a comparison table (speed, lock file, Python versions, what a pipeline needs, when chosen).
- **Defer:** testing (P02-T07), HTTP (P02-T06), data formats (P02-T05), input validation libraries (P02-T09), supply chain (P07-T06), observability (P07-T09).
- **Sections:**
  - Worked examples: an exact charge (9.000 m³ × £2.0417 + 30 × £0.3123 = £27.7443 → £27.74, against £27.75 if each line is rounded; tariff illustrative); a review of a supplier's script with six findings, three blocking; making a script reproducible for handover.
  - Decision: 120 environment builds a day × 12.5 s ≈ 25 minutes a day, ≈ 104 hours a year; start new services on 3.15 (supported to October 2031).
  - Failure cards: floats a penny out (`f-float`); the scheduler running the system Python instead of the venv (`f-venv`); naive times an hour out at the clock changes (`f-naive`); a mutable default argument (`f-default`).
  - Anti-patterns: installing into the system Python; a script grown into a system; type hints treated as validation.
  - Scenarios: insurance (unsupported Python found by audit); telecoms (typosquatted package exposed a deployment token); higher education (a notebook only one person could run).
  - Five misconceptions. One diagram: from dependency ranges to a lock file to identical environments.
- **Distinct from P01, P02-T01 to P02-T03:** the first draft had cards "a build that passed yesterday fails today" and "the overnight job is green, but the data is stale". They repeated P02-T01's `f-lock` and P01-T03's `f-silent`, and were replaced by `f-venv` and `f-naive`. A local-government scenario close to P02-T01's council case became a higher-education one.
- **Lab (15 Dec 2026):**
  - `python:3.15-slim` (digest sha256:b70a7fb3…, created 8 December 2026): Python 3.15.3, Debian 13.8, pip 26.3, run as uid 1001 on Docker Engine 29.10.1. uv 0.13.15 was installed with `pip install --user`; tabulate 0.10.0 is the lab dependency.
  - Sandbox detail, not a learner step: the run passed the session proxy, its CA bundle and `PIP_DISABLE_PIP_VERSION_CHECK=1`.
- **Captures** (real, `labs/p02-t04/cap/`):
  - c01: types tour. c02: float against Decimal (3 × 1.10 = 3.3000000000000003 against 3.30; charge 64.3135500 → 64.31).
  - c03: import failure without the dependency, venv, `pip install -e .`, `pip freeze` → `tabulate==0.10.0`.
  - c04: exit codes 1 (lower reading; same day), 0 with a WARNING (2,921.8 litres a day, unusual), 2 (usage).
  - c05: uv init, add, lock entry with hash, `.python-version`; `uv python pin 3.14` refused by `requires-python >=3.15` after downloading CPython 3.14.11; `uv run --no-project --python 3.14`. For `rvw-tools` (`>=3.14`), uv chose its managed 3.14.11 over the system's 3.15.3; the page explains this.
  - c06: 28 packages, pip 14.46 s against uv 2.02 s with an empty cache and 0.20 s with a warm one (single runs; the page says so).
  - c07: the reference solution on the project's sample file: 6 of 10 rows invalid, exit 1; clean file, exit 0; missing file, exit 2.
  - Two capture fixes before the final run:
    - setuptools' editable-install warning, which `| tail` did not filter because it goes to standard error. The command now redirects standard error (`2>&1 | tail -n 1`), and the page shows it.
    - uv's hardlink warning across file systems. `UV_LINK_MODE=copy` is set in the learner's start command and explained.
  - The first speed test, with one package, showed no meaningful difference (pip 2.04 s, uv 2.38 s cold) and was replaced by the ten-requirement set.
  - 10 marker tables, each matched by script (0 mismatches).
- **Project:**
  - rvw-tools v0, `python -m rvw_tools.check FILE`, 75 minutes, £0 (the build plan sets no time).
  - Rules from `rvw_data_model.md`; register wrap-around is left out for v0.
  - The expected results are a real run of a reference solution kept in `labs/p02-t04/key/`; the reference code is not on the page.
- **Build error found and fixed:** the first build reported 4,873 words. The assembler, copied from P02-T03, put T03's build folder first on Python's import path, so it imported T03's sections. With the path fixed (the script's own folder), the true count was 3,205, below the Working tier's minimum. About 1,100 words were added:
  - everyday operations, loops and comprehensions;
  - `try` parts and the exception hierarchy;
  - the pip-tools routine, and uv in pipelines;
  - a new sub-section, Readable Python;
  - dates and times, the two output streams, and when to write a class.
- **Sources checked 15 Dec 2026:** PyPI JSON for pip (26.3.1, 10 Dec 2026), uv (0.13.15, 12 Dec 2026), pip-tools (7.7.0) and tabulate (0.10.0); the pip 26.3 and 26.1 announcements on discuss.python.org; uv 0.13.0 release notes (Python 3.15 default); the `python:3.15-slim` image metadata.
- **Checks:**
  - First-use sweep in reading order. Fixed: the `docker run` options, CSV, API, hash, traceback (it appeared in a marker table before its definition) and Rust.
  - Headless Chromium at 1440 px and 390 px: no script errors (fonts request only), no horizontal scroll, no duplicate ids, all anchors and sub-navigation ids resolve, no SVG overflow. The diagram was inspected.
  - The page rebuilds byte for byte from `labs/p02-t04/` (SHA-256 `d2fd7904…`).
- **Open:** the page's question-bank link has no target until the bank is built in the next step.

## 2026-12-15 · Register rows for P02-T04 · `volatile_facts.html`

- **Applied by** `labs/p02-t04/register/apply_register.py` (exact replacements, each matching once).
- **Updated:** Python (Used in + P02-T04); Docker (P02-T04's captures on 29.10.1; Used in + P02-T04).
- **New rows:** "pip and pip-tools" and "uv" (Products and specifications); "Python lab tools and behaviour" (Lab and set-up tooling).
- **Header:** 185 → 188 verified, 1 assumption, 12 to verify (201 rows).
- **Check:** headless Chromium at 1440 px and 390 px: no script errors, no horizontal scroll, no duplicate ids, every anchor resolves.

## 2026-12-15 · P02-T04 question bank · `p02-t04-python-fundamentals-questions.html`

- **Built against:** the P02-T04 topic page of the same date (SHA-256 `d2fd7904…`), with `tools/bankkit/bank.py` and the P02-T03 bank as template. Built in a separate step from the page, as the learner asked.
- **186 questions:** Recall 150, Applied 23, Judgement 13. They run across 30 sections, sub-sections and failure cards in page order. Anchors are checked by script. The first draft had 9 Judgement questions; four were added (mutable arguments, which exceptions to catch, what a failing job should report, and a uv pipeline that still used pip).
- **Applied numbers differ from the page's:**
  - Slices and encodings: `"RV23104567"[2:4]`, `len("m²".encode("utf-8"))` = 3, a set of four values with one repeat.
  - Decimal: `Decimal("2.50") * 3`; 318,407 litres = 318.407 m³; 12.345 rounded half up = 12.35; `4 * 0.1` as a float.
  - Rounding: £10.005 + £5.005 is £15.02 rounded per line and £15.01 rounded once; 4 m³ at £2.00 = £8.00; a penny across 500,000 bills ≈ £5,000.
  - `rvw_tools.usage`: 25,000 litres in 10 days = 2,500.0 a day with a WARNING; readings in reverse order give exit 1.
  - Pipeline time: 80 builds × 10 s ≈ 13 minutes a day; five years of support from October 2026 ends October 2031.
  - A mutable default `add(x, seen=[])` returning `[1, 2]`; project rule cases (account, serial, time).
  - Every computed answer was checked by running it in Python before the build.
- **Shuffle:** seeded (2026121504), answer positions A 47, B 47, C 46, D 46. Option sets were rewritten in two passes (81, then 21). After that, no correct option is the longest by more than three characters.
- **Checks:** keyboard-only full runs at 1440 px, at 390 px and with storage blocked. All 186 were answered with no script errors and no horizontal scroll. Every feedback link pointed at the P02-T04 page (30 distinct anchors). Alternating answers scored 93 / 186. `PAGE` and `KEY` name this topic (`sa-qb-p02-t04`).
- **Closes** the open item in the entry "P02-T04 topic page" of the same date: the page's question-bank link now has its target.
- **Register:** no change.

## 2026-12-15 · P02-T05 topic page · `p02-t05-data-formats.html`

- **Template and length:** template v1.3-SA, phase hue 262. Sections 01–12, ending at Common misconceptions; no build footer. 4,305 prose words (`tools/wordcount.py`; first full draft 3,318, then 4,085, then extended). Hero estimate ≈ 3 h. Prerequisites P02-T04, P01-T02 and P01-T12. Next topic P02-T06.
- **Scope (build plan §6, all items):**
  - JSON: types, number precision (2^53 in JavaScript), NaN, dates as strings, the `json` module, `parse_float=Decimal`, JSON Lines.
  - YAML: indentation, the Norway problem in YAML 1.1 against 1.2, `3.10` and `0755`, anchors and merge keys, block strings, `safe_load` against `unsafe_load`.
  - XML: elements, attributes, namespaces, well-formed against valid, XPath basics; XXE with `defusedxml`, and parser limits.
  - CSV: RFC 4180 quoting, embedded line breaks, delimiters, the `csv` module, Excel's automatic conversions, CSV injection.
  - Schemas at concept level (JSON Schema 2020-12, XSD), and schema change.
  - Converting between the four; other formats (TOML, JSON Lines, Parquet, Avro, Protocol Buffers, fixed width).
- **Not repeated:** UTF-8, BOM and line endings, and Base64, which are referred to P01-T02.
- **Defer:** data modelling and schemas in depth (P03), message formats and contracts (P09).
- **Sections:**
  - Worked examples: an eight-decision file specification for the billing partner; diagnosing a broken partner feed (2,031 of 50,000 account numbers in scientific notation after a spreadsheet resave; illustrative); choosing a format for three flows.
  - Decision: from capture c09, 50,000 readings are 2.85 MB as CSV and 8.60 MB as JSON; gzip makes them 371 KB and 425 KB (+15%), a difference of about 54 KB a day.
  - Failure cards: YAML booleans (`f-norway`); identifiers rounded in JavaScript (`f-precision`); zeros lost in a spreadsheet resave (`f-zeros`); ambiguous day/month dates (`f-dates`).
  - Anti-patterns: hand parsing; the sample file as the specification; one format for everything.
  - Scenarios: retail (barcodes converted by a spreadsheet); financial services (a credit union's payment-file namespace change, so the reconciliation found nothing); public sector (a NaN in a JSON feed blanked a dashboard).
  - Five misconceptions. One diagram: from bytes to a trusted record, with each stage's typical failure.
- **Distinct from P01, P02-T01 to P02-T04:** checked against P01-T02's cards (mojibake, length, CRLF, text mode, BOM, overflow) and its "It's just a CSV" anti-pattern (encoding), and against P02-T04's `f-naive` (time zones; this page's `f-dates` is about format order). The financial-services scenario was first written as a building society, like P02-T03's, and was changed to a credit union.
- **Lab (15 Dec 2026):**
  - `python:3.15-slim` (Python 3.15.3) as uid 1001, with a venv from a pinned `requirements.txt`: PyYAML 6.0.5, ruamel.yaml 0.19.1, lxml 6.2.1, defusedxml 0.7.1 and jsonschema 4.26.0 (which brought attrs, jsonschema-specifications, referencing and rpds-py). `node:26-slim` (v26.15.0) for one capture. Docker Engine 29.10.1.
  - Sandbox detail: `dockerd` stopped when the start script's shell ended in this session. It was restarted with `setsid nohup dockerd`, so it survives between commands; `tools/start_docker.sh` may need the same change.
- **Captures** (real, `labs/p02-t05/cap/`):
  - c00: installed packages. c01: JSON types, Decimal, `ensure_ascii`, NaN, datetime.
  - c02: 9007199254740993 read as …992 by Node.js and exactly by Python.
  - c03: one YAML file through PyYAML and ruamel.yaml (NO, off, yes, 3.10, 0755, a date), an anchor and merge, and `safe_load` refusing what `unsafe_load` runs.
  - c04: a namespace miss and fix, and XPath.
  - c05: XXE against lxml with entities on (file read), lxml default and ElementTree (both fail), and defusedxml (`EntitiesForbidden`).
  - c06: CSV split by hand against the `csv` module; a 10-digit padded identifier through `int`; `csv.writer` quoting.
  - c07: JSON Schema and XSD errors.
  - c08: the project's expected output (reference solution).
  - c09: sizes of 50,000 readings (data-model pattern), raw and gzip -9.
- **Fixes during capture:**
  - The YAML table's columns were widened.
  - lxml's default refusal printed a traceback; it is now caught and shown as one line.
  - c09 first showed `ls -l` while printing through `awk`; it was replaced by `wc -c`, so the command shown is the command run.
  - c02's Python half was first appended by an ad hoc command; it is now `capture_bigint_py.sh`.
  - The YAML sample's "WTW" was written out in full and the captures were re-run.
- **Project:** a converter in `rvw-tools` (`--to json|yaml|xml`), 60 minutes, £0 (the build plan sets no time). The expected output is a real run of a reference solution kept in `labs/p02-t05/key/`. Its JSON and YAML outputs load back equal, all three records pass the JSON Schema, and its XML passes the XSD.
- **Sources checked 15 Dec 2026:**
  - PyPI for the five libraries;
  - json-schema.org (2020-12 current) and the IETF datatracker (draft-ietf-jsonschema-json-schema, -04 in October 2026);
  - Microsoft Support on Excel's automatic data conversions and on keeping leading zeros and large numbers;
  - the YAML 1.2.2 specification.
- **Checks:**
  - First-use sweep in reading order. Fixed: the hero chips (JSON, YAML, XML, CSV and XSD spelled out), RFC and IETF, ASCII, BOM, LF, OpenAPI, SOAP, gRPC, Kubernetes, penetration test, regular expression and gzip; the diagram's "mojibake" became "garbled text".
  - A compliance sentence first said the government's data standards include ISO 8601. The register row does not record that, so the sentence now refers only to the Data Standards Catalogue.
  - Headless Chromium at 1440 px and 390 px: no script errors (fonts request only), no horizontal scroll, no duplicate ids, all anchors and sub-navigation ids resolve, no SVG overflow. The diagram was inspected.
  - 10 marker tables, 0 mismatches. The page rebuilds byte for byte from `labs/p02-t05/` (SHA-256 `5220ab87…`).
- **Open:** the question-bank link has no target until the bank is built in the next step. Build plan §8 step 4 asks for an independent review of P02-T01 to T05 after T05; not started, pending the learner's go-ahead.

## 2026-12-15 · Register rows for P02-T05 · `volatile_facts.html`

- **Applied by** `labs/p02-t05/register/apply_register.py`.
- **Updated:**
  - Python, Docker, GDS API technical and data standards, and Azure inter-region data transfer prices: Used in + P02-T05.
  - Node.js release lines: `node:26-slim` ran v26.15.0 (Used in + P02-T05).
- **New rows:**
  - In Products and specifications: JSON Schema version; YAML specification and Python parsers; XML parser defaults and defusedxml; Excel automatic data conversion.
  - In Lab and set-up tooling: Data-format lab tools and behaviour.
- **Header:** 188 → 193 verified, 1 assumption, 12 to verify (206 rows).
- **Check:** headless Chromium at 1440 px and 390 px: no script errors, no horizontal scroll, no duplicate ids, every anchor resolves.

## 2026-12-15 · P02-T05 question bank · `p02-t05-data-formats-questions.html`

- **Built against:** the P02-T05 topic page of the same date (SHA-256 `5220ab87…`), with `tools/bankkit/bank.py` and the P02-T04 bank as template. Built in a separate step from the page, as the learner asked.
- **174 questions:** Recall 142, Applied 20, Judgement 12. They run across 30 sections, sub-sections and failure cards in page order. Anchors are checked by script. The first draft had 7 Judgement questions; five were added (money in an API, exports opened in Excel, a new field under a strict schema, converter design, and checking partner files in Excel).
- **Applied numbers and cases differ from the page's:**
  - Large numbers: 9007199254740995 read by JavaScript as …996; 18014398509481985, above 2^53.
  - YAML: `0644` read as 420 by PyYAML; `enabled: Yes` read as True; a release tag of 2.10.
  - CSV: a field with a comma and quotes, as written by `csv.writer`; `int("0040012346")`; line count for a record with two line breaks.
  - Schemas: pattern and enum cases.
  - Sizes: 6.8 MB × 3; 400 KB × 1.15; 60 KB × 365; 500 GB at £0.02.
  - Dates: 07/03/2026 read month first.
  - XML: a namespace lookup and an XPath filter.
  - Each computed answer was checked by running it in Python before the build.
- **Shuffle:** seeded (2026121505), answer positions A 44, B 44, C 43, D 43. Option sets were rewritten in three passes (72, then 26, then 8). After that, no correct option is the longest by more than three characters.
- **Checks:** keyboard-only full runs at 1440 px, at 390 px and with storage blocked. All 174 were answered with no script errors and no horizontal scroll. Every feedback link pointed at the P02-T05 page (30 distinct anchors). Alternating answers scored 87 / 174. `PAGE` and `KEY` name this topic (`sa-qb-p02-t05`).
- **Closes** the open item in the entry "P02-T05 topic page" of the same date: the page's question-bank link now has its target.
- **Review:** the learner will run the independent review of P02-T01 to T05 (build plan §8 step 4) in a separate chat; it was not started here.
- **Register:** no change.

## 2026-12-15 · Review: independent review of P02-T01 to T05 · `claude/p02_review_t01-t05.md`

- **Build plan §8 step 4,** run by the learner in a separate chat ("Independent review of T01–T05 of p02"). Six fresh general-purpose agents, not forks: one per topic (page and bank) and one cross-file check, read-only from one brief, against `d8efa42`. That chat could not commit the report, because pushing was waiting for the learner's approval. The learner downloaded it and attached it here instead. It was committed unchanged: 1,967 lines, SHA-256 `717d9019…`.
- **Result (raw):** 11 critical, 43 major, 81 minor; about 125 distinct after removing cross-file duplicates. Every critical finding was re-checked in the review chat (Git, Python, PyYAML and Node re-runs, page text searches, Oracle's licensing FAQ, the syllabus, `rvw_data_model.md`).
- **Criticals:**
  - T01: the Oracle JDK licence (JDK 25 is free under the NFTC until September 2028).
  - T02: the reflog keeps commits lost to a reset for 30 days, not 90; `check-ignore` on a tracked file prints nothing; the dropped-fix confirm commands come back empty.
  - T04: the float tail; uv's link mode; `PATH` missing from the start command.
  - T05: the `MAX_SAFE_INTEGER` wording (×2); PyYAML and `y`/`n` and case.
- **Holds up:** all captures match their files; all pages rebuild from `labs/`; arithmetic and Applied answers re-solve; A–D spreads, option lengths and anchors meet S8; keyboard runs pass; versions current.
- **Learner's decisions (this chat, 15 Dec 2026):**
  1. T03-C1 ("waterfall" not Royce's word) treated as major.
  2. T05's Excel example: scientific notation moves to a 13-digit barcode; the account-number trap becomes lost leading zeros.
  3. T02's GitHub slip disclosed on the page; the captures are kept.
  4. The RVW-203 flaw-list overlap is deferred to the phase outputs.
- **Next:** fix the criticals and the repeated-lesson and data-model groups first, then the remaining majors and minors. Re-run affected captures, rebuild the pages from `labs/`, rebuild and re-test the banks, correct the register, and add correction entries ("old" → "new") for the stale log claims.

## 2026-12-15 · Correction: P02-T04 page and bank, after the independent review · project/p02/p02-t04-python-fundamentals.html, project/p02/p02-t04-python-fundamentals-questions.html

The fixes for every P02-T04 finding in `claude/p02_review_t01-t05.md` are applied, and the page was rebuilt from `labs/p02-t04/`. The page's SHA-256 is now `9704a244b58cbc4d091cd76b8c05ff91f80984996c6474e3f41a16ad19ca100b`, with 4,582 prose words (`tools/wordcount.py`); the old SHA-256 began `d2fd7904`. The bank's SHA-256 is now `b4cb49051a329f7d0676e4deb210ea1def132d34bca6ad7050f5f0a8066fa971`: 193 questions (Recall 156, Applied 24, Judgement 13), up from 186. Seed 2026121504; positions A–D 49/48/48/48; no correct option longer than the longest distractor by more than 3 characters; the keyboard run passes at 1440 px, at 390 px, and with storage blocked.

Lab and captures, all re-run in `python:3.15-slim` (Python 3.15.3):
- `lab/money.py` now shows a loop adding 0.1 ten times (0.9999999999999999) against `sum()` (1.0), `round(1.005, 2)` = 1.0, Decimal 1.005 half up = 1.01, Decimal 0.125 with the default rounding (0.12) and half up (0.13). Captures c02 to c05 were replaced. c01 and c06 are unchanged.
- `usage.py`: average quantized with `ROUND_HALF_UP` named; litres shown to 3 decimal places ("472.345", "560.000") through `disable_numparse=True`.
- `readings_sample.csv` (lab and key): replacement-meter row `40012346,RV26000009,350,2026-12-01T10:00:00Z` added. In c07, "6 of 10 rows invalid" → "6 of 11 rows invalid".

Page (Section 01):
- The start command sets `PATH` (glossed). `PIP_DISABLE_PIP_VERSION_CHECK=1` is explained.
- The c02 markers and their table were rewritten for the new capture (10 markers). ROUND_HALF_EVEN is named as the default, and the 28-digit division precision is added.
- "comparing naive and aware raises an error" → ordering raises an error; equality is simply False.
- pylock: PEP 751; `pip lock` since pip 25.1 (2025); install from it since pip 26.1 (April 2026).
- `pip freeze` "without hashes, does not check the files". The lock paragraph now points back to P02-T01.
- c05 and c06 markers were corrected. c06 marker 3: "links packages from its cache" → "already downloaded and unpacked … copied them (UV_LINK_MODE=copy)".
- Compare table: `pip install --require-hashes -r requirements.txt` in a venv.

Page (Sections 02 to 12):
- S02: "(P02-T11 builds one)" → "(P02-T11 adds a feature to rvw-tools with an AI assistant)".
- S03: the Python-version question now points back to P02-T01.
- ex-bill: "With floats, the same sum is 27.744300000000003 before rounding" → "With floats this sum happens to print as 27.7443, but adding the 30 daily standing charges one at a time first gives 27.74430000000001 … round(1.005, 2) gives 1.0". This was verified in the image.
- S09: "software, including language runtimes" → "software, including interpreters such as Python and the libraries a service uses".
- S10:
  - Step 1 adds `uv sync` and `uv run python -m rvw_tools.check readings_sample.csv`.
  - Step 3 adds the replacement-meter rule: compare by `meter_serial`, never by account.
  - The sample is stated to be separate from the generated data set.
- S11 Insurance: "Python version past end of support" → "quantize without a rounding rule (half to even against the policy's half up)".
- S11 Higher education: "libraries never recorded" → "a deleted cell's hidden state".
- S12: "Floats are fine for money if you round at the end" → "pip freeze lists only the packages my code imports". "Type hints make Python check types when the program runs" → "A virtual environment has to be activated before it can be used".

Bank:
- Q107: "What sets .python-version in a uv project?" / "uv python pin" → "Which command wrote .python-version in the uv capture?" / "uv init".
- Q113: key "It links packages from its cache" → "Its cache already held the unpacked packages".
- Q146: "released in October 2026 … October 2031" → "due in October 2027 … service starts March 2028 … About 4½ years". This also corrects the earlier log's claim that Q146's figures differed from the page's.
- Q30: "compares" → "orders (<)".
- Q98: explanation changed to cover pip 25.1 and 26.1.
- The sample-file question: "ten" → "eleven".
- The insurance and university scenario questions and the notebook judgement question were rewritten to match the new scenarios.
- Seven questions added: `PATH` in the start command, the default rounding rule, Decimal 2.345 at default rounding (2.34, verified), the ten-0.1 loop, the replacement-meter rule, and the two new misconceptions.

## 2026-12-15 · Correction: P02-T05 page and bank, after the independent review · project/p02/p02-t05-data-formats.html, project/p02/p02-t05-data-formats-questions.html

The fixes for every P02-T05 finding in `claude/p02_review_t01-t05.md` are applied, together with the cross-file findings that touch P02-T05 (X-M5, X-M6, X-m2, X-m3, X-m4, X-m10, X-m13). The decisions the learner took on 15 December are applied: E+ notation for 13-digit barcodes, and lost leading zeros for accounts. The page was rebuilt from `labs/p02-t05/`. Its SHA-256 is now `56b571a26e353e0bc417356cbad521beae3abf3f0e1730fa880332c814d5cb41`, with 4,712 prose words; the old SHA-256 began `5220ab87`. The bank's SHA-256 is now `2d891f5383d6083730ae6a7155625a6ea1fcb6f1b112bd631dc2ad89273527a5`: 187 questions (Recall 152, Applied 22, Judgement 13), up from 174. Seed 2026121505; positions A–D 47/47/47/46; no correct option longer than the longest distractor by more than 3 characters; the keyboard run passes at 1440 px, at 390 px, and with storage blocked.

Correction to the log entry "P02-T05 topic page": "4,305 prose words" → "4,299 prose words" (review X-m7; the figure for the page as it then stood).

Lab and captures:
- `json_traps.py` and `big.json`: `reading_id` → `partner_ref`. Two lines were added: `json.loads` reading NaN, and the 4,300-digit limit.
- `capture_node.sh` also prints `JSON.parse("9007199254740994")`, which arrives exact.
- `project_readings.csv`, `key/readings.csv` and `readings.xml`: RV22000001's reading at 118,200 is dated `2026-11-01T09:00:00Z`, which matches P02-T04.
- c01, c02 and c08 were re-run and replaced. c00 and c03 to c07 were re-run and are byte-identical. c09 is unchanged.

Page:
- C1: c02 marker 2 "The last number printed is the largest whole number JavaScript can hold exactly" → "The next number printed is Number.MAX_SAFE_INTEGER, 2^53 − 1: the largest whole number up to which every whole number can be held exactly. Above it some are skipped …".
- C2, X-M6: misconception 1 "JSON numbers are integers or floats, as in Python." → "The order of keys in a JSON object is part of the data."
- C3: `f-norway` "yes, no, on, off, y and n, in any case" → "yes, no, true, false, on and off, in lower case, Title case or UPPER case (the YAML 1.1 specification adds y and n, though PyYAML does not)". c03 marker 1 was changed to match.
- M1: §04 step 1 "40012345 in yesterday's file and 4.00123E+07" → "0040012345 in yesterday's file and 40012345", in the partner's own 10-digit padded file. Step 2's pattern `^4[0-9]{7}$` → `^004[0-9]{7}$`. §01 Excel: "turns numbers longer than 15 digits into scientific notation" → "shows numbers of 12 or more digits in scientific notation, keeps only 15 significant digits of longer numbers".
- M2: Converting gains the YAML-version sentence: "A YAML 1.2 writer such as ruamel.yaml leaves NO and off unquoted …".
- M3, X-m3: c01 and c02 use `partner_ref`. `f-precision` is now about the billing partner's payment references. §01 says RVW's own `reading_id` is a UUID string, and notes Node.js 26's `context.source`.
- M4: `site.yaml`, `yaml_anchor.yaml`, `readings.xml`, `xxe.xml`, `reading.schema.json` and `readings.xsd` are shown beside their captures. §10 points to them.
- M5, X-M5:
  - `f-zeros` "Some accounts stop matching after a file was 'just checked'" → `f-codes` "Meter location codes turn into dates" (MAR10 → 10 March; pattern check; switching off "Convert continuous letters and numbers to a date").
  - The retail scenario keeps the 5.01E+12 barcodes. Its lesson changes to a match-rate control on bulk uploads.
- M6: spec row 1 "CSV per RFC 4180 …" → "CSV with RFC 4180's quoting rules (…), but with LF line endings". §01 says `csv.writer` writes CRLF unless given `lineterminator="\n"`.
- m1–m15:
  - RFC 8259's IEEE 754 guidance.
  - `yaml.load` and its Loader, in §01 and §08.
  - c01 markers 7–8 (NaN read; 4,300 digits). c02 marker 3 "has no limit" → "has no fixed size".
  - "leave Python's defaults … deliberately set" → "set ensure_ascii and allow_nan deliberately rather than relying on Python's defaults".
  - `f-dates`: "read wrongly, and the rest are rejected or read correctly by luck" → "swapped, unless day and month are equal; dates with a day above 12 are rejected".
  - BOM cell "a phantom first column" → "a first column name that no longer matches".
  - CSV injection: tab and carriage return added; OWASP named; the single quote's weakness stated.
  - RFC 4180 "publishes internet standards … must be wrapped" → "an informational document … records common practice … should be wrapped".
  - Merge key marked YAML 1.1. Anchors "expanded into copies" → "expanded into copies when converted to another format". ruamel.yaml dates as an extension.
  - Needs line adds jsonschema and lxml.
  - c07 marker 2 comma. The `Z$` and `"format": "date-time"` note.
  - DTD and `cat -A` explained. lxml "Recent lxml versions" → "since version 5.0 for its parser, and since 6.1.0, April 2026, for iterparse".
- Judgement calls and cross-file items:
  - The compression figures are noted as from uniform sample data with synthetic serials.
  - "the strongest schema language of the four" → "a mature, typed schema language".
  - "P03 uses them" → "P03-T06 meets Parquet in analytics platforms, and P09-T13 meets Avro with schema registries".
  - The CSV misconception adds "(P01-T02 covered the encoding half)".
  - §04's flow table says "Tens of thousands of flat records a day (the lab's file holds 50,000)".

Bank:
- Q37 and Q50 explanations (C3).
- Q75 "Which document specifies CSV?" → "Which IETF document describes CSV?".
- Q84 rewritten on why the single quote is weak.
- Q91 key adds tab.
- Q105 stem adds "to JSON".
- Q111 explanation → P09-T13.
- Q132 and Q133: key "4.00123E+07" → "40012345", where the agreed padded form is 0040012345.
- Q147–Q149 moved to `f-codes` and rewritten.
- Q175 rewritten for the new misconception.
- 13 questions were added: MAX_SAFE_INTEGER, 9007199254740994 in Node.js, `json.loads` and NaN, the 4,300-digit limit, RFC 8259, PyYAML and `n`, `yaml.load` without a Loader, YAML 1.2 writer to 1.1 reader, lxml 6.1.0 and `iterparse`, `csv.writer`'s CRLF, Excel's 12-digit threshold, `"format": "date-time"`, and the retailer's match-rate control.

Register changes for this topic (C3 "(any case)", lxml boundaries, `yaml.load`) are made in the register pass that follows.

## 2026-12-15 · Correction: P02-T02 page and bank, after the independent review · project/p02/p02-t02-git-and-collaborative-development.html, project/p02/p02-t02-git-and-collaborative-development-questions.html

The fixes for every P02-T02 finding in `claude/p02_review_t01-t05.md`, and for cross-file X-M9 and X-m1, are applied. The learner's decision of 15 December is applied: disclose the first GitHub run on the page. The page was rebuilt from `labs/p02-t02/`; no capture was re-run. Its SHA-256 is now `33ad943022fa9bd0b3f42c4d858912520f32cd71d117efcb9bfdbeb164c71e96`, with 4,740 prose words; the old SHA-256 began `70f02dd1`. The bank's SHA-256 is now `57d1f3242cbcfaea8a6a2daa5b1fbe2ce1c00431d6629ce4cd7a5d3ea679e5ae`: 143 questions (Recall 114, Applied 18, Judgement 11), up from 135. Seed 2026121502; positions A–D 36/36/36/35; no correct option longer than the longest distractor by more than 3 characters; the keyboard run passes at 1440 px, at 390 px, and with storage blocked.

Page:
- C1: "kept for 90 days by default, so a commit "lost" to a reset can be found" → "kept by default for 90 days, but only 30 days for entries whose commits are no longer on any branch, which is the case for a commit "lost" to a reset".
- C2: `f-tracked`: "git check-ignore -v .env confirms the rule exists" → "git check-ignore -v --no-index .env confirms the rule exists (without --no-index it says nothing about a tracked file)".
- C3: `f-resolve` confirm: "git log -p on the file … git show on the merge commit shows them removed" → `git log --full-history -p`; `git show --remerge-diff` or `git diff <merge>^2 <merge>`; plain `git show` shows nothing for a side taken whole.
- M1: `git pull` now says it rebases (`pull.rebase true`) or merges (`false`), and stops and asks if neither is set and both sides moved.
- M2: `f-force` "git reflog in the force-pusher's clone shows the push; the remote's branch history jumps" → "git reflog show origin/main … shows "update by push" …; on GitHub, the repository's Activity view … records a force push".
- M3: new paragraph before c13 disclosing the first run: the refused API call, the direct `DEBUG = True` push, PR 1 merged unreviewed, the repair through PR 2 (`8549f2c`), and the owner then setting the rule in Settings. c14 marker 5 "before main was protected" → "before the rule was in place (see above)".
- M4: the c13 header and paragraph state that `a145ec2` and `4658e48` were committed between the commands shown (`4658e48` is `8549f2c` reworded with `--amend`). Marker 3 was extended to match.
- M5: the review comment "the API reports m³ to three places; … as the data model says" → "RVW's data model keeps quantities as whole litres and shows m³ only for display … integer litres per day, or a Decimal". A sentence was added after the conflict paragraph: the hard limits are the lab's early rule; RVW's agreed rule flags unusual use and treats a replaced meter as a new serial (P02-T04).
- M7: c05 marker 2 adds "git status --short shows the same as UU validate.py".
- m1: "(Section 03)" → "(Pull requests and code review, Section 01)".
- m2: Git 3.0 sentence adds the 2.99 LTS, attributes the plan to Git's developers, and notes that Git's documentation gives no date.
- m3: "41 bytes" is qualified to Git's current default storage, with a note on reftable.
- m4: ".gitattributes: P01-T02 showed why * text=auto eol=lf …" → "P01-T02 showed why line endings must be fixed (*.sh text eol=lf there); rvw-tools carries the wider * text=auto eol=lf …".
- m5: the `.env` untracking warning added.
- m6: c08 marker 2 "The remote refused it" → "Git refused to send it … (compare [remote rejected] …)".
- m7: "(files were created or edited between the commands shown)" added to the headers of c03, c04, c06 and c07.
- m8: "add .env handling as in the README" → "keep any local value in .env, which .gitignore already excludes".
- m9: "Git 2.53's merge strategy" → "Git's default merge strategy (since 2.34)".
- m10: Cyber Essentials glossed. P02-T02 is added to the register row's Used in during the register pass.
- m11: `for-each-ref` gains `--format='%(committerdate:relative) %(refname:short)'`.
- m12: "; The captures" → ". The captures".
- m14: `labs/p02-t02/README.md` now states the rule the builder actually applies: every carriage return becomes a line break.
- m15: image `gitlab-p02` → `p02-git`.
- m16: "(GitHub Pro for a personal account)" added.
- Judgement calls taken:
  - "(Git already detects the known collision attack)".
  - `--force-if-includes` in `f-force` prevention.
  - "or a ruleset, GitHub's newer form of the same controls".
  - The utilities scenario is now a "service reservoir level alarm (a treated-water store)", which fits the DWI.
  - The owner's account name stays, since it is the owner's own public repository.
- X-M9: "(P02-T07)" → "(P07-T06)" for the secret scanner.
- X-m1: "37 replacements last month" → "about 900 replacements last month".
- X-m9: `page.py` now puts its own folder first on Python's import path, as T04's and T05's do.

Bank:
- C1: Q46 "30 days ago … Yes, entries are kept for 90 days" → "20 days ago … Yes: unreachable entries last 30 days".
- C2: Q110 stem adds `--no-index`.
- M1: Q50 explanation changed to match the page.
- M6:
  - Q20 "How many hexadecimal characters name a commit in a SHA-256 repository? 64" → "… shortened to 12 hexadecimal characters. How many bits …? 48".
  - Q22 "How many bytes is the file …? 41" → "30 local branches as loose files … About 1,230".
  - Q38 `d649cca` → invented `4e1a2b0`.
  - This also corrects the T02 bank log entry, which listed the 64-character and 41-byte questions as Applied numbers that differ from the page; they did not.
- M7: Q36 "UU" relabelled Recall, with the explanation pointing to the conflict capture.
- m13: Q51 distractor "When the pusher has write access" → "When the pushed branch has fewer commits than the remote's".
- Eight questions added: the 90-day reflog window, `git pull` with nothing set, `[rejected]` against `[remote rejected]`, `git reflog show origin/main`, `--force-if-includes`, `--remerge-diff`, history simplification, and `git rm --cached` deleting colleagues' `.env`.

Still open: GitHub pull request 3 in `rvw-tools` remains open, because no second account can approve it.

## 2026-12-15 · Correction: P02-T01 page and bank, after the independent review · project/p02/p02-t01-programs-languages-and-runtimes.html, project/p02/p02-t01-programs-languages-and-runtimes-questions.html

The fixes for every P02-T01 finding in `claude/p02_review_t01-t05.md` are applied, together with cross-file X-M1, X-M2 and X-m9. The page was rebuilt from `labs/p02-t01/`; no capture was re-run. Its SHA-256 is now `2721b6c405f37dbea640689571909b79171cd6a2ac57db9050cfba512960c22b`, with 5,393 prose words; the old SHA-256 began `8140145b`. The bank's SHA-256 is now `9b2081586ef34a030f4a8f3cb8642486edc54dba34670e7cf53575ff55d13f20`: 158 questions (Recall 121, Applied 22, Judgement 15), up from 149. Seed 2026121501; the template is the P02-T04 bank, because a T02 template trips the tool's "template id left in output" check through the legitimate next-topic link. Positions A–D 40/40/39/39; no correct option longer than the longest distractor by more than 3 characters; the keyboard run passes at 1440 px, at 390 px, and with storage blocked.

Correction to the log entry "P02-T01 topic page": "15 marker tables" → "16 marker tables" (X-m8; the PetClinic block added one). The c09 capture (`docker stats` after 2,000 requests each) came from a separate run of the four containers made during the first build. Its command line was not recorded beyond what the capture shows; the page caption now says it is a separate run.

Page:
- C1, Oracle JDK:
  - §01 "Oracle JDK, needs a paid subscription for most commercial use (Section 09)" → "is free for production use only under its current no-fee licence (Java 25 until September 2028); older Oracle JDK lines, such as 8, 11, and 17 and 21 updates after their free period, need a paid subscription for commercial use (Section 07)".
  - §05 "Oracle JDK is not" → "Oracle JDK is free only for its current LTS and only until a published date …".
  - §07 assumption → "the Oracle JDK that was free when installed stays free". The damage now names Java 8, 11, 17 (from 17.0.13) and 21 (from 21.0.13).
  - §09 "Oracle JDK on a 1,500-employee organisation costs" → "Oracle JDK 17 or 21 updates for a 1,500-employee organisation cost".
  - The register row for the licence terms is added in the register pass.
- M1, X-M1: `f-cold` "Callers time out when a Java service scales up from zero" → `f-probe` "A Spring Boot service restarts in a loop at half a CPU" (a liveness probe that gives up at about 6 s against a start of about 9 s at 0.5 vCPU; fix with a startup probe). It points to P01-T04's scenario for scale-to-zero and to P01-T14 for health checks.
- M2: §02 "the libraries that must be patched within the 14 days allowed by Cyber Essentials" → "the runtime that must be patched within 14 days of a critical or high-risk fix …, and the libraries that need the same discipline even where the scheme does not reach them". §09 "a dependency that cannot be updated within 14 days is a finding too" → bespoke code and its bundled libraries are out of scope and need their own policy (P07-T06).
- M3: "as every Dockerfile in the lab does" → "as the Java, .NET and Node.js Dockerfiles in the lab do (the Python one … pip stays in the image); P07-T07 builds images properly" (also the judgement call to point to P07-T07). This also corrects the claim in the T01 page log entry that "Every Dockerfile has a build stage and a runtime-only stage".
- M4:
  - "both mostly JIT compilation" → "the cost of running code for the first time: classes loaded and initialised, and code interpreted before the JIT has compiled it".
  - The GC paragraph now says the 41 ms 99th percentile cannot be told apart from warm-up without `-Xlog:gc`.
- M5:
  - The lock-file definition adds that a requirements.txt with no hashes pins versions without checking the files.
  - Python row: "requirements.txt with exact pins, or uv.lock" → "requirements.txt from pip-compile --generate-hashes (pip-tools), uv.lock, or the standard pylock.toml (PEP 751; pip lock, experimental in pip 26)".
  - Manifest: "requirements.in for pip-tools".
- M7: ADR-021 "Measured start to first answer 0.58 s and 39 MiB: fits 0.25 vCPU and 0.5 GiB" → "Measured at 1 CPU: start 0.58 s, 39 MiB. Memory fits 0.5 GiB; start-up at 0.25 vCPU to be re-measured before go-live …". Consequences add "Re-measure start-up at 0.25 vCPU". Marker 2 was rewritten.
- m1: start medians are now rounded half up from the decimal text, so Node.js shows "0.30 s" in both tables (was "0.29 s" in the hosting table).
- m2: "24 × £21.23 … 24 × £42.45" → "24 × £21.226 … 24 × £42.452".
- m3: a PetClinic marker 6 on "23" says 21 direct dependencies, plus two inside the Checkstyle plugin.
- m4: "Steps 1 and 3–6" → "Steps 1–6"; "The build and run below" → "above".
- m5: "a fourth ecosystem" → "a third ecosystem".
- m6: the stack-sprawl sentence is rewritten around monthly patch releases.
- m7: the .NET GC marker adds "With one CPU, as in this lab, .NET uses the workstation collector whatever this says".
- m8: the `Urls` precedence explained; an `ASPNETCORE_URLS` environment variable would still override the file.
- m9: c09 caption.
- m10: OpenJDK, YAML, `-Xmx`, Spring Boot Actuator and the Classpath Exception glossed. `f-oom` points to P01-T01.
- m12: ADR context "for 50,000 accounts" → "for RVW's 1.9 million customers (the lab uses a 50,000-account sample)"; the peak is marked as an assumption.
- m13: ReadyToRun "save the JIT's work between runs" → "do some of the JIT's work in advance: … .NET's ReadyToRun, compiled at publish time".
- X-M2: the utilities scenario "Four times the CPU and no faster" → "Eight threads and one busy CPU". The first reading is now eight threads, with CPU stuck at 25% on four vCPUs. The lesson builds explicitly on P01-T01: threads help waiting, not computation, in CPython.
- Judgement call: the "Java is slow" misconception now says warm requests were within a fraction of a millisecond, and that the computation claim was not measured here.
- X-m9: `page.py` puts its own folder first on Python's import path.

Bank:
- C1: Q26 and Q111 explanations.
- M4: Q74 key "JIT compilation during warm-up" → "Running first-use code before it is compiled". The Q85 explanation is qualified.
- M1: Q115 and Q116 moved to `f-probe` and rewritten.
- M2: Q131 "a library" → "the runtime on an in-scope server".
- M6: Q132 key "Remove it from scope" → "Remove it from in-scope devices"; distractor "Isolate it on its own network" → "Keep it, if a support contract is planned".
- Duplicate points: Q145 now tests what Python lacks (a build step and a type check). Q146 now tests that input must be validated at run time.
- Nine questions added: Oracle JDK 25's free period, JDK 21.0.13, requirements.txt without hashes, `pylock.toml`, workstation GC on one CPU, ReadyToRun at publish time, bespoke code outside Cyber Essentials, the 25% CPU sign, and the ADR's 1-CPU figure.

## 2026-12-15 · Correction: P02-T03 page and bank, after the independent review · project/p02/p02-t03-delivery-lifecycles-and-agile-working.html, project/p02/p02-t03-delivery-lifecycles-and-agile-working-questions.html

The fixes for every P02-T03 finding in `claude/p02_review_t01-t05.md` are applied. T03-C1 is treated as major, as the learner decided on 15 December. The page was rebuilt from `labs/p02-t03/`; capture c01 is unchanged. Its SHA-256 is now `33597cd5547f6c914faca9ae7fd04bbe8713e674785ed1a3ba77be948638b77a`, with 5,048 prose words; the old SHA-256 began `c09ef253`. The bank's SHA-256 is now `51c42e70aba324c15e49797da4a938da4cd1109aaab66d9b9fffd73c022984e2`: 181 questions (Recall 151, Applied 19, Judgement 11). Three overlapping questions were dropped and six added, so the count moves from 178 to 181. Seed 2026121503; positions A–D 46/45/45/45; no correct option longer than the longest distractor by more than 3 characters; the keyboard run passes at 1440 px, at 390 px, and with storage blocked.

Corrections to the log entry "P02-T03 topic page":
- Scope line "(Royce, 1970)" → "(usually traced to Royce, 1970, whose paper never uses the word "waterfall")".
- Defer list "threat modelling (P04)" → "threat modelling (P06-T04)".

Page:
- C1: "The name comes from a 1970 paper by Winston Royce, which, often forgotten, described the pure sequence as risky" → "The model is usually traced to a 1970 paper by Winston Royce, which never uses the word "waterfall" (the name came later) and, often forgotten, described the pure sequence as risky".
- M1: definition of workflow "the states between, and the policies for moving between them" → "the states between, how WIP will be controlled, the policies for moving between states, and a service level expectation". "A team can also publish a service level expectation" → "The definition of workflow also includes a service level expectation".
- M2: §09 "Given a reading 100 times the previous one, Then it is held for review" → "Given I am signed in as the customer for account 40012345, When I submit a reading for a meter that is not on my account, Then it is refused and the attempt is logged".
- M3: "(working out how it could be attacked, P04)" → "(…, P06-T04)".
- M4: §01 Estimation adds "when a size falls between two numbers, teams usually pick the larger, because the uncertainty is the reason it does not fit".
- M5: misconception 2 reality "… Converting them to hours, or comparing teams by them, turns them into a target and inflates them." → "… a 5 for one person may take a day and for another a week, and an uncertain 3 may take longer than a well-understood 5. Duration comes from the team's throughput, not from the points."
- m1: "Two days of the spike" → "Three days of the spike".
- m2: Little's law adds "(met in P01-T01 for disk queues)". Judgement call: the practical conditions were added, with the lab's 48 arrivals against 50 departures and WIP 27 → 24.
- m3: point 9 "that" → "which".
- m4: timebox sentence → "the planning, review and retrospective timeboxes are usually shorter for shorter sprints".
- m5: c01 marker 2 adds "(50 ÷ 8 = 6.25 exactly; Python prints it as 6.2)".
- m9: the SAFe column says "then iterations (SAFe's word for sprints)" and "within teams' iterations".
- m10:
  - "the new meter's first readings are rejected as impossibly low" → "a new meter's first reading can be rejected as impossibly low and sent to manual review".
  - Story 2 "As the billing system" → "As a billing officer".
  - Product Goal and Product Management glossed.
- Judgement calls taken:
  - The anti-pattern "Framework first" moves from 30 people (60 person-days) to a 120-person group adopting the portfolio layer before its trains run well (240 person-days).
  - Project step 4 points to the validation rules in `rvw_data_model.md`.
  - Leak-alert scenario 2's When → "the old meter's last reading and the new meter's first are both on my account".
  - The Scrum Guide paragraph says the 2025 Expansion Pack is not the official guide.

Bank:
- M4: Q83 "about twice as big, with more uncertainty" → "about two and a half times as big"; the key stays 8, and the explanation cites the new rule.
- m6: Q21 distractor "Everyone except testers and designers" → "Only people with 'developer' in their job title". Q96 distractor "The path from development to production" → "The budget set aside for technical debt".
- m7: Q114 (cycle time), Q138 (Kanban for varied requests) and Q178 (points to hours) dropped.
- Q7 explanation adds that the paper never uses the word.
- Six questions added: Royce and the word, WIP control and the SLE in the definition of workflow, Little's law's conditions, P06-T04 for threat modelling, what makes an abuse case, and duration from throughput.

Register date corrections for this topic (review m8) are made in the register pass.

## 2026-12-15 · Correction: register, plan, data model, estate, meta descriptions and kit script, after the independent review · volatile_facts.html, claude/p02_build_plan.md, claude/rvw_data_model.md, claude/rvw_estate.md, project/p02/ (five topic pages), tools/start_docker.sh

This entry closes the register and cross-file findings of `claude/p02_review_t01-t05.md`. The changes are made by `labs/p02-review/apply_register.py`, where each replacement must match once.

Register (`volatile_facts.html`): 206 → 208 rows; 193 → 195 verified, 1 assumption, 12 to verify.
- **New row "Oracle JDK licence terms"** (T01-C1): JDK 25 under NFTC to September 2028; JDK 21 from 21.0.13 and JDK 17 from 17.0.13 under the OTN licence. Checked today against Oracle's Java SE Licensing FAQ.
- **New row "Python code-quality tools"** (T04-M8): Ruff 0.17.7 (lab image), mypy 2.4.1 (PyPI, 28 October 2026, checked today), setuptools 84.2.1.
- **Git lab tools** (T02-C1): adds the 30-day `gc.reflogExpireUnreachable` window.
- **Cyber Essentials** (T01-M2, T02-m10, T04-M8): the 14-day rule now states its CVSS and severity conditions, and says bespoke web-application components are out of scope. Used in adds P02-T02 and P02-T04.
- **Used in, dates and flags** (X-M10, X-m14):
  - D-series prices adds P02-T01.
  - Official runtime images adds P02-T03, P02-T04 and P02-T05.
  - Docker's Last checked "1 Dec 2026" → "15 Dec 2026".
  - The two Docker network flags now read "recheck due": P02 runs on 29.10.1 but did not exercise them.
- **YAML** (T05-C3, T05-m2): "(any case)" → "(lower, Title or UPPER case; PyYAML does not treat y/n as booleans …)". Adds `yaml.load`'s required Loader, and ruamel.yaml writing `NO` unquoted.
- **XML** (T05-m15): adds lxml 5.0's parser default and 6.1.0 for `iterparse` (CVE-2026-41066, 22 April 2026), with sources.
- **GOV.UK** (T03-m8): "14 July 2026: GDS announced" → "2 July 2026 (GDS blog; reported by Civil Service World 14 July)"; GDS blog source added.
- **SAFe** (T03-m8): "released 23 June 2026" → "unveiled 16 June 2026 (blog 23 June)".
- **Python** (T04-M8): "3.14 in bugfix" → "3.14 in bugfix, supported to October 2030".
- **pip** (T04-M8, T04-m1): `pylock.toml` history corrected (`pip lock` in 25.1, April 2025; installing in 26.1, April 2026). pip 26.3's PyPI provenance attestations noted.
- **Lab tools in the Ubuntu 26.04 archive** (X-m17): "procps-ng 4.0.4 (4.0.6)" → "(4.0.7, 12 August 2026, checked 15 Dec 2026)".

Plan, data model and estate:
- `claude/p02_build_plan.md` §1 records the carry-overs as of today. Closed: PAGE/KEY, T06 `c-plan` and procps-ng. Open: the critique thresholds in the syllabus, the managed-disk price row, the Welsh toolkit priority and the AWS WAF 2027 fees. §5.1 "`reading_m3`: decimal, 3 places" → "`register_litres`: integer litres, shown as m³ to 3 places" (X-m15).
- `claude/rvw_data_model.md` sample-data section (X-m4) notes three things: pages may use later-dated samples, 40012345 pairs with RV23104567, and large size-test files may use synthetic serials.
- `claude/rvw_estate.md` adds "about 900 meter replacements a month" (X-m1).

Pages (X-m6): the five P02 meta descriptions change from "Solution Architecture · P02-T0n … · Phase 02 Software Engineering for Architects · Working tier" to "Solution Architecture · Topic page · P02-T0n … · template v1.3-SA", which matches P01 and the template. Nothing else changed: each page differs from today's corrected build only in that line, and word counts are unchanged. New SHA-256s:
- P02-T01: `39605c27b5e941653974a7d6937390f80e436c642a7505b3eb8bff4a5144e8aa`
- P02-T02: `1f5c9b51ed98a1bc3cc75b3633f94096ada53914abff8cd1a967ec3a22ee5b51`
- P02-T03: `67f83656a1319d8d96ab071be89aab8a5b4f0ef52292806ceff635e7a3e6fc49`
- P02-T04: `6a0984d32cd8da510e5704255a26b560e82955eed681e388fc4ae49f30207ac2`
- P02-T05: `7ecaae6364340dca30f686d0a273a351b4e4b65b6af37ec576fe940e1780f876`

These supersede the page hashes in today's five correction entries. The banks are unchanged.

Kit (X-m9): `tools/start_docker.sh` now starts `dockerd` with `setsid nohup … < /dev/null &` and `disown`, which closes the open item from the T05 page entry. T01's and T02's `page.py` were corrected in their own entries.

Left as they are, by decision or for later:
- RVW-203's overlap with the T02 and T04 reviews is deferred to the phase outputs (the learner's decision, 15 Dec 2026).
- The cross-file judgement calls are recorded for the phase outputs: break-fix candidates that now duplicate page cards, the `RVWT-` backlog prefix, ADR numbering, the hero-chip hue and the bank layer mix.
- GitHub pull request 3 in `rvw-tools` stays open.

## 2026-12-16 · P02-T06 topic page · `p02-t06-calling-apis-from-code.html`

- **Scope of this session:** the topic page only, at the learner's request ("content file only"). The question bank and the register rows are the next steps and are not started.
- **Template and length:** template v1.3-SA, phase hue 262. Sections 01–12, ending at Common misconceptions; no build footer. 4,471 prose words (`tools/wordcount.py`; first full draft 3,993, then four paragraphs added to Section 01). Hero estimate ≈ 3.5 h. Prerequisites P02-T04, P02-T05, P01-T08, P01-T09, P01-T12 and P01-T13 (build plan §6). Next topic P02-T07.
- **Scope (build plan §6, all items):**
  - HTTP clients in Python: httpx throughout; requests and `urllib` named where they differ (no default timeout; requests follows redirects, httpx does not).
  - Sessions and connection reuse (`httpx.Client`); `AsyncClient` and concurrency limits at a paragraph.
  - Credentials in code: API key header and bearer token, from the environment, never in URLs or logs; `User-Agent`, `Accept`, `json=`.
  - Timeouts: connect, read, write and pool; httpx's 5 s defaults; a total deadline by streaming.
  - Retries: the P01-T12 contract applied in code, exponential backoff with full jitter, `Retry-After` (seconds or HTTP date), idempotency keys reused across attempts, a retry budget.
  - Pagination: offset, page number, cursor and `Link` header; the first-page bug; drift under offset paging.
  - Error handling: `raise_for_status`, the httpx exception hierarchy, problem details, a truncated body.
  - Rate limits from the client: 429 and `Retry-After`, pacing, the IETF RateLimit draft.
  - Request IDs: an event hook that sends and logs `X-Request-ID`; what to log and not log.
- **Not repeated:** P01-T12's retry contract, `Retry-After`, idempotency keys and the timeout chain are applied and linked; P01-T08's connection costs and pooled-idle card are linked, not restated.
- **Defer:** OAuth flows (P06), circuit breakers and resilience patterns (P08), traces (P07), tests of the client (P02-T07), secret stores and managed identity (P04-T11, P04-T07).
- **Sections:**
  - Worked examples: sizing the billing partner's bulk read (2,000,000 readings: 12.3 min with reuse, 20.3 min without, 33.3 min at a 10 requests/s limit; illustrative 12 ms round trip from P01-T08 and 25 ms a page); fitting retries inside a 20 s deadline (23.5 s worst case → 13.5 s), with the one diagram; reviewing an invented supplier client (five findings).
  - Decision: six steps, with the backoff totals (4 attempts: worst 3.5 s, average 1.75 s; 6 attempts: 15.5 s).
  - Failure cards: total time under a read timeout (`f-trickle`); first page only (`f-firstpage`); offset drift (`f-drift`); an error read as an empty result (`f-silent`); a budget spent on 429 (`f-429`).
  - Anti-patterns: every page at once; everything, every night; retry until it works.
  - Scenarios: logistics (a token that expired after 60 minutes); energy (a provider's page cap read as the end); local government (polling 900 gauges every 15 s: 5.2 million requests a day).
  - Five misconceptions.
- **Distinct from P01 and P02-T01 to T05:** checked against P01-T08 (pooled connections, open-call-close), P01-T09 ("retry three times", layered retries), P01-T12 (504 and work done anyway, retry storm ignoring `Retry-After`, the 502s when quiet, the 504 misconception) and P01-T15. Within the page, the first-page card was narrowed so that the energy scenario alone teaches "page length is not the end"; a first anti-patterns draft ("the library handles it") repeated two misconceptions and was replaced; the timeout misconception no longer restates `f-trickle`.
- **Lab (16 Dec 2026):**
  - The D2 mock, `labs/p02-t06/lab/mock/rvw_mock.py`, standard library only, in `python:3.15-slim` (digest `b70a7fb3…`) as container `rvw-mock` on network `p02t06`. 1,234 readings, accounts 40012000–40013233 on 1 December 2026, 300 litres a day (reading 41 of the data-model formula), synthetic serials except 40012345 → RV23104567, UUIDv7 `reading_id` from seeded bits.
  - Client: `python:3.15-slim` (Python 3.15.3) as uid 1001, venv from `requirements.in`: httpx 0.29.0 (26 November 2026), httpcore 1.0.9, anyio 4.16.0, certifi 2026.11.20, h11 0.16.0, idna 3.22. Docker Engine 29.10.1.
  - httpx 0.29.0 defaults read from the installed library: `Timeout(5.0)`, `Limits(max_connections=100, max_keepalive_connections=20, keepalive_expiry=5.0)`, `follow_redirects=False`, transport `retries=0`; `raise_for_status` raises on a 301.
- **Captures** (real, `labs/p02-t06/cap/`, from one pass of `capture_host.sh`, then c11 and c10 re-run after their rate limit was tightened):
  - c00 environment; c01 first call, 401 problem, missing variable; c02 20 calls with and without a client (20 against 1 connections, 0.236 against 0.075 s).
  - c03 hang with the default (ReadTimeout 5.1 s), with `timeout=None` (killed at 20 s, exit 124), connect timeout (3.1 s); c04 trickle (200 after 23.1 s under a 5 s read timeout) and the 8 s deadline.
  - c05 retries (two 503s then 200; 429 with `Retry-After: 3`; four attempts then give up; 422 not retried; POST replayed with the same idempotency key); c06 30 calls in an outage: 120 requests without a budget, 37 with.
  - c07 pagination: first page 50; cursor 25 requests; link 13; offset with five arrivals per page: 135 duplicates, 140 missed; cursor: none duplicated, 5 missed.
  - c08 errors: silent 0 readings and exit 0; checked 503 with problem and request ID; truncated last page (`RemoteProtocolError`). c09 request IDs in the client's and the mock's logs.
  - c10 the project's reference solution under a rate limit and a 503 (1,234 readings, 26 requests, 1 retry, 12 scheduled waits), an outage (exit 1, nothing written), no key (exit 2). c11 the same fetch with the first version of `retrying.py` (`key_v1/`), which gave up after seven pages.
- **Fixes and findings during capture:**
  - The first c02 run showed the shared client slower (0.871 against 0.320 s): the mock wrote headers and body separately, so each reused connection waited about 40 ms for a delayed ACK. The mock now sets `disable_nagle_algorithm`; all captures were re-run.
  - A connect timeout could not be shown against an unused address: the sandbox answered port 80 itself with 403 (`private_dest_ip`), and an internal network failed at once with "Network is unreachable". The mock now holds a listener on port 8081 whose queue is full, so connection attempts are ignored and the client's connect timeout decides.
  - The first version of `retrying.py` counted waits the server asked for (429 with `Retry-After`) against the retry budget, and the project's fetch gave up on a healthy, rate-limited API. Kept as c11 and failure card `f-429`; the module now exempts scheduled waits and counts them separately.
  - Mock: 429 given its own problem title; the `none` fault no longer appears in its log; the insert fault applies to both list endpoints; capture labels for the counting read ("check").
- **Project:** `rvw-tools fetch`, 75 minutes, £0 (the plan sets no time). The expected output is the real run of the reference solution in `labs/p02-t06/key/`. Lab 2 extends it (plan §7).
- **Optional real API:** the Environment Agency flood-monitoring API, named on the page as a place to practise: open data under the Open Government Licence, no registration, `_limit` and `_offset` paging (readings default 500 items, hard limit 10,000), checked today on its reference page. Not run: the page's captures come from the mock only.
- **Sources checked 16 Dec 2026:** PyPI for httpx, requests 2.34.2, httpcore, certifi, tenacity 9.2.1, anyio, h11 and idna; the IETF datatracker (draft-ietf-httpapi-ratelimit-headers-12, 20 November 2026, Internet-Draft); the Environment Agency flood-monitoring API reference.
- **Checks:**
  - First-use sweep in reading order. Fixed: HTTP and API (hero chips), TLS, URL, JSON, ID, UTC, RFC, OAuth 2.0, HTML, TCP, semaphore, idempotent, IETF, PDF (example reworded), watermark, UK GDPR.
  - The deadline example first used P01-T12's bill endpoint, whose own work takes up to 12 s, which would not leave the 20 s for the readings call; it now uses an account-summary endpoint.
  - Marker check by script: 20 code blocks, 15 marker tables, every marker in a table in order. Four source listings first carried markers with no table; those markers were removed. The c00 markers were renumbered into reading order.
  - Headless Chromium at 1440 px and 390 px: no script errors (fonts request only), no horizontal scroll, no duplicate ids, all anchors and sub-navigation ids resolve, no SVG overflow. The diagram was inspected and two labels moved.
  - `tools/check_layout.py`: 72 files, 0 problems. The page rebuilds byte for byte from `labs/p02-t06/` (SHA-256 `6161d6ca5848ea510d3d94b2cbd8f5fa98f9f03e44765264cb2bede6340a0748`).
- **Open:**
  - The question-bank link has no target until the bank is built; the next-topic link (P02-T07) has none until that page is built.
  - Register rows not yet applied: httpx 0.29.0 and its defaults, requests' lack of a default timeout, the RateLimit draft, the Environment Agency API as the optional real UK open-data API (plan §5.3), and "Used in" additions (Python, Docker, Official runtime images, and "Azure inter-region round-trip latency" for the 12 ms North Europe figure).
  - Independent review of P02-T06 to T11 after T11 (plan §8 step 4).
