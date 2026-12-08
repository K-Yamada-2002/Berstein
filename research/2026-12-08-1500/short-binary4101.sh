#!/bin/bash
set -euo pipefail
P=$(realpath ../numeric_20261207_2200); W=/tmp/ber1207e/today;D=$W/short-low/binary-4101;mkdir -p "$D"
AT="$P/main/research/2026-11-29-evening-palindrome/src"; E="$P/main/research/2026-12-03-w13-closed/src/audit-split-physical.mjs"
S=$PWD;ROOT=121/211;L=410099/100000;H=410101/100000
cd "$D";date -u +%FT%TZ >start.utc
MARKED_ENTRY_SPEC="$ROOT" python3 "$S/generate-directed.py" base 3 --memory 2 --depth 4 --spine 10 --width 110 --pitch 51/50 --shape-steps 15 --grid 32 > graph.log
python3 "$AT/bands-atomic.py" base atom >> graph.log
python3 "$AT/add-balanced.py" atom candidate 3/2 >> graph.log
python3 "$S/audit-directed.py" candidate.dat candidate.json > atlas.json
python3 - <<'PY'
from pathlib import Path
n,e,L,H,t,_,_=map(int,Path('candidate.dat').open().readline().split()[1:])
Path('seed.bin').write_bytes(b'\1'*(n*n*(H-L+1)*t))
PY
PREFER_BALANCE=1 MIN_DEMAND=1 python3 "$P/entry-split.py" candidate.dat candidate.json "$ROOT" "$L" "$H" 7 seed.bin entry.json yes > search.json
node "$E" candidate.dat candidate.json seed.bin entry.json "$L" "$H" "$ROOT" > entry-audit.json
set +e
IGNORE_ROOTS=1 SAVE_EVERY=1 nice -n 4 "$P/finder-bitband" candidate.dat seed.bin entry.json.demand 20 2 fixed.bin > global.jsonl 2>global.err
e=$?;set -e;echo "$e" >global.exit;date -u +%FT%TZ > end.utc
[[ $e = 0 && -s fixed.bin ]] || exit "$e"
node "$E" candidate.dat candidate.json fixed.bin entry.json "$L" "$H" "$ROOT" > final-entry-audit.json
states=$(awk 'NR==1{print $2*$2}' candidate.dat)
/tmp/ber1207e/current/stock-reclose candidate.dat fixed.bin 0 "$states" fixed.bin > independent.jsonl 
