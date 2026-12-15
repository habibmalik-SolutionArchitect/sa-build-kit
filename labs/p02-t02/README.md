# P02-T02 build files

Everything used to build `project/p02/p02-t02-git-and-collaborative-development.html` and its question bank (15 December 2026).

- `lab/Dockerfile`: the learner's Git workbench (ubuntu:26.04, `apt-get upgrade`, git, git-filter-repo). `Dockerfile.sandbox`: the build-sandbox variant (apt over HTTPS through the session proxy, CA as a BuildKit secret readable by apt's `_apt` user).
- `lab/capture.sh`: every capture on the page, run as `docker run --rm -v "$PWD/cap:/cap" -v "$PWD/lab:/lab:ro" p02t02lab bash /lab/capture.sh` (the `cap` folder must be writable by uid 1001). Fixed commit dates make the hashes repeatable.
- `lab/project/start.sh` and `project_run.sh`: the hands-on project's first commit (hash eff7ba7) and a run of its steps 3–8.
- `cap/`: raw captures. Carriage returns are rendered as a terminal shows them (text after the last `\r`).
- `build/`: `kit.py`, `s01.py` (Section 01), `s02.py` (Sections 02–12), `page.py`. Rebuild: `cd build && P02T02_CAP=../cap/ P02T02_LAB=../lab/ python3 page.py` (writes to `/home/claude/p02t02/out/`).
- `bank/questions.py`: the bank source (seed 2026121502 with `tools/bankkit/bank.py`, template the P02-T01 bank); `bank/bank_test.py`: keyboard runs.
- `register/apply_register.py`: the P02-T02 changes to `volatile_facts.html`.
