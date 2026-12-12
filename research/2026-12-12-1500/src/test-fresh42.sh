#!/bin/bash
set -euo pipefail
D=$(cd "$(dirname "$0")" && pwd)
R="$D/replay/research"
A="$R/2026-11-29-evening-palindrome/src"; O="$R/2026-12-06-r7-outward/src"; E="$R/2026-12-03-w13-closed/src/audit-split-physical.mjs"
label=$1; bans=$2;shift 2
mkdir -p "$D/fresh42/$label";cd "$D/fresh42/$label"
python3 "$A/generate-selective.py" base "$bans" --memory 2 --depth 4 --spine 10 --width 105 --pitch 51/50 --shape-steps 10 --grid 32 >graph.log
python3 "$A/bands-atomic.py" base atom >>graph.log
python3 "$A/add-balanced.py" atom candidate 3/2 >>graph.log
python3 "$A/audit-input-unfolded.py" candidate.dat candidate.json >atlas.json
python3 - <<'PY'
from pathlib import Path
n,e,l,h,t,_,_=map(int,Path('candidate.dat').open().readline().split()[1:])
Path('seed.bin').write_bytes(b'\1'*(n*n*(h-l+1)*t))
PY
lo=840499/200000; hi=840501/200000
for root in "$@";do
 tag=${root//\//-};p="roots/$tag";mkdir -p "$p"
 python3 "$O/outward-guard.py" "$lo" 12 "$root" "$bans" >"$p/guard.py.json" 2>"$p/guard.py.error" || :
 node "$O/outward-guard.mjs" "$lo" 12 "$root" "$bans" >"$p/guard.js.json" 2>"$p/guard.js.error" || :
 if timeout 55s env PREFER_BALANCE=1 MIN_DEMAND=1 python3 "$D/new/entry-safe.py" candidate.dat candidate.json "$root" "$lo" "$hi" 6 seed.bin "$p/entry.json" yes >"$p/find.json" 2>"$p/find.err";then
  node "$E" candidate.dat candidate.json seed.bin "$p/entry.json" "$lo" "$hi" "$root" >"$p/entry.audit.json" 2>"$p/entry.audit.err" || :
 fi
done
