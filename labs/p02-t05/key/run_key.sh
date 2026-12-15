#!/bin/bash
# Runs the reference converter to produce the project's expected output (capture c08), then checks it.
cd /key
python3 -m venv /tmp/v && /tmp/v/bin/pip install -q -r /work/requirements.txt && export PATH=/tmp/v/bin:$PATH
out=/cap/c08_project_key.txt; : > $out
run() { echo "\$ $*" >> $out; bash -c "$*" >> $out 2>&1; }
run 'python -m rvw_tools.convert readings.csv --to json'
run 'python -m rvw_tools.convert readings.csv --to yaml'
run 'python -m rvw_tools.convert readings.csv --to xml > out.xml && cat out.xml'
# checks (not part of the capture)
python - <<'PY'
import json, subprocess, yaml
from lxml import etree
from jsonschema import Draft202012Validator
j = json.loads(subprocess.run(["python","-m","rvw_tools.convert","readings.csv","--to","json"],capture_output=True,text=True).stdout)
y = yaml.safe_load(subprocess.run(["python","-m","rvw_tools.convert","readings.csv","--to","yaml"],capture_output=True,text=True).stdout)
s = json.load(open("/work/reading.schema.json"))
print("json == yaml:", j == y, "| schema errors:", sum(len(list(Draft202012Validator(s).iter_errors(r))) for r in j))
print("xsd valid:", etree.XMLSchema(etree.parse("/work/readings.xsd")).validate(etree.parse("out.xml")))
PY
