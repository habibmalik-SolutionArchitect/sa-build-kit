"""Reference solution for the P02-T05 project (not shown on the page).
Usage: python -m rvw_tools.convert FILE.csv --to json|yaml|xml"""
import argparse, csv, json, logging, sys
from xml.etree import ElementTree as ET

import yaml

NS = "urn:rvw:readings:1"
log = logging.getLogger("rvw_tools.convert")


def read_csv(path: str) -> list[dict]:
    with open(path, encoding="utf-8", newline="") as f:
        return [{"account_number": r["account_number"], "meter_serial": r["meter_serial"],
                 "register_litres": int(r["register_litres"]), "read_at": r["read_at"],
                 "source": r["source"]} for r in csv.DictReader(f)]


def to_json(rows):
    return json.dumps(rows, indent=2, ensure_ascii=False) + "\n"


def to_yaml(rows):
    return yaml.safe_dump(rows, sort_keys=False, allow_unicode=True)


def to_xml(rows):
    ET.register_namespace("", NS)
    root = ET.Element(f"{{{NS}}}readings")
    for r in rows:
        e = ET.SubElement(root, f"{{{NS}}}reading", account=r["account_number"], source=r["source"])
        ET.SubElement(e, f"{{{NS}}}meter").text = r["meter_serial"]
        ET.SubElement(e, f"{{{NS}}}litres").text = str(r["register_litres"])
        ET.SubElement(e, f"{{{NS}}}readAt").text = r["read_at"]
    ET.indent(root)
    return ET.tostring(root, encoding="unicode", xml_declaration=True) + "\n"


def main(argv=None) -> int:
    p = argparse.ArgumentParser(prog="rvw_tools.convert")
    p.add_argument("file")
    p.add_argument("--to", choices=["json", "yaml", "xml"], required=True)
    a = p.parse_args(argv)
    logging.basicConfig(format="%(levelname)s %(name)s: %(message)s")
    try:
        rows = read_csv(a.file)
    except (OSError, KeyError, ValueError) as exc:
        log.error("cannot convert %s: %s", a.file, exc)
        return 2
    sys.stdout.write({"json": to_json, "yaml": to_yaml, "xml": to_xml}[a.to](rows))
    return 0


if __name__ == "__main__":
    sys.exit(main())
