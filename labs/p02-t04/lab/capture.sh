#!/bin/bash
# P02-T04 captures. Run inside python:3.15-slim as uid 1001, with lab/ copied to /work and cap/ at /cap.
cd /work
OUT=/dev/null
cap() { OUT="/cap/$1.txt"; : > "$OUT"; }
run() { echo "\$ $*" >> "$OUT"; bash -c "$*" >> "$OUT" 2>&1; }
export TIMEFORMAT='real %2Rs'

cap c01_tour
run python3 --version
run python3 tour.py

cap c02_money
run python3 money.py

cap c03_venv
cd /work/rvw-tools
run python3 -m rvw_tools.usage 2026-11-01:472345 2026-12-01:481345
run python3 -m venv .venv
run 'ls .venv .venv/bin | head -12'
run '. .venv/bin/activate && which python && python -c "import sys; print(sys.prefix)"'
run '. .venv/bin/activate && pip install -e . 2>&1 | tail -n 1'
run '. .venv/bin/activate && pip freeze --exclude-editable > requirements.txt && cat requirements.txt'
run '. .venv/bin/activate && python -m rvw_tools.usage 2026-11-01:472345 2026-12-01:481345; echo "exit $?"'

cap c04_cli
run '. .venv/bin/activate && python -m rvw_tools.usage 2026-11-01:472345 2026-12-01:470000; echo "exit $?"'
run '. .venv/bin/activate && python -m rvw_tools.usage 2026-11-01:472345 2026-11-01:472400 --verbose; echo "exit $?"'
run '. .venv/bin/activate && python -m rvw_tools.usage 2026-11-01:472345 2026-12-01:560000; echo "exit $?"'
run '. .venv/bin/activate && python -m rvw_tools.usage 2026-11-01:472345; echo "exit $?"'

cap c05_uv
cd /work
run 'pip install --user -q uv==0.13.15 && uv --version'
run uv init rvw-demo
cd /work/rvw-demo
run uv add tabulate
run cat pyproject.toml
run 'grep -A 3 "^name = \"tabulate\"" uv.lock'
run 'ls -a'
run 'uv run python -c "import sys, tabulate; print(sys.version.split()[0], tabulate.__version__)"'
run 'uv python pin 3.14'
run 'uv python list --only-installed'
run 'uv run --no-project --python 3.14 python -V'
cd /work/rvw-tools
run 'rm -rf .venv && uv lock && uv sync && uv run python -m rvw_tools.usage 2026-11-01:472345 2026-12-01:481345'

cap c06_speed
cd /work/speed
run 'cat requirements-big.txt'
run 'python3 -m venv .venv && time .venv/bin/pip install -q --no-cache-dir -r requirements-big.txt && .venv/bin/pip freeze | wc -l'
run 'rm -rf .venv && uv venv -q && uv cache clean -q && time uv pip install -q -r requirements-big.txt'
run 'rm -rf .venv && uv venv -q && time uv pip install -q -r requirements-big.txt'
