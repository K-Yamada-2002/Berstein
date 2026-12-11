#!/bin/bash
set -euo pipefail
D=$(cd "$(dirname "$0")/.." && pwd);R="$D/replay/research"
E="$R/2026-12-03-w13-closed/src/audit-split-physical.mjs"
cd "$D/local42/131-mid"
target=$1
read -r lo hi < <(python3 -c 'import sys;from fractions import Fraction as F;x=F(sys.argv[1]);h=F(1,200000); print(x-h,x+h)' "$target")
o=alternates-"$target";mkdir -p "$o"
# Same all-position guard as in the primary chart; no different roots
# unless both their outward prefixes extend 11 / 11.
test -s "$target/guard.py.json" && test -s "$target/guard.js.json"
python3 - "$target" <<'PY'
import json,sys
for lang in ('py','js'):
 q=json.load(open(f'{sys.argv[1]}/guard.{lang}.json'))
 assert q['passed'] and q['root']==['11','11'] and q['bans']==['131']
PY
env ALL_ENTRY_CHARTS="$o/all.json" PREFER_BALANCE=1 MIN_DEMAND=1 python3 "$D/new/entry-safe.py" candidate.dat candidate.json 11/11 "$lo" "$hi" 6 seed.bin "$o/first.json" no >"$o/finder.json"
python3 "$D/new/alternative-physical-roots.py" "$o/all.json" "$lo" "$hi" seed.bin "$o" 7 >"$o/selected.json"
for q in "$o"/[0-9]*;do
  test -d "$q" || break
  node "$E" candidate.dat candidate.json seed.bin "$q/entry.json" "$lo" "$hi" 11/11 >"$q/entry.audit.json"
  set +e
  TIMEFORMAT='real %R user %U sys %S'
  { time timeout 90s env SCOPE_BATCH=20 SCOPE_THREADS=1 SCOPE_LAZY_INVERSE=1 SCOPE_CELL_INVERSE=1 PREFERENCE_LIVE=1 PREFERENCE_VERIFIED=1 "$D/scope" candidate.dat seed.bin "$q/entry.json.demand" 15000 "$q/out.bin" regular >"$q/scope.jsonl" 2>"$q/scope.err"; } 2>"$q/scope.time"
  e=$?;echo "$e">"$q/exit"
  set -e
done
