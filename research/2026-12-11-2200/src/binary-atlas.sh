#!/bin/bash
set -euo pipefail
D=$(cd "$(dirname "$0")/.." && pwd)
dep=$1;pitch=$2;width=$3
A="$D/replay/research/2026-11-29-evening-palindrome/src"
mkdir -p "$D/local42/binary-d$dep";cd "$D/local42/binary-d$dep"
date -u +%FT%TZ >start.utc
python3 "$A/generate-selective.py" base 3 --memory 2 --depth "$dep" --spine 10 --width "$width" --pitch "$pitch" --shape-steps 10 --grid 32 >graph.log
python3 "$A/bands-atomic.py" base atom >>graph.log
python3 "$A/add-balanced.py" atom candidate 3/2 >>graph.log
python3 "$A/audit-input-unfolded.py" candidate.dat candidate.json >atlas.json
python3 - <<'PY'
from pathlib import Path
n,e,l,h,t,_,_=map(int,Path('candidate.dat').open().readline().split()[1:])
Path('seed.bin').write_bytes(b'\x01'*(n*n*(h-l+1)*t))
PY
TIMEFORMAT='real %R user %U sys %S'
{ time timeout 1600s python3 "$D/new/full-stock-prune.py" "$D/stock-reclose" candidate.dat seed.bin stock-final.bin 15 >stock.jsonl; } 2>stock.time
date -u +%FT%TZ >end.utc
