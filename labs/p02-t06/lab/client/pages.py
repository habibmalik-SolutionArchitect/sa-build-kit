"""Reading every page. Usage: python pages.py first|cursor|link|offset|cursor-live"""
import os, sys

import httpx

BASE, KEY = os.environ["RVW_API"], os.environ["RVW_API_KEY"]
client = httpx.Client(base_url=BASE, headers={"X-API-Key": KEY}, timeout=10)
case = sys.argv[1]


def all_by_cursor(limit=50, label="cursor"):
    """Follow next_cursor until the API says there is no next page."""
    params, requests = {"limit": limit}, 0
    while True:
        r = client.get("/v1/readings", params=params)
        r.raise_for_status()
        requests += 1
        page = r.json()
        yield from page["items"]
        if page["next_cursor"] is None:
            print(f"{label}: {requests} requests")
            return
        params["cursor"] = page["next_cursor"]


def all_by_link(limit=100):
    """Follow the Link header's rel="next" URL, which already holds the cursor."""
    url, requests = f"/v1/readings?limit={limit}", 0
    while url:
        r = client.get(url)
        r.raise_for_status()
        requests += 1
        yield from r.json()["items"]
        url = r.links.get("next", {}).get("url")
    print(f"link  : {requests} requests")


def all_by_offset(limit=50):
    """Step offset by limit until it passes the total, as many clients do."""
    offset, requests = 0, 0
    while True:
        r = client.get("/v1/readings-by-offset", params={"limit": limit, "offset": offset})
        r.raise_for_status()
        requests += 1
        page = r.json()
        yield from page["items"]
        offset += limit
        if offset >= page["total"]:
            print(f"offset: {requests} requests, total now {page['total']}")
            return


def report(items):
    ids = [i["reading_id"] for i in items]
    print(f"        {len(ids)} received, {len(set(ids))} distinct, {len(ids) - len(set(ids))} duplicates")
    return set(ids)


if case == "first":
    r = client.get("/v1/readings")
    items = r.json()["items"]                  # the first page only: nothing says so
    print(f"first : {len(items)} readings; next_cursor present: {r.json()['next_cursor'] is not None}")
elif case == "cursor":
    report(list(all_by_cursor()))
elif case == "link":
    report(list(all_by_link()))
elif case in ("offset", "cursor-live"):
    seen = report(list(all_by_offset() if case == "offset" else all_by_cursor()))
    client.post("/_faults", json={"mode": "none"})      # lab control: stop new readings
    every = report(list(all_by_cursor(limit=100, label="check ")))   # everything now held
    print(f"        missed by this read: {len(every - seen)} readings")
