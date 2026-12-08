#!/bin/bash
# Prepare exact inputs, without asserting successor closure.
set -euo pipefail
unset AUDIT_BIN_LO AUDIT_BIN_HI PYTHONOPTIMIZE
here=$(cd -- "$(dirname "$0")" && pwd)
repo=$(cd -- "$here/../.." && pwd)
work=$(realpath -m "$1")
[[ ! -e "$work" ]] || { echo "use a new work directory" >&2;exit 2;}
mkdir -p "$work/release56" "$work/broad"
cd "$work/broad"
src="$repo/research/2026-12-06-r7-outward/src"
prev="$repo/research/2026-12-07-r7-prefix20"
AUDIT_JOBS=3 AUDIT_WORKDIR="$work/release56" bash "$prev/verify.sh" --local-only > baseline-rebuild.log
A=(3121213 13111312121213 31113121212131113121212 13121212131113121212 1213111312)
B="1313,3131,21312,311131213,312131113,131212131,$(IFS=,; echo "${A[*]}")"
base="$work/release56/previous/previous/full"
truncate -s "$((60*60*281*32))" zeros
python3 "$src/directional-overlay.py" "$base" candidate zeros just-shape.bin split "${A[@]}" >overlay.json
rm zeros just-shape.bin
python3 "$src/audit-outward.py" "$base" candidate >atlas-audit.json
python3 "$prev/src/project.py" "$work/release56/candidate" candidate "$work/release56/adopted.bin" projected.bin sides.txt > projection.json
lo=218666419513/50000000000;hi=109336921/25000000
PREFER_BALANCE=1 MIN_DEMAND=1 python3 "$here/entry-split.py" candidate.dat candidate.json 11133/12132 "$lo" "$hi" 0 projected.bin entry.json yes >entry-search.json
mv entry.json.demand demand.bin
node "$repo/research/2026-12-03-w13-closed/src/audit-split-physical.mjs" candidate.dat candidate.json projected.bin entry.json "$lo" "$hi" 11133/12132 > entry-audit.json
python3 "$src/outward-guard.py" "$lo" 28 11133/12132 "$B" >guard-python.json
node "$src/outward-guard.mjs" "$lo" 28 11133/12132 "$B" >guard-independent.json
python3 "$src/outward_seams.py" "$B" 28 >seams.json
node "$src/independent_outward_seams.mjs" seams.json >seams-audit.json
jq -r '.parents[]' projection.json >parent-map.txt
"$work/release56/check-transfer" "$work/release56/candidate.dat" "$work/release56/adopted.bin" candidate.dat projected.bin parent-map.txt affected.bin 3 > initial-transfer.json
python3 - <<'PY'
import numpy as n
p=n.memmap('projected.bin',mode='r',dtype='u1');a=n.memmap('affected.bin',mode='r',dtype='u1')
b=n.memmap('prefer-unchanged.bin',mode='w+',dtype='u1',shape=p.shape)
for i in range(0,len(p),2**20):
 x=p[i:i+2**20];y=a[i:i+2**20];assert n.all(y<=x);b[i:i+2**20]=x-y
b.flush()
PY
rm affected.bin
sha256sum candidate.dat candidate.json projected.bin demand.bin prefer-unchanged.bin > input-pins.txt
