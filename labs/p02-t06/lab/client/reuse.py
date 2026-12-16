"""Twenty calls without and with a shared Client, counting the connections the mock saw."""
import os, time

import httpx

BASE, KEY = os.environ["RVW_API"], os.environ["RVW_API_KEY"]
URL, HDR = f"{BASE}/v1/readings", {"X-API-Key": KEY}


def connections():
    return httpx.get(f"{BASE}/_stats").json()["connections"]


before, t = connections(), time.perf_counter()
for _ in range(20):
    httpx.get(URL, params={"limit": 1}, headers=HDR)          # a new connection each time
print(f"httpx.get x 20     : {connections() - before - 1:2d} connections, {time.perf_counter() - t:.3f} s")

before, t = connections(), time.perf_counter()
with httpx.Client(base_url=BASE, headers=HDR) as client:      # one pool, reused
    for _ in range(20):
        client.get("/v1/readings", params={"limit": 1})
print(f"Client.get x 20    : {connections() - before - 1:2d} connections, {time.perf_counter() - t:.3f} s")
