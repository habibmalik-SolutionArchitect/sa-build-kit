#!/bin/bash
# P02-T06: start the mock and run each capture in a client container. Run from labs/p02-t06/.
# Needs the venv volume p02t06-venv (made once from lab/requirements.txt; see README).
set -e
LAB=$PWD/lab; CAP=$PWD/cap
KEY=rvwk_lab_5f2c9e81d4                     # a lab-only key: never a real one
docker network create p02t06 >/dev/null 2>&1 || true
docker rm -f rvw-mock >/dev/null 2>&1 || true
docker run -d --name rvw-mock --network p02t06 -e RVW_MOCK_KEY=$KEY -e PYTHONDONTWRITEBYTECODE=1 \
  -v $LAB/mock:/srv:ro python:3.15-slim python /srv/rvw_mock.py 8080 >/dev/null
sleep 2
client() {
  docker run --rm --network p02t06 --user 1001:1001 -e HOME=/tmp -e PYTHONDONTWRITEBYTECODE=1 \
    -e RVW_API=http://rvw-mock:8080 -e RVW_API_KEY=$KEY -e APPEND=${APPEND:-0} \
    -v $LAB/client:/work:ro -v $CAP:/cap -v $LAB/capture.sh:/capture.sh:ro -v p02t06-venv:/opt/venv:ro -v $PWD/key:/proj:ro -v $PWD/key_v1:/proj_v1:ro \
    python:3.15-slim bash /capture.sh "$1"
}
for c in ${CAPS:-c00_setup c01_first c02_reuse c03_timeouts c04_trickle c05_retry c06_budget c07_pages c08_errors c09_ids c10_project c11_budget429}; do
  echo "== $c"; client $c
  if [ $c = c09_ids ]; then
    echo '$ docker logs rvw-mock 2>&1 | tail -n 2' >> $CAP/c09_ids.txt
    docker logs rvw-mock 2>&1 | tail -n 2 >> $CAP/c09_ids.txt
  fi
done
