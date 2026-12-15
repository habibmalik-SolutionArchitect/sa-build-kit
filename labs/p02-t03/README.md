# P02-T03 build files

Everything used to build `project/p02/p02-t03-delivery-lifecycles-and-agile-working.html` (15 December 2026). The topic has no lab for the learner (build plan: no lab; a 45-minute story-writing project).

- `lab/gen_board.py`: makes `board.csv`, an illustrative, seeded export of the RVW integration team's board (not real data). `lab/flow.py`: flow measures and the Little's law check.
- `lab/capture.sh`: capture c01, run as `docker run --rm -v "$PWD/lab:/lab" -v "$PWD/cap:/cap" python:3.15-slim sh /lab/capture.sh` (Python 3.15.3).
- `cap/`: the raw capture.
- `build/`: `kit.py`, `s01.py` (Section 01), `s02.py` (Sections 02–12), `page.py`. Rebuild: `cd build && P02T03_CAP=../cap/ P02T03_LAB=../lab/ python3 page.py` (writes to `/home/claude/p02t03/out/`; change the path in `page.py` to build elsewhere).
- `render.py`: the headless Chromium check at 1440 px and 390 px.
- `register/apply_register.py`: the P02-T03 changes to `volatile_facts.html`.
- `bank/questions.py`: the bank source (seed 2026121503 with `tools/bankkit/bank.py`, template the P02-T02 bank). `bank/bank_test.py`: keyboard runs at 1440 px, 390 px and with storage blocked; it checks feedback links against the page named as its second argument.
