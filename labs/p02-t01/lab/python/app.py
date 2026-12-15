"""Hello meter reading: one RVW reading over HTTP (FastAPI)."""
from fastapi import FastAPI

app = FastAPI()

LATEST = {"40012345": 472345}          # account -> register in litres


@app.get("/readings/latest")
def latest(account: str = "40012345") -> dict:
    litres = LATEST[account]
    return {
        "account_number": account,
        "register_litres": litres,
        "register_m3": f"{litres // 1000}.{litres % 1000:03d}",
        "runtime": "CPython",
    }
