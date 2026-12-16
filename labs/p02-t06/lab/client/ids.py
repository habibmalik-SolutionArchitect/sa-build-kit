"""Send a request ID with every call and log it, so both sides can find the same request."""
import logging, os, uuid

import httpx

logging.basicConfig(level=logging.INFO, format="%(levelname)-7s %(name)s %(message)s")
log = logging.getLogger("rvw.client")
BASE, KEY = os.environ["RVW_API"], os.environ["RVW_API_KEY"]


def log_response(response):
    """An httpx event hook: runs for every response this client receives."""
    req = response.request
    log.info("%s %s -> %s rid=%s", req.method, req.url.path, response.status_code,
             response.headers.get("X-Request-ID"))


def add_request_id(request):
    request.headers["X-Request-ID"] = str(uuid.uuid4())


with httpx.Client(base_url=BASE, headers={"X-API-Key": KEY}, timeout=5,
                  event_hooks={"request": [add_request_id], "response": [log_response]}) as client:
    client.get("/v1/readings", params={"limit": 1})
    client.get("/v1/readings", params={"limit": 500})
