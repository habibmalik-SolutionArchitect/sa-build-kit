#!/bin/bash
# Capture c09: sizes of 50,000 readings in each format (sample data model pattern: 40th reading per account).
cd /tmp && python3 -m venv v && v/bin/pip install -q -r /work/requirements.txt && export PATH=/tmp/v/bin:$PATH
python - <<'PY'
import csv
with open("/tmp/readings50k.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["account_number", "meter_serial", "register_litres", "read_at", "source"])
    for a in range(1, 50001):
        w.writerow([f"{40000000 + a}", f"RV23{a:06d}", 100000 + a + 9000 * 40, "2026-04-15T09:00:00Z", "customer"])
PY
cd /key
out=/cap/c09_sizes.txt; : > $out
for t in json yaml xml; do python -m rvw_tools.convert /tmp/readings50k.csv --to $t > /tmp/readings50k.$t; done
cd /tmp
run() { echo "\$ $*" >> $out; bash -c "$*" >> $out 2>&1; }
run 'wc -c readings50k.csv readings50k.json readings50k.yaml readings50k.xml'
run 'gzip -9 -k readings50k.csv readings50k.json readings50k.yaml readings50k.xml && wc -c readings50k.*.gz'
