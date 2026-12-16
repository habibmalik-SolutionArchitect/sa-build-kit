"""Exercise retrying.send against the mock. Usage: python retry_demo.py get|bad|post|outage"""
import logging, os, random, sys, time, uuid

import httpx

from retrying import RetryBudget, send

logging.basicConfig(level=logging.INFO, format="%(levelname)-7s %(message)s")
logging.getLogger("httpx").setLevel(logging.WARNING)   # httpx logs every request at INFO
BASE, KEY = os.environ["RVW_API"], os.environ["RVW_API_KEY"]
rng = random.Random(2026)                      # seeded only so this capture repeats
case, start = sys.argv[1], time.monotonic()

with httpx.Client(base_url=BASE, headers={"X-API-Key": KEY}, timeout=5) as client:
    if case == "get":
        r = send(client, "GET", "/v1/readings", params={"limit": 50}, rng=rng)
        print("result:", r.status_code, len(r.json().get("items", [])), "readings")
    elif case == "bad":
        r = send(client, "GET", "/v1/readings", params={"limit": 500}, rng=rng)
        print("result:", r.status_code, r.json()["errors"])
    elif case == "post":
        key = str(uuid.uuid4())                # one key per reading, reused on every attempt
        reading = {"meter_serial": "RV23104567", "register_litres": 481645,
                   "read_at": "2026-12-02T08:05:00Z", "source": "customer"}
        r = send(client, "POST", "/v1/accounts/40012345/readings", json=reading,
                 headers={"Idempotency-Key": key}, rng=rng)
        print("result:", r.status_code, "replayed:", r.headers.get("Idempotent-Replayed", "no"),
              "reading_id", r.json()["reading_id"][:13] + "…")
    elif case == "outage":                     # 30 calls while the API is down
        logging.getLogger("rvw.client").setLevel(logging.ERROR)
        for label, budget in [("no budget ", RetryBudget(floor=10**9)), ("10% budget", RetryBudget())]:
            t = time.monotonic()
            for _ in range(30):
                send(client, "GET", "/v1/readings", params={"limit": 1}, budget=budget, rng=rng)
            print(f"{label}: {budget.requests:3d} requests for 30 calls "
                  f"({budget.retries} retries), {time.monotonic() - t:.1f} s")
print(f"elapsed {time.monotonic() - start:.1f} s")
