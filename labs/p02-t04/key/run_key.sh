#!/bin/sh
# Runs the reference solution to produce the project's expected output (page Section 10).
cd /key
out=/cap/c07_project_key.txt; : > $out
run() { echo "\$ $*" >> $out; sh -c "$*" >> $out 2>&1; }
run 'python3 -m rvw_tools.check readings_sample.csv; echo "exit $?"'
run 'python3 -m rvw_tools.check good.csv; echo "exit $?"'
run 'python3 -m rvw_tools.check missing.csv; echo "exit $?"'
