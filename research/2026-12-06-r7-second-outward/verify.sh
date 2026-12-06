#!/usr/bin/env bash
# Reconstruct independently audited semantics and verify the frozen fixed family.
set -euo pipefail
unset PYTHONOPTIMIZE AUDIT_BIN_LO AUDIT_BIN_HI
export LC_ALL=C
here=$(cd -- "$(dirname -- "$0")" && pwd)
repo=$(cd -- "$here/../.." && pwd)
atlas="$repo/research/2026-11-29-evening-palindrome/src"
prior="$repo/research/2026-12-06-r7-outward/src"
sharp="$repo/research/2026-12-06-r7-outward-sharp"
entry="$repo/research/2026-12-03-w13-closed/src/audit-split-physical.mjs"
case ${1-} in ''|--local-only) ;; *) exit 2;; esac
work=${AUDIT_WORKDIR:-}
if [[ -z "$work" ]]; then work=$(mktemp -d); trap 'rm -rf -- "$work"' EXIT; fi
mkdir -p "$work"; cd -- "$work"
W=31113121212131113121212
B=1313,3131,21312,311131213,312131113,131212131,3121213,13111312121213,"$W"
read -r LO HI <"$here/exact-thresholds.txt"
U=109336921/25000000
python3 -B "$atlas/generate-selective.py" base 1313,21312,311131213,312131113,3131,131212131 \
  --memory 2 --depth 4 --spine 10 --width 140 --pitch 51/50 --shape-steps 10 --grid 32
python3 -B "$atlas/bands-atomic.py" base atom
python3 -B "$atlas/add-balanced.py" atom full 3/2
python3 -B "$atlas/audit-input-unfolded.py" full.dat full.json
truncate -s "$((60*60*281*32))" zero-seed.bin
python3 -B "$prior/directional-overlay.py" full candidate zero-seed.bin unused.bin split 3121213 13111312121213 "$W"
python3 -B "$prior/audit-outward.py" full candidate
rm -- zero-seed.bin unused.bin
cat "$here"/bitmap/adopted.bits.xz.b64.part-* > adopted.b64
base64 -d adopted.b64 | xz -dc > adopted.bin
echo "$(cat "$here/mask-sha256.txt")  adopted.bin" | sha256sum -c -
sha256sum -c "$here/input-sha256.txt"
node "$entry" candidate.dat candidate.json adopted.bin "$here/entry.json" "$LO" "$U" 11133/12132
# The lower rational is selected *below* the exact cap, so one
# unresolved bulk window is expected in the finite checker and is
# subsequently handled exactly. Do not treat that one failure as acceptance.
rc=0
python3 -B "$prior/outward-guard.py" "$LO" 24 11133/12132 "$B" > finite-exceptions-py.json || rc=$?
[[ $rc == 1 ]]
node "$sharp/outward-sharp.mjs" "$LO" 24 11133/12132 "$B" > finite-exceptions-js.json
python3 -B "$here/src/refinement-exact-cap.py" finite-exceptions-py.json finite-exceptions-js.json > exact-cap.json
cmp exact-cap.json "$here/proof-exact.json"
node "$here/src/check-exact-cap.mjs" finite-exceptions-js.json exact-cap.json
python3 -B "$here/src/periodic-left.py" "$here" > periodic-left.json
cmp periodic-left.json "$here/periodic-left.json"
node "$here/src/periodic-left-independent.mjs" periodic-left.json finite-exceptions-py.json
python3 -B - "$LO" "$HI" "$U" <<'PY'
from fractions import Fraction as Q
import json,sys
lo,hi,u=map(Q,sys.argv[1:])
j=json.load(open('exact-cap.json'));a,b=map(Q,j['bracket'])
assert j['threshold_leq_lower'] and j['strict_crossing']
assert lo<a<=b<hi<Q('4.3734767033560412904')<Q('4.3734767033560412905')<u
PY
python3 -B "$prior/outward_seams.py" "$B" 24 > seams.json
node "$prior/independent_outward_seams.mjs" seams.json
python3 -B - <<'PY'
from pathlib import Path
b=Path('adopted.bin').read_bytes()
assert len(b)==110*110*281*32 and set(b)=={0,1} and b.count(1)==7_130_815
PY
[[ ${1-} == --local-only ]] && exit 0
echo "$(cat "$here/audit-source-sha256.txt")  $atlas/audit-closure.cpp" | sha256sum -c -
"${CXX:-g++}" -std=c++17 -O3 -DNDEBUG "$atlas/audit-closure.cpp" -o stock-reclose
bash "$prior/fixed-stock.sh" . adopted.bin "${AUDIT_JOBS:-5}"
