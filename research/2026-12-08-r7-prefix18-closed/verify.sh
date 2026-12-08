#!/bin/bash
# Fixed-input independent replay, with an optional preparation-only check.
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
A=(3121213 13111312121213 31113121212131113121212 131212121311131212)
B="1313,3131,21312,311131213,312131113,131212131,$(IFS=,;echo "${A[*]}")"
truncate -s "$((60*60*281*32))" zeros.bin
python3 -B "$r7/directional-overlay.py" full candidate zeros.bin shape.bin split "${A[@]}"
rm zeros.bin shape.bin
python3 -B "$r7/audit-outward.py" full candidate >atlas.json
cmp atlas.json "$here/receipts/atlas.json"
cat "$here"/bitmap/adopted.bits.xz.b64.part-* >adopted.b64
python3 -B "$atlas/pack.py" unpack adopted.b64 adopted.bin "$(awk '$2=="adopted.bin"{print $1}' "$here/input-sha256.txt")"
rm adopted.b64
sha256sum -c "$here/input-sha256.txt"
LO=2186736620631/500000000000
HI=109336921/25000000
node "$entry" candidate.dat candidate.json adopted.bin "$here/entry.json" "$LO" "$HI" 11133/12132 >physical-entry.json
cmp physical-entry.json "$here/receipts/physical-entry.json"
python3 "$here/src/marked-exact-envelope.py" "$B" 11133/12132 120 >marked-input.json
node "$here/src/audit-marked-general.mjs" marked-input.json >marked-cap.json
cmp marked-cap.json "$here/receipts/marked-cap.json"
python3 - "$LO" "$HI" <<'PY'
from fractions import Fraction as F
from math import isqrt
import sys,json
j=json.load(open('marked-cap.json'));assert j['passed']
lo,hi=map(F,j['exact_range']);assert F(sys.argv[1])<lo<=hi<F(sys.argv[2])
assert len(j['critical'])==2
for r in j['critical']:
 a0=F(3);d0={10:F(0),252590:F(0)}
 for k in ('left','right'):
  a,b,d,c=map(int,r[k]['surd']);a0+=F(a,c)
  cls=[(q,isqrt(q*d))for q in d0 if isqrt(q*d)**2==q*d]
  assert len(cls)==1
  q,t=cls[0];d0[q]+=F(b*t,q*c)
 assert a0==F(5065748,2312583) and d0=={10:F(-2,1677),252590:F(6,1379)}
PY
if [[ "${1-}" == --prepare-only ]];then echo 'Only preparation/guard/entry were replayed; successor closure was not checked.';exit 0;fi
echo "$(cat "$here/audit-source-sha256.txt")  $atlas/audit-closure.cpp" | sha256sum -c -
jobs=${AUDIT_JOBS:-4};[[ "$jobs" =~ ^[1-9][0-9]*$ && "$jobs" -le 32 ]]
"${CXX:-g++}" -std=c++17 -O3 -DNDEBUG "$atlas/audit-closure.cpp" -o stock-reclose
bash "$r7/fixed-stock.sh" . adopted.bin "$jobs" >closure.json
python3 - <<'PY'
import json
j=json.load(open('closure.json'));assert j['passed'] and j['sizes']==[126**2,3086986]
print(json.dumps({k:j[k]for k in ('passed','sizes','input_sha256','mask_sha256')}))
PY
