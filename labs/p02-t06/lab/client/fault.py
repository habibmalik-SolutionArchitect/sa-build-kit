"""Lab control only: switch a fault on in the mock. Usage: python fault.py MODE key=value ..."""
import json, os, sys

import httpx

fault = {"mode": sys.argv[1]}
for pair in sys.argv[2:]:
    name, value = pair.split("=", 1)
    fault[name] = json.loads(value)
httpx.post(f"{os.environ['RVW_API']}/_faults", json=fault).raise_for_status()
print("fault set:", json.dumps(fault))
