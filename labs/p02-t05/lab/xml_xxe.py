"""An external entity (XXE) against three parsers."""
import xml.etree.ElementTree as ET
import defusedxml.ElementTree as DET
from lxml import etree

data = open("xxe.xml", "rb").read()
risky = etree.XMLParser(resolve_entities=True, no_network=True)
print("lxml, entities on :", repr(etree.fromstring(data, risky).findtext("meter")))
try:
    print("lxml, default     :", repr(etree.fromstring(data).findtext("meter")))
except etree.XMLSyntaxError as exc:
    print("lxml, default     : XMLSyntaxError -", exc)
try:
    print("ElementTree       :", repr(ET.fromstring(data).findtext("meter")))
except ET.ParseError as exc:
    print("ElementTree       : ParseError -", exc)
try:
    DET.fromstring(data)
except Exception as exc:
    print("defusedxml        :", type(exc).__name__, "-", exc)
