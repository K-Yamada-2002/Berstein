#!/bin/bash
set -euo pipefail
unset PYTHONOPTIMIZE AUDIT_BIN_LO AUDIT_BIN_HI
export LC_ALL=C
here=$(cd -- "$(dirname -- "$0")"&&pwd)
root=$(cd -- "$here/../.."&&pwd)
atlas="$root/research/2026-11-29-evening-palindrome/src"
r7="$root/research/2026-12-06-r7-outward/src"
entry="$root/research/2026-12-03-w13-closed/src/audit-split-physical.mjs"
case ${1-} in ''|--prepare-only);;*)exit 2;;esac
work=${AUDIT_WORKDIR:-}
if [[ -z "$work" ]];then work=$(mktemp -d);trap 'rm -rf -- "$work"' EXIT;fi
mkdir -p "$work";cd "$work"
python3 -B "$atlas/generate-selective.py" base 1313,21312,311131213,312131113,3131,131212131 \
 --memory 2 --depth 4 --spine 10 --width 140 --pitch 51/50 --shape-steps 10 --grid 32
python3 -B "$atlas/bands-atomic.py" base atom
python3 -B "$atlas/add-balanced.py" atom full 3/2
python3 -B "$atlas/audit-input-unfolded.py" full.dat full.json
A=(3121213 13111312121213 31113121212131113121212 131212121311131212 1323121212131113121212121)
B="1313,3131,21312,311131213,312131113,131212131,$(IFS=,;echo "${A[*]}")"
truncate -s "$((60*60*281*32))" zeros.bin
python3 -B "$r7/directional-overlay.py" full candidate zeros.bin shape.bin split "${A[@]}"
rm zeros.bin shape.bin
python3 -B "$r7/audit-outward.py" full candidate >atlas.json
cmp atlas.json "$here/receipts/atlas.json"
cat "$here"/bitmap/adopted.bits.xz.b64.part-* >adopted.b64
python3 -B "$here/src/unpack-bitmap.py" adopted.b64 ratio-clean.bin "$(awk '$2=="ratio-clean.bin"{print $1}' "$here/input-sha256.txt")"
rm adopted.b64
sha256sum -c "$here/input-sha256.txt"
LO=218673659249/50000000000
STRICT=874694637/200000000
HI=437347324127/100000000000
node "$entry" candidate.dat candidate.json ratio-clean.bin "$here/entry.json" "$LO" "$HI" 11133/12132 >physical-entry.json
cmp physical-entry.json "$here/receipts/exact-cap-entry.json"
python3 "$here/src/marked-exact-envelope.py" "$B" 11133/12132 110 >marked-input.json
node "$here/src/audit-marked-general.mjs" marked-input.json >marked-cap.json
cmp marked-cap.json "$here/receipts/marked-cap.json"
python3 -B "$r7/outward-guard.py" "$STRICT" 34 11133/12132 "$B" > finite-guard.py.json
node "$r7/outward-guard.mjs" "$STRICT" 34 11133/12132 "$B" > finite-guard.js.json
cmp finite-guard.py.json "$here/receipts/finite-guard.py.json"
cmp finite-guard.js.json "$here/receipts/finite-guard.js.json"
python3 - "$LO" "$HI" "$STRICT" <<'PY'
from fractions import Fraction as F
from math import isqrt
import sys,json
j=json.load(open('marked-cap.json')); assert j['passed']
a,b=map(F,j['exact_range']); lo,hi,strict=map(F,sys.argv[1:]);assert lo<a<=b<strict
assert len(j['critical'])==2
for edge in j['critical']:
 p,q=F(3),F(0)
 for side in ('left','right'):
  z,w,d,v=map(int,edge[side]['surd']);assert d==1440
  p+=F(z,v);q+=F(12*w,v)
 assert p==F(19900228285,4546289982) and q==F(-5423609,4546289982)
right=[e for e in j['critical'] if all(v[0]=='R' for v in e['edge'])]
assert j['right_strongly_connected'] and len(right)==1
pre,cycle=right[0]['right']['ray']
assert pre.startswith('111') and cycle=='2313' and '111' not in cycle*2
for f in ('finite-guard.py.json','finite-guard.js.json'):
 q=json.load(open(f));assert q['passed'] and q['root']==['11133','12132'] and F(q['threshold'])==strict
# Enclose the new exact cap and the older certified left reach g.
D=10**30
def root(n):
 k=isqrt(n*D*D);return F(k,D),F(k+1,D)
a,b=root(10);c,d=root(252590)
assert lo < (19900228285-5423609*b)/4546289982 <= (19900228285-5423609*a)/4546289982 < F('4.373473184980353028') < strict
g0=3+(1234-2*b)/1677+(-2131+6*c)/1379
g1=3+(1234-2*a)/1677+(-2131+6*d)/1379
assert strict<g0<=g1<hi
PY
if [[ "${1-}" == --prepare-only ]];then echo 'Preparation, guard, exact overlap and physical entry only; closure not checked.';exit 0;fi
echo "$(cat "$here/audit-source-sha256.txt")  $atlas/audit-closure.cpp" | sha256sum -c -
jobs=${AUDIT_JOBS:-2}; [[ "$jobs" =~ ^[1-9][0-9]*$ && "$jobs" -le 32 ]]
"${CXX:-g++}" -std=c++17 -O3 -DNDEBUG "$atlas/audit-closure.cpp" -o stock-reclose
bash "$r7/fixed-stock.sh" . ratio-clean.bin "$jobs" >closure.json
python3 - <<'PY'
import json
j=json.load(open('closure.json'));assert j['passed'] and j['sizes']==[170**2,3613048]
print(json.dumps({k:j[k]for k in ('passed','sizes','input_sha256','mask_sha256')}))
PY
