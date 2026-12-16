"""Every figure on the P02-T06 page that is not read from a capture."""
# Pages x round trips: a nightly read of the 2,000,000-reading sample set (rvw_data_model.md)
# from Azure North Europe; median round trip to UK South 12 ms (P01-T08); 25 ms server time a page
# (illustrative).
READINGS, RTT, SERVER = 2_000_000, 0.012, 0.025
for limit in (100, 50):
    pages = READINGS // limit
    reuse = pages * (RTT + SERVER)
    fresh = pages * (3 * RTT + SERVER)          # TCP 1 + TLS 1.3 1 + request 1 (P01-T08)
    print(f"limit {limit}: {pages:,} pages; reused {reuse:,.0f} s = {reuse / 60:.1f} min; "
          f"new connection each {fresh:,.0f} s = {fresh / 60:.1f} min")
RATE = 10                                       # requests a second allowed (illustrative)
print(f"rate floor at {RATE}/s, limit 100: {READINGS // 100 / RATE:,.0f} s = {READINGS // 100 / RATE / 60:.1f} min")
print(f"limit 1000 (if offered): {READINGS // 1000:,} pages; {READINGS // 1000 * (RTT + 0.120):,.0f} s at 120 ms a page")

# Backoff schedule: base 0.5 s, doubling, cap 8 s, full jitter
base, cap = 0.5, 8.0
for attempts in (4, 6):
    ceilings = [min(cap, base * 2 ** n) for n in range(attempts - 1)]
    print(f"{attempts} attempts: waits up to {ceilings} -> worst {sum(ceilings)} s, "
          f"average {sum(ceilings) / 2} s")
# Worst case for one call when every attempt hits a 5 s read timeout
print("4 attempts x 5 s timeout + 3.5 s waits =", 4 * 5 + 3.5, "s")
# Retry amplification in an outage (c06)
print("no budget: 30 calls x 4 attempts =", 30 * 4)
print("layers: 3 x 4 =", 3 * 4, "| 4 x 4 x 4 =", 4 ** 3)

# Retry budget: retries allowed = floor + ratio x requests
print("budget after 17 requests:", 3 + 0.1 * 17)
