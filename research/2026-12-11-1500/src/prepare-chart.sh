#!/bin/bash
set -euo pipefail
D=$(cd -- "$(dirname -- "$0")" && pwd)
R=$D/replay/research
B=$D/base18
S=$R/2026-12-06-r7-outward/src
P=$R/2026-12-07-r7-prefix20/src
E=$R/2026-12-03-w13-closed/src/audit-split-physical.mjs
name=$1; lo=$2; shift 2
M=(3121213 13111312121213 31113121212131113121212 131212121311131212 "$@")
mkdir -p "$D/charts/$name"; cd "$D/charts/$name"
date -u +%FT%TZ > start.utc
truncate -s "$((60*60*281*32))" zero
python3 "$S/directional-overlay.py" "$B/full" candidate zero scratch split "${M[@]}" >overlay.json
rm zero scratch
python3 "$S/audit-outward.py" "$B/full" candidate >atlas.json
python3 "$P/project.py" "$B/candidate" candidate "$B/adopted.bin" projected.bin side-map >projection.json
hi=437347324127/100000000000
set +e
for d in 5 8; do
  timeout 150s env PREFER_BALANCE=1 MIN_DEMAND=1 python3 "$D/entry-split.py" candidate.dat candidate.json 11133/12132 "$lo" "$hi" "$d" projected.bin "entry-$d.json" yes > "entry-$d.log" 2> "entry-$d.err"
  e=$?; echo "$e" > "entry-$d.code"
  if [[ "$e" == 0 ]]; then
    node "$E" candidate.dat candidate.json projected.bin "entry-$d.json" $(python3 -c 'from fractions import Fraction as F;import sys;print(F(sys.argv[1]))' "$lo") "$hi" 11133/12132 > "entry-$d.audit.json"
    if [[ $? == 0 ]]; then
      cp "entry-$d.json.demand" start.demand
      break
    fi
  fi
done
date -u +%FT%TZ > end.utc
