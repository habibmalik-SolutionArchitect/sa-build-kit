#!/bin/sh
# P02-T03 capture c01: run inside python:3.15-slim with lab/ at /lab and cap/ at /cap.
cd /lab
out=/cap/c01_flow.txt; : > $out
run() { echo "\$ $*" >> $out; sh -c "$*" >> $out 2>&1; }
run python3 --version
run head -n 4 board.csv
run python3 flow.py board.csv
