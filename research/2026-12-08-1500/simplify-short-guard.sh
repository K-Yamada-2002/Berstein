#!/bin/bash
set -euo pipefail
k="$1"
[[ "$k" =~ ^[0-9]+$ && "$k" -ge 10 && "$k" -lt 19 ]] || exit 2
main=$(realpath ../numeric_20261207_2200/main)
P=$(realpath ../numeric_20261207_2200)
R="$main/research/2026-12-06-r7-outward/src"
A="$main/research/2026-12-07-r7-prefix20/src"
E="$main/research/2026-12-03-w13-closed/src/audit-split-physical.mjs"
D=/tmp/ber1207e/today
X="$D/simplify-$k";B=/tmp/ber1207e/current
O="$D/sharp19"
mkdir "$X"
mapfile -t bans < <(jq -r '.bans[6:][]' "$D/short-family/marked-$k.json")
cd "$X"
truncate -s "$((60*60*281*32))" shape-seed.bin
python3 "$R/directional-overlay.py" "$B/previous/previous/full" candidate shape-seed.bin shape-out.bin split "${bans[@]}" >overlay.json
rm shape-seed.bin shape-out.bin
python3 "$R/audit-outward.py" "$B/previous/previous/full" candidate >atlas.json
python3 "$A/project.py" "$O/candidate" candidate "$O/adopted.bin" projected.bin sides.txt >projection.json
L=2186736620631/500000000000;H=109336921/25000000
PREFER_BALANCE=1 MIN_DEMAND=1 python3 "$P/entry-split.py" candidate.dat candidate.json 11133/12132 "$L" "$H" 0 projected.bin entry.json yes >entry-search.json
node "$E" candidate.dat candidate.json projected.bin entry.json "$L" "$H" 11133/12132 >entry-audit.json
jq -r '.parents[]' projection.json >parent-map.txt
"$B/check-transfer" "$O/candidate.dat" "$O/adopted.bin" candidate.dat projected.bin parent-map.txt affected.bin 3 >transfer.json
python3 - <<'PY'
import numpy as n
a=n.memmap('affected.bin',mode='r+',dtype='u1');b=n.memmap('projected.bin',mode='r',dtype='u1')
for i in range(0,len(a),2**20):
 x=a[i:i+2**20];y=b[i:i+2**20];assert n.all(x<=y);x[:]=y-x
a.flush()
PY
mv affected.bin prefer.bin
PREFERENCE_LIVE=1 PREFERENCE_VERIFIED=1 SCOPE_REOPEN_FIRST=1 PREFERENCE_ORBITS=1 PREFER_ATOMS="$X/prefer.bin" SCOPE_BATCH=48 SCOPE_THREADS=4 SCOPE_CHECKPOINT="$X/scope.zst" SCOPE_CHECKPOINT_ZSTD=1 SCOPE_CHECKPOINT_EVERY=40000 SCOPE_LAZY_INVERSE=1 SCOPE_CELL_INVERSE=1 "$D/scope-orbit-preference" candidate.dat projected.bin entry.json.demand 425000 scope.bin regular >scope.jsonl 2>scope.err
node "$E" candidate.dat candidate.json scope.bin entry.json "$L" "$H" 11133/12132 >final-entry-audit.json
