#!/bin/sh
# P02-T05 capture c02: the same JSON number read by Python and by Node.js (node:26-slim).
cd /work
out=/cap/c02_bigint.txt; : > $out
run() { echo "\$ $*" >> $out; sh -c "$*" >> $out 2>&1; }
run cat big.json
run "node -e 'const d = JSON.parse(require(\"fs\").readFileSync(\"big.json\")); console.log(process.version, d.partner_ref, Number.MAX_SAFE_INTEGER, JSON.parse(\"9007199254740994\"))'"
