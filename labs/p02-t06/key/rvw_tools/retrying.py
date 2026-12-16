"""Retries with exponential backoff, full jitter and a retry budget (P02-T06)."""
import logging, random, time
from email.utils import parsedate_to_datetime

import httpx

log = logging.getLogger("rvw.client")
RETRY_STATUS = {429, 502, 503, 504}            # P01-T12's contract: may succeed later
SAFE_METHODS = {"GET", "HEAD", "PUT", "DELETE", "OPTIONS"}


class RetryBudget:
    """Retries may be at most `ratio` of the requests made so far, plus `floor`."""

    def __init__(self, ratio=0.1, floor=3):
        self.ratio, self.floor = ratio, floor
        self.requests = self.retries = self.scheduled = 0

    def allows(self):
        return self.retries < self.floor + self.ratio * self.requests


def backoff(attempt, base=0.5, cap=8.0, rng=random):
    """Full jitter: a random wait from 0 to base x 2^attempt seconds, never above cap."""
    return rng.uniform(0, min(cap, base * 2 ** attempt))


def retry_after(response):
    """Seconds from a Retry-After header, written as seconds or as an HTTP date."""
    value = response.headers.get("Retry-After") if response is not None else None
    if not value:
        return None
    if value.isdigit():
        return float(value)
    return max(0.0, parsedate_to_datetime(value).timestamp() - time.time())


def send(client, method, url, *, attempts=4, budget=None, max_wait=60, rng=random, **kw):
    """Send a request, retrying only what can succeed later and only when it is safe."""
    budget = budget if budget is not None else RetryBudget()
    if method not in SAFE_METHODS and "Idempotency-Key" not in kw.get("headers", {}):
        attempts = 1                               # a repeated POST could do the work twice
    for attempt in range(1, attempts + 1):
        budget.requests += 1
        try:
            response = client.request(method, url, **kw)
        except httpx.TransportError as e:          # timeouts, refused, reset, cut short
            response, why = None, f"{type(e).__name__}"
            error = e
        else:
            if response.status_code not in RETRY_STATUS:
                return response                    # success, or an error a retry cannot fix
            why = f"{response.status_code} {response.reason_phrase}"
        wait = retry_after(response)
        scheduled = wait is not None               # the server said when: not a guess
        if not scheduled:
            wait = backoff(attempt - 1, rng=rng)
        spent = not scheduled and not budget.allows()
        if attempt == attempts or spent or wait > max_wait:
            reason = "budget spent" if spent else f"{attempt} attempt(s)"
            log.warning("giving up (%s): %s", reason, why)
            if response is None:
                raise error
            return response
        if scheduled:
            budget.scheduled += 1                  # the budget limits guessed retries only
        else:
            budget.retries += 1
        log.info("attempt %d: %s; retrying in %.2f s", attempt, why, wait)
        time.sleep(wait)
