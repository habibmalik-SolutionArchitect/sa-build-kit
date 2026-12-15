#!/usr/bin/env bash
# Start the Docker daemon if it is not already running, then confirm it answers.
# Safe to run any number of times. Run at the start of every session.
set -euo pipefail

if docker info >/dev/null 2>&1; then
  echo "Docker already running: Engine $(docker info --format '{{.ServerVersion}}')"
  exit 0
fi

if ! pgrep -x dockerd >/dev/null; then
  # setsid and disown keep dockerd running after this script's shell exits (needed in the build sandbox).
  setsid nohup dockerd >/tmp/dockerd.log 2>&1 < /dev/null &
  disown || true
fi

for _ in $(seq 1 30); do
  if docker info >/dev/null 2>&1; then
    echo "Docker started: Engine $(docker info --format '{{.ServerVersion}}')"
    exit 0
  fi
  sleep 1
done

echo "Docker did not start within 30 s; see /tmp/dockerd.log" >&2
tail -20 /tmp/dockerd.log >&2 || true
exit 1
