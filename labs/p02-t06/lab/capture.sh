#!/bin/bash
# P02-T06 captures, client side. Runs in python:3.15-slim as uid 1001 on the p02t06 network,
# with lab/client at /work, cap/ at /cap, the venv at /opt/venv, RVW_API and RVW_API_KEY set.
# Called once per capture by capture_host.sh: capture.sh NAME
cd /work
export PATH=/opt/venv/bin:$PATH
OUT="/cap/$1.txt"
[ "${APPEND:-0}" = 1 ] || : > "$OUT"
run() { echo "\$ $*" >> "$OUT"; bash -c "$*" >> "$OUT" 2>&1; }
fault() { run python fault.py "$@"; }

case "$1" in
c00_setup)
  run 'python --version && pip freeze'
  run 'python -c "import httpx; print(httpx.get(\"http://rvw-mock:8080/health\").json())"' ;;
c01_first)
  run python first_call.py
  run 'python -c "import httpx; r = httpx.get(\"http://rvw-mock:8080/v1/readings\"); print(r.status_code, r.json())"'
  run 'env -u RVW_API_KEY python first_call.py 2>&1 | tail -n 1' ;;
c02_reuse)
  run python reuse.py ;;
c03_timeouts)
  fault hang n=1
  run python timeouts.py default
  fault hang n=1
  run 'timeout 20 python timeouts.py none; echo "exit code $?"'
  run python timeouts.py connect ;;
c04_trickle)
  fault trickle chunk=100 gap=1 n=1
  run python timeouts.py trickle
  fault trickle chunk=100 gap=1 n=1
  run python timeouts.py deadline ;;
c05_retry)
  fault fail status=503 n=2
  run python retry_demo.py get
  fault fail status=429 retry_after=3 n=1
  run python retry_demo.py get
  fault fail status=503 n=10
  run python retry_demo.py get
  fault none
  run python retry_demo.py bad
  fault fail status=503 n=1 after_commit=true
  run python retry_demo.py post ;;
c06_budget)
  fault fail status=503 n=100000
  run python retry_demo.py outage ;;
c07_pages)
  fault none
  run python pages.py first
  run python pages.py cursor
  run python pages.py link
  fault reset
  fault insert per_page=5
  run python pages.py offset
  fault reset
  fault insert per_page=5
  run python pages.py cursor-live ;;
c08_errors)
  fault fail status=503 n=1
  run 'python errors.py silent; echo "exit code $?"'
  fault fail status=503 n=1
  run 'python errors.py checked; echo "exit code $?"'
  fault truncate n=100
  run 'python errors.py truncated; echo "exit code $?"' ;;
c10_project)
  cp /work/fault.py /tmp/ && cd /tmp && export PYTHONPATH=/proj
  fault ratelimit capacity=2 refill=1
  fault fail status=503 n=1
  run 'python -m rvw_tools.fetch --out readings.jsonl; echo "exit code $?"'
  run 'wc -l readings.jsonl && head -n 1 readings.jsonl | cut -c 1-100'
  fault fail status=503 n=1000
  run 'python -m rvw_tools.fetch --out later.jsonl; echo "exit code $?"; ls later*'
  run 'env -u RVW_API_KEY python -m rvw_tools.fetch --out later.jsonl; echo "exit code $?"' ;;
c11_budget429)
  cp /work/fault.py /tmp/ && cd /tmp && export PYTHONPATH=/proj_v1
  fault reset
  fault ratelimit capacity=2 refill=1
  run 'python -m rvw_tools.fetch --out readings.jsonl 2>&1 | tail -n 5; ls readings*' ;;
c09_ids)
  fault none
  run python ids.py ;;
esac
