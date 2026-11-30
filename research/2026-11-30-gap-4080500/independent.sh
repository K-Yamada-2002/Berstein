#!/usr/bin/env bash
set -euo pipefail
p=$(cd "$(dirname "$0")" && pwd)
w=$(mktemp -d)
trap 'rm -rf -- "$w"' EXIT
"${CXX:-c++}" -O3 -std=c++17 "$p/audit.cpp" -o "$w/outer"
"$w/outer" 4080500022282568910 4080500049817431590 1000000000000000000 23 250000 "$w/gap.tsv" > "$w/gap.log"
test -f "$w/gap.tsv" && test ! -s "$w/gap.tsv"
grep -q '"depth":23,"nodes":0' "$w/gap.log"
tail -1 "$w/gap.log"
"$w/outer" 408050002228256889 408050002228256891 100000000000000000 23 250000 "$w/left.tsv" > "$w/left.log"
"$w/outer" 408050004981743159 408050004981743161 100000000000000000 23 250000 "$w/right.tsv" > "$w/right.log"
node "$p/audit-endpoints.mjs" left "$w/left.tsv"
node "$p/audit-endpoints.mjs" right "$w/right.tsv"
