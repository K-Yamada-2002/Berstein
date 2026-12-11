#!/bin/bash
set -euo pipefail
D=$(cd "$(dirname "$0")/.." && pwd); cd "$D"
R="$D/replay/research"
E="$R/2026-12-03-w13-closed/src/audit-split-physical.mjs"
F="$R/2026-12-06-r7-outward/src/fixed-stock.sh"
name=$1; c="$D/charts/$name"; lo=4373472917116577/1000000000000000;hi=437347324127/100000000000
if [[ $name == q-or ]]; then
  b="$D/charts/short-mid"
  [[ $(cat "$c/scope.exit") == 0 && -s "$c/out.bin" ]]
  python3 new/lift-quotient.py "$c" "$c/out.bin" "$b/lifted.bin" >"$b/lifted.json"
  c="$b";entry=deep-entry.json;mask=lifted.bin;lo=87468767/20000000
else
  [[ $(cat "$c/resume22.exit") == 0 && -s "$c/resume22-out.bin" ]]
  entry=entry.json;mask=resume22-out.bin
  [[ $name == edge-context ]] && entry=deep-entry.json
fi
cd "$c"
node "$E" candidate.dat candidate.json "$mask" "$entry" "$lo" "$hi" 11133/12132 >new-entry.audit.json
ln -sf "$D/stock-reclose" stock-reclose
date -u +%FT%TZ >final.start.utc
TIMEFORMAT='real %R user %U sys %S'
{ time bash "$F" . "$mask" 3 >new-stock.json; } 2>new-stock.time
sha256sum candidate.dat candidate.json "$mask" "$entry" >new-final.sha256
date -u +%FT%TZ >final.end.utc
