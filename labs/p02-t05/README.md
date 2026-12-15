# P02-T05 build files

Everything used to build `project/p02/p02-t05-data-formats.html` (15 December 2026).

- `lab/`: the trap scripts (`json_traps.py`, `yaml_traps.py`, `yaml_unsafe.py`, `xml_ns.py`, `xml_xxe.py`, `csv_traps.py`, `schemas.py`), their data files, `requirements.txt` (pinned), `reading.schema.json`, `readings.xsd`, and `project_readings.csv` (the project's input). `secret.txt` holds a fake password used only to show XXE.
- `lab/capture.sh`: captures c00, c01 and c03–c07. Run in `python:3.15-slim` as uid 1001 with a copy of `lab/` at `/work` and `cap/` at `/cap`; it creates a venv from `requirements.txt`. The build session also passed `HTTPS_PROXY`, `PIP_CERT` and `PIP_DISABLE_PIP_VERSION_CHECK=1` (build-environment details).
- `lab/capture_node.sh` (in `node:26-slim`) then `lab/capture_bigint_py.sh` (in `python:3.15-slim`): capture c02.
- `key/`: the reference converter for the project (`rvw_tools/convert.py`), `run_key.sh` (capture c08, plus round-trip and schema checks) and `sizes.sh` (capture c09: 50,000 readings in each format). The page shows c08's output, not the code.
- `build/`: `kit.py`, `s01.py`, `s02.py`, `page.py`. Rebuild: `cd build && P02T05_CAP=../cap/ P02T05_LAB=../lab/ python3 page.py` (writes to `/home/claude/p02t05/out/`).
- `render.py`: the headless Chromium check; `register/apply_register.py`: the P02-T05 register changes.
- `bank/questions.py`: the bank source (seed 2026121505 with `tools/bankkit/bank.py`, template the P02-T04 bank). `bank/bank_test.py`: keyboard runs at 1440 px, 390 px and with storage blocked.
