#!/bin/bash
set -euo pipefail
P=$(realpath ../numeric_20261207_2200)
W=/tmp/ber1207e/today;D=$W/short-low/branch-$1${BRANCH_SUFFIX:-};mkdir -p "$D"
AT="$P/main/research/2026-11-29-evening-palindrome/src"
E="$P/main/research/2026-12-03-w13-closed/src/audit-split-physical.mjs"
S=$PWD;C=$W/short-low/marks-4.1.json
I="$1"
B=$(jq -r --argjson i "$I" '.guards[]|select(.rank==$i)|.bans|join(",")' "$C")
ROOT=${ENTRY_OVERRIDE:-$(jq -r --argjson i "$I" '.guards[]|select(.rank==$i)|.root|join("/")' "$C")}
L=819999/200000;H=820001/200000
cd "$D";date -u +%FT%TZ >start.utc
MARKED_ENTRY_SPEC="$ROOT" python3 "$S/generate-directed.py" base "$B" --memory 2 --depth 4 --spine 10 --width 110 --pitch 51/50 --shape-steps 15 --grid 32 > graph.log
python3 "$AT/bands-atomic.py" base atom >>graph.log
python3 "$AT/add-balanced.py" atom candidate 3/2 >>graph.log
python3 "$S/audit-directed.py" candidate.dat candidate.json > atlas.json
python3 "$S/marked-exact-envelope.py" "$B" "$ROOT" 120 >guard.json
node "$S/audit-marked-general.mjs" guard.json >guard-independent.json
python3 - "$L" <<'PY'
from pathlib import Path
import json,sys
from fractions import Fraction
assert Fraction(json.load(open('guard-independent.json'))['exact_range'][1])<Fraction(sys.argv[1])
n,e,L,H,t,_,_=map(int,Path('candidate.dat').open().readline().split()[1:])
Path('seed.bin').write_bytes(b'\1'*(n*n*(H-L+1)*t))
PY
PREFER_BALANCE=1 MIN_DEMAND=1 python3 "$P/entry-split.py" candidate.dat candidate.json "$ROOT" "$L" "$H" 7 seed.bin entry.json yes > search.json
node "$E" candidate.dat candidate.json seed.bin entry.json "$L" "$H" "$ROOT" > entry-audit.json
set +e
PREFERENCE_LIVE=1 PREFERENCE_VERIFIED=1 SCOPE_REOPEN_FIRST=1 PREFERENCE_ORBITS=1 SCOPE_BATCH=48 SCOPE_THREADS=3 SCOPE_CHECKPOINT="$D/scope.zst" SCOPE_CHECKPOINT_ZSTD=1 SCOPE_CHECKPOINT_EVERY=30000 SCOPE_LAZY_INVERSE=1 SCOPE_CELL_INVERSE=1 nice -n 5 "$W/scope-orbit-preference" candidate.dat seed.bin entry.json.demand 150000 scope.bin regular > scope.jsonl 2>scope.err
e=$?;set -e;echo "$e" >scope.exit;date -u +%FT%TZ > end.utc
[[ $e = 0 ]] || exit "$e"
node "$E" candidate.dat candidate.json scope.bin entry.json "$L" "$H" "$ROOT" > final-entry-audit.json
states=$(awk 'NR==1{print $2*$2}' candidate.dat)
for i in 0 1 2;do a=$((states*i/3));b=$((states*(i+1)/3)); /tmp/ber1207e/current/stock-reclose candidate.dat scope.bin "$a" "$b" scope.bin >"shard-$i.out" 2>"shard-$i.err" & jobs[i]=$!;done
for i in 0 1 2;do wait "${jobs[i]}";done
echo 0 > audit.exit
