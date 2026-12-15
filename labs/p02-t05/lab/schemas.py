"""Validate one JSON reading against JSON Schema, and an XML file against XSD."""
import json
from jsonschema import Draft202012Validator
from lxml import etree

schema = json.load(open("reading.schema.json"))
bad = {"account_number": 40012345, "meter_serial": "rv22000003",
       "register_litres": 72000.5, "read_at": "2026-11-01 09:20", "source": "guess"}
for err in sorted(Draft202012Validator(schema).iter_errors(bad), key=lambda e: list(e.path)):
    print(f"JSON  {'/'.join(map(str, err.path)):<16} {err.message}")

xsd = etree.XMLSchema(etree.parse("readings.xsd"))
doc = etree.parse("readings_bad.xml")
print("XML   valid:", xsd.validate(doc))
for e in xsd.error_log:
    print(f"XML   line {e.line}: {e.message}")
