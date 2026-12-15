"""Namespaces: the miss, the fix, and an XPath query."""
import xml.etree.ElementTree as ET
from lxml import etree

root = ET.parse("readings.xml").getroot()
print("root tag              :", root.tag)
print("findall('reading')    :", root.findall("reading"))
ns = {"r": "urn:rvw:readings:1"}
print("findall('r:reading')  :", len(root.findall("r:reading", ns)), "elements")
for r in root.findall("r:reading", ns):
    print("  ", r.get("account"), r.find("r:meter", ns).text, int(r.find("r:litres", ns).text))
doc = etree.parse("readings.xml")
print("XPath smart litres    :", doc.xpath("//r:reading[@source='smart']/r:litres/text()", namespaces=ns))
