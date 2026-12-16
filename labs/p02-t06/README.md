# P02-T06 build files

Everything used to build `project/p02/p02-t06-calling-apis-from-code.html` (16 December 2026).

- `lab/mock/rvw_mock.py`: the D2 readings mock (standard library only). 1,234 seeded readings that follow `project/claude/rvw_data_model.md`; cursor pagination with a `Link` header (`/v1/readings`), offset pagination newest first (`/v1/readings-by-offset`), a POST that honours `Idempotency-Key`, problem details, `X-Request-ID`, an API key (`X-API-Key` or `Authorization: Bearer`, compared with `RVW_MOCK_KEY`), and faults switched by `POST /_faults`: `slow`, `fail` (any status, optional `retry_after`, `after_commit` for POST), `hang`, `trickle`, `truncate` (last page), `insert` (new readings after each page), `ratelimit` (token bucket), `none`, `reset`. Port 8081 is a listener whose queue is full, for a real connect timeout. It is also the planned target for Lab 2 and the break-fix scenarios.
- `lab/client/`: the scripts shown on the page (`first_call.py`, `reuse.py`, `timeouts.py`, `retrying.py`, `retry_demo.py`, `pages.py`, `errors.py`, `ids.py`) and `fault.py` (lab control).
- `lab/requirements.in` and `lab/requirements.txt` (pinned with `pip freeze`): httpx 0.29.0, httpcore 1.0.9, anyio 4.16.0, certifi 2026.11.20, h11 0.16.0, idna 3.22.
- The venv: a Docker volume `p02t06-venv`, made once with
  `docker run --rm --network host -v p02t06-venv:/opt/venv -v $PWD/lab:/work python:3.15-slim sh -c 'python -m venv /opt/venv && /opt/venv/bin/pip install -r /work/requirements.in && /opt/venv/bin/pip freeze > /work/requirements.txt'`
  (the build session also passed `HTTPS_PROXY`, `PIP_CERT` and `PIP_DISABLE_PIP_VERSION_CHECK=1`; build-environment details).
- `capture_host.sh` (run from this folder): starts `rvw-mock` on the `p02t06` network and runs `lab/capture.sh NAME` for each capture in a client container (`python:3.15-slim`, uid 1001). `CAPS="c05_retry"` runs a subset. Every run restarts the mock. Captures c00–c11 are in `cap/`.
- `key/rvw_tools/`: the reference solution for the project (`fetch.py`, `retrying.py`); capture c10. `key_v1/rvw_tools/`: the same with the first version of `retrying.py`, which counted server-scheduled 429 waits against the retry budget; capture c11. The two differ only in `send()` (and `RetryBudget.scheduled`, which v1 never increments).
- `build/`: `kit.py`, `s01.py`, `s02.py`, `page.py`, `calc.py`. Rebuild: `python3 build/page.py` (writes straight to `project/p02/`). `calc.py` prints every figure not read from a capture.
- `render.py`: the headless Chromium check (1440 px and 390 px).
