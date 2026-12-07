#!/usr/bin/env bash
set -euo pipefail
unset PYTHONOPTIMIZE AUDIT_BIN_LO AUDIT_BIN_HI
export LC_ALL=C
here=$(cd -- "$(dirname -- "$0")" && pwd)
repo=$(cd -- "$here/../.." && pwd)
outward="$repo/research/2026-12-06-r7-outward/src"
atlas="$repo/research/2026-11-29-evening-palindrome/src"
entry="$repo/research/2026-12-03-w13-closed/src/audit-split-physical.mjs"
previous="$repo/research/2026-12-07-r7-prefix20"
case ${1-} in ''|--local-only) ;; *) exit 2;; esac
work=${AUDIT_WORKDIR:-}
if [[ -z "$work" ]];then work=$(mktemp -d);trap 'rm -rf -- "$work"' EXIT;fi
mkdir -p "$work/previous";cd -- "$work"
workers=${AUDIT_JOBS:-4}
[[ "$workers" =~ ^[1-4]$ ]]
AUDIT_WORKDIR="$PWD/previous" bash "$previous/verify.sh" --local-only
python3 - "$here/config.json" <<'PY' > parameters
import sys,json,re
from fractions import Fraction
c=json.load(open(sys.argv[1]));a=c['additional_bans'];F=Fraction
assert all(re.fullmatch('[123]+',w) for w in a) and len(a)==len(set(a)) and a
assert F(c['lower'])<F('4.373473940903')<F(c['upper'])
assert 5<=c['radius']<=40
for v in (c['lower'],c['upper'],c['radius'],*a):print(v)
PY
mapfile -t p < parameters
L=${p[0]};H=${p[1]};r=${p[2]}; A=("${p[@]:3}")
B="1313,3131,21312,311131213,312131113,131212131,$(IFS=,;echo "${A[*]}")"
base=previous/previous/previous/full
truncate -s "$((60*60*281*32))" base-zeros.bin
python3 -B "$outward/directional-overlay.py" "$base" candidate base-zeros.bin projected-zeros.bin split "${A[@]}"
python3 -B "$outward/audit-outward.py" "$base" candidate
rm -- base-zeros.bin projected-zeros.bin
python3 -B "$here/src/project.py" previous/candidate candidate previous/adopted.bin projected.bin changed-sides.txt > projection-live.json
cmp projection-live.json "$here/receipts/projection.json"
cat "$here/bitmap/"removed.u32gap.xz.b64.part-* | base64 -d | xz -dc > removed.u32gap
python3 -B "$here/src/removed.py" apply projected.bin adopted.bin removed.u32gap
grep -Fv "  affected.bin" "$here/input-sha256.txt" | sha256sum -c -
node "$entry" candidate.dat candidate.json adopted.bin "$here/receipts/entry.json" "$L" "$H" 11133/12132
python3 -B "$outward/outward-guard.py" "$L" "$r" 11133/12132 "$B" > guard-python.json
node "$outward/outward-guard.mjs" "$L" "$r" 11133/12132 "$B" > guard-independent.json
python3 -B "$outward/outward_seams.py" "$B" "$r" > seams.json
node "$outward/independent_outward_seams.mjs" seams.json
echo "$(cat "$here/audit-source-sha256.txt")  $atlas/audit-closure.cpp" | sha256sum -c -
compiler=${CXX:-g++}
"$compiler" -std=c++17 -O3 -DNDEBUG "$atlas/audit-closure.cpp" -o stock-reclose
if [[ ${FULL_REPLAY:-0} == 1 && ${1-} != --local-only ]];then
  bash "$outward/fixed-stock.sh" . adopted.bin "$workers"
  exit 0
fi
python3 - "$atlas/audit-closure.cpp" "$here/src/check-transfer.inc" <<'PY'
from pathlib import Path
import sys
p,q=map(Path,sys.argv[1:]);s=p.read_text()
assert s.count("int main(int argc,char** argv)")==1
Path('transfer.cpp').write_text(s.split("int main(int argc,char** argv)")[0]+q.read_text())
PY
"$compiler" -std=c++17 -O3 -DNDEBUG -pthread transfer.cpp -o check-transfer
python3 - "$here/receipts/projection.json" "$here/receipts/parents.txt" <<'PY'
import json,sys
j=json.load(open(sys.argv[1]))
assert open(sys.argv[2]).read().split()==list(map(str,j['parents']))
PY
./check-transfer previous/candidate.dat previous/adopted.bin candidate.dat adopted.bin "$here/receipts/parents.txt" affected.bin "$workers" > transfer.json
sha256sum -c "$here/input-sha256.txt"
cmp transfer.json "$here/receipts/transfer.json"
[[ ${1-} == --local-only ]] && exit 0
n=$(awk 'NR==1 {print $2;exit}' candidate.dat); n=$((n*n))
declare -a pid=()
for ((i=0;i<workers;i++));do
 l=$((i*n/workers));h=$(((i+1)*n/workers))
 ./stock-reclose candidate.dat adopted.bin "$l" "$h" affected.bin >"stock-$l-$h.jsonl" 2>&1 &
 pid+=("$!")
done
for c in "${pid[@]}";do wait "$c";done
sha256sum -c "$here/input-sha256.txt"
python3 - "$n" "$workers" <<'PY'
import json,sys,numpy as np
from pathlib import Path
n,w=map(int,sys.argv[1:])
s=281*32
a=np.memmap('adopted.bin',dtype='uint8',mode='r')
b=np.memmap('affected.bin',dtype='uint8',mode='r')
assert len(a)==len(b)==n*s and np.all(b<=a)
t=json.load(open('transfer.json'));out=[]
for i in range(w):
 l,h=i*n//w,(i+1)*n//w
 z=json.loads(Path(f'stock-{l}-{h}.jsonl').read_text().splitlines()[-1])
 assert z['geometry_range']==[l,h] and z['passed'] and z['failed_cells']==0 and z['adopted_rows']==int(np.count_nonzero(b[l*s:h*s]))
 out.append(z)
assert sum(x['adopted_rows']for x in out)==t['changed_parent_rows']==int(np.count_nonzero(b))
assert t['changed_parent_rows']+t['unchanged_parent_rows']==int(np.count_nonzero(a))
print(json.dumps(dict(passed=True,partition=t,scopes=out)))
PY
