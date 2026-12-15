#!/bin/sh
# P02-T05 capture c02, second part: run in python:3.15-slim after capture_node.sh; appends Python's reading.
cd /work
echo '$ python3 -c "import json; print(json.load(open(\"big.json\"))[\"partner_ref\"])"' >> /cap/c02_bigint.txt
python3 -c 'import json; print(json.load(open("big.json"))["partner_ref"])' >> /cap/c02_bigint.txt
