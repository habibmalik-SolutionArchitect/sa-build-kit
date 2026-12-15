# P02-T01 build files

Everything used to build `project/p02/p02-t01-programs-languages-and-runtimes.html` (15 December 2026).

- `lab/`: the four hello-meter-reading services (Python, Java, .NET, Node.js) with their Dockerfiles, lock files, and `compile/` for the bytecode captures.
- `cap/`: raw capture files. `measure1.json` was a first full run; the page uses `measure2.json` (logs trimmed to the first 20 lines per image).
- `tools/measure.py`: start-up, latency and memory measurement, run on the Docker host.
- `build/`: `kit.py` (helpers; code blocks rendered from `cap/`), `s01.py` (Section 01), `s02.py` (Sections 02–12), `page.py` (assembly; takes CSS and scripts from the P01-T15 page), `calc.py` (figures).
  Rebuild: `cd build && P02T01_CAP=../cap/ P02T01_LAB=../lab/ python3 page.py` (writes to `/home/claude/p02t01/out/`).
- `render.py`: headless checks (duplicate ids, anchors, sub-navigation, horizontal scroll, SVG overflow) at 1440 and 390 px.
- `sbuild.sh`: build-sandbox detail only. It adds the session proxy's CA as a BuildKit secret and proxy build arguments; the learner's Dockerfiles are unchanged. Needs a truststore file that is not committed.
- `bank/questions.py`: the question bank's source (the correct option first; `tools/bankkit/bank.py` shuffles with seed 2026121501). `bank/bank_test.py`: keyboard run at 1440 px, 390 px and with storage blocked.
- `register/apply_register.py`: the P02-T01 changes to `volatile_facts.html`, each an exact replacement that must match once.
