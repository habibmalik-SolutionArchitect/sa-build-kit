#!/bin/bash
# P02-T05 captures. Run in python:3.15-slim as uid 1001 with a copy of lab/ at /work and cap/ at /cap.
cd /work
OUT=/dev/null
cap() { OUT="/cap/$1.txt"; : > "$OUT"; }
run() { echo "\$ $*" >> "$OUT"; bash -c "$*" >> "$OUT" 2>&1; }
python3 -m venv .venv && .venv/bin/pip install -q -r requirements.txt
export PATH=/work/.venv/bin:$PATH

cap c00_setup
run 'python --version && pip freeze'
cap c01_json
run python json_traps.py
cap c03_yaml
run python yaml_traps.py
run 'python -c "import yaml, json; print(json.dumps(yaml.safe_load(open(\"yaml_anchor.yaml\")), indent=1))"'
run python yaml_unsafe.py
cap c04_xml
run python xml_ns.py
cap c05_xxe
run cat secret.txt
run python xml_xxe.py
cap c06_csv
run cat partner.csv
run python csv_traps.py
cap c07_schema
run python schemas.py
