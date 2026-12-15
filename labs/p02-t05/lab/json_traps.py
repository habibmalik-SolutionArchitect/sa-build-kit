"""JSON: what survives a round trip, and what does not."""
import json
from datetime import datetime, timezone
from decimal import Decimal

doc = '{"account_number": "40012345", "register_litres": 472345, "charge": 27.74, "partner_ref": 9007199254740993}'
data = json.loads(doc)
print("parsed      :", data)
print("types       :", {k: type(v).__name__ for k, v in data.items()})
print("Decimal     :", json.loads(doc, parse_float=Decimal)["charge"].__repr__())
print("text default:", json.dumps({"unit": "m³"}))
print("text UTF-8  :", json.dumps({"unit": "m³"}, ensure_ascii=False))
print("NaN         :", json.dumps({"flow": float("nan")}))
try:
    json.dumps({"flow": float("nan")}, allow_nan=False)
except ValueError as exc:
    print("strict NaN  :", exc)
try:
    json.dumps({"read_at": datetime(2026, 12, 1, 8, 5, tzinfo=timezone.utc)})
except TypeError as exc:
    print("datetime    :", exc)
print("as ISO text :", json.dumps({"read_at": datetime(2026, 12, 1, 8, 5, tzinfo=timezone.utc).isoformat().replace("+00:00", "Z")}))
print("reads NaN   :", json.loads('{"flow": NaN}'))
try:
    json.loads("1" * 4301)
except ValueError as exc:
    print("4,301 digits:", exc)
