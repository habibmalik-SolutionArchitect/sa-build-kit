"""What a client does with a failed response. Usage: python errors.py silent|checked|truncated"""
import os, sys

import httpx

BASE, KEY = os.environ["RVW_API"], os.environ["RVW_API_KEY"]
client = httpx.Client(base_url=BASE, headers={"X-API-Key": KEY}, timeout=10)
case = sys.argv[1]

if case == "silent":                           # the common version: no status check
    r = client.get("/v1/readings", params={"limit": 100})
    items = r.json().get("items", [])
    print(f"exported {len(items)} readings")
    sys.exit(0)

try:
    if case == "checked":
        r = client.get("/v1/readings", params={"limit": 100})
        r.raise_for_status()                   # any 4xx or 5xx becomes an exception
    elif case == "truncated":
        params = {"limit": 100}
        while True:
            r = client.get("/v1/readings", params=params)
            r.raise_for_status()
            if r.json()["next_cursor"] is None:
                break
            params["cursor"] = r.json()["next_cursor"]
except httpx.HTTPStatusError as e:
    p = e.response.json()                      # problem details (RFC 9457, P01-T12)
    print(f"{e.response.status_code} {p['title']}: {p['detail']} "
          f"(request id {e.response.headers['X-Request-ID']})")
    sys.exit(1)
except httpx.TransportError as e:
    print(f"{type(e).__name__}: {e}")
    sys.exit(1)
