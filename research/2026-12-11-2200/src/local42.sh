#!/bin/bash
set -euo pipefail
D=$(cd "$(dirname "$0")/.." && pwd)
R="$D/replay/research"
A="$R/2026-11-29-evening-palindrome/src"
O="$R/2026-12-06-r7-outward/src"
E="$R/2026-12-03-w13-closed/src/audit-split-physical.mjs"
label=$1; B=$2; root=$3; pitch=$4; width=$5; shift 5
mkdir -p "$D/local42/$label"; cd "$D/local42/$label"
date -u +%FT%TZ >start.utc
python3 "$A/generate-selective.py" base "$B" --memory 2 --depth 4 --spine 10 --width "$width" --pitch "$pitch" --shape-steps 10 --grid 32 > graph.log
python3 "$A/bands-atomic.py" base atom >> graph.log
python3 "$A/add-balanced.py" atom candidate 3/2 >> graph.log
python3 "$A/audit-input-unfolded.py" candidate.dat candidate.json >atlas.json
python3 - <<'PY'
from pathlib import Path
n,e,l,h,t,_,_=map(int,Path('candidate.dat').open().readline().split()[1:])
Path('seed.bin').write_bytes(b'\x01'*(n*n*(h-l+1)*t))
PY
for target in "$@"; do
  mkdir -p "$target"
  read -r lo hi < <(python3 -c 'import sys;from fractions import Fraction as F;x=F(sys.argv[1]);h=F(1,200000); print(x-h,x+h)' "$target")
  (
  env PREFER_BALANCE=1 MIN_DEMAND=1 python3 "$D/new/entry-safe.py" candidate.dat candidate.json "$root" "$lo" "$hi" 6 seed.bin "$target/entry.json" yes > "$target/find.json"
  node "$E" candidate.dat candidate.json seed.bin "$target/entry.json" "$lo" "$hi" "$root" >"$target/entry.audit.json" || exit 5
  python3 "$O/outward-guard.py" "$lo" 12 "$root" "$B" >"$target/guard.py.json" &&
  node "$O/outward-guard.mjs" "$lo" 12 "$root" "$B" >"$target/guard.js.json" || exit 6
  python3 - "$target" <<'PY'
from pathlib import Path
import json,sys
p=Path(sys.argv[1]);a=json.loads((p/'guard.py.json').read_text());b=json.loads((p/'guard.js.json').read_text())
assert a['passed'] is True and a['root']==b['root'] and a['bans']==b['bans']
assert b['passed'] is True and a['threshold']==b['threshold'] and a['radius']==b['radius']
assert [x['position'] for x in a['near']]==[x['position'] for x in b['near']]
PY
  TIMEFORMAT='real %R user %U sys %S'
  { time timeout 360s env SCOPE_BATCH=24 SCOPE_THREADS=1 SCOPE_LAZY_INVERSE=1 SCOPE_CELL_INVERSE=1 PREFERENCE_LIVE=1 PREFERENCE_VERIFIED=1 "$D/scope" candidate.dat seed.bin "$target/entry.json.demand" 90000 "$target/out.bin" regular >"$target/scope.jsonl" 2>"$target/scope.err"; } 2>"$target/scope.time"
  ) >"$target/run.log" 2>&1 && e=0 || e=$?
  echo "$e" >"$target/exit"
done
date -u +%FT%TZ >end.utc
