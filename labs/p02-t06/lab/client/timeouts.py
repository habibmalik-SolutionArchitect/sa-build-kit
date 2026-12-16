"""Timeouts in practice. Usage: python timeouts.py default|none|connect|trickle|deadline"""
import os, sys, time

import httpx

BASE, KEY = os.environ["RVW_API"], os.environ["RVW_API_KEY"]
HDR = {"X-API-Key": KEY}


def get_with_deadline(client, url, deadline, **kw):
    """Stream the body and give up once `deadline` seconds have passed in total.
    httpx's read timeout applies to each wait for data, not to the whole response."""
    start = time.monotonic()
    with client.stream("GET", url, **kw) as r:
        body = bytearray()
        for chunk in r.iter_bytes():
            body += chunk
            if time.monotonic() - start > deadline:
                raise TimeoutError(f"no complete response within {deadline} s")
    return r, bytes(body)


case = sys.argv[1]
start = time.monotonic()
try:
    if case == "default":                       # httpx's default: 5 s for each phase
        httpx.get(f"{BASE}/v1/readings", headers=HDR)
    elif case == "none":                        # what requests and urllib do unless told
        httpx.get(f"{BASE}/v1/readings", headers=HDR, timeout=None)
    elif case == "connect":                     # a port that never accepts the connection
        httpx.get(BASE.replace(":8080", ":8081") + "/v1/readings", timeout=httpx.Timeout(10, connect=3))
    elif case == "trickle":                     # the server sends a little at a time
        r = httpx.get(f"{BASE}/v1/readings", params={"limit": 10}, headers=HDR,
                      timeout=httpx.Timeout(5))
        print("status", r.status_code, len(r.content), "bytes")
    elif case == "deadline":
        with httpx.Client(headers=HDR, timeout=httpx.Timeout(5)) as client:
            get_with_deadline(client, f"{BASE}/v1/readings", 8, params={"limit": 10})
except (httpx.TimeoutException, TimeoutError) as e:
    print(f"{type(e).__name__}: {e}")
print(f"elapsed {time.monotonic() - start:.1f} s")
