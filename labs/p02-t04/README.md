# P02-T04 build files

Everything used to build `project/p02/p02-t04-python-fundamentals.html` (15 December 2026).

- `lab/`: `tour.py` (types), `money.py` (float against Decimal), `rvw-tools/` (the `rvw_tools.usage` command and its `pyproject.toml`), `speed/requirements-big.txt` (the install-time comparison), `readings_sample.csv` (the project's sample file).
- `lab/capture.sh`: captures c01–c06. Run in `python:3.15-slim` (digest sha256:b70a7fb3…) as uid 1001, with a copy of `lab/` at `/work`, `cap/` at `/cap`, `HOME=/tmp/learner`, `PATH` including `$HOME/.local/bin`, and `UV_LINK_MODE=copy`. The build session also passed `HTTPS_PROXY`, `PIP_CERT`, `SSL_CERT_FILE` and `PIP_DISABLE_PIP_VERSION_CHECK=1` (build-environment details, not learner steps).
- `key/`: the reference solution to the hands-on project (`rvw_tools/check.py`) and `run_key.sh`, which produced capture c07. The page shows c07's output as the expected result, not the code.
- `cap/`: raw captures c01–c07.
- `build/`: `kit.py`, `s01.py` (Section 01), `s02.py` (Sections 02–12), `page.py`. Rebuild: `cd build && P02T04_CAP=../cap/ P02T04_LAB=../lab/ python3 page.py` (writes to `/home/claude/p02t04/out/`).
- `render.py`: the headless Chromium check at 1440 px and 390 px.
- `register/apply_register.py`: the P02-T04 changes to `volatile_facts.html`.
- `bank/questions.py`: the bank source (seed 2026121504 with `tools/bankkit/bank.py`, template the P02-T03 bank). `bank/bank_test.py`: keyboard runs at 1440 px, 390 px and with storage blocked.
