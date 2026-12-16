import os

import httpx

BASE = os.environ["RVW_API"]          # where the API is: configuration, not code
KEY = os.environ["RVW_API_KEY"]       # the secret: from the environment, never in the file

r = httpx.get(f"{BASE}/v1/readings", params={"limit": 2}, headers={"X-API-Key": KEY})
print(r.request.method, r.request.url)
print(r.status_code, r.headers["Content-Type"], "request id", r.headers["X-Request-ID"])
for item in r.json()["items"]:
    print(" ", item["account_number"], item["meter_serial"], item["register_litres"], item["read_at"])
print("next_cursor:", r.json()["next_cursor"])
print("Link next  :", r.links["next"]["url"])
