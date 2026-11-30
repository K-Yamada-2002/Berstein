#!/usr/bin/env bash
# Set REPO to the private repository with both #44 and this draft's files.
set -euo pipefail
A=$(cd -- "$(dirname -- "$0")" && pwd)
REPO=${REPO:-$(cd "$A/../.." && pwd)}
PRE="$REPO/research/2026-11-29-evening-palindrome/src"
OLD="$REPO/research/2026-11-28-evening-lower-charts/src"
ADAP="$REPO/research/2026-11-29-evening-adaptive/src"
W=$(realpath "${1:-$(mktemp -d)}")
mkdir -p "$W"/{four,six,four-d5,four-wide,mode-switch,mixed,ref/src}
cp "$PRE/generate-selective.py" "$W/ref/src/"
cp "$A/widen-ratio.py" "$W/"
restore(){
 python3 - "$A/archive-data" "$1" "$2" <<'PY'
import hashlib,lzma,json,base64,sys
from pathlib import Path
root,name,dest=sys.argv[1:]
meta=json.loads(Path(root,name+'.json').read_text())
parts=sorted(Path(root).glob(name+'.b64.part-*'))
assert len(parts)==meta['parts']
data=lzma.decompress(base64.b64decode(b''.join(p.read_bytes() for p in parts)))
assert len(data)==meta['byte_count'] and data.count(1)==meta['adopted']
assert hashlib.sha256(data).hexdigest()==meta['mask_sha256']
Path(dest).write_bytes(data)
PY
}
B4=1313,21312,3131,31113
B6=1313,21312,311131213,312131113,3131,31113
gen(){
 local dir=$1 bans=$2 depth=$3 width=$4
 (
  cd "$W/$dir"
  python3 -B "$PRE/generate-selective.py" base "$bans" --memory 2 --depth "$depth" --spine 10 --width "$width" --pitch 51/50 --shape-steps 10 >gen.log
  python3 -B "$PRE/bands-atomic.py" base atom
  python3 -B "$PRE/add-balanced.py" atom candidate 3/2
 )
}
gen four "$B4" 4 140
gen six "$B6" 4 140
gen four-d5 "$B4" 5 140
gen four-wide "$B4" 5 190
restore four-first "$W/four/pilot.bin"
c++ -std=c++17 -O3 "$PRE/audit-closure.cpp" -o "$W/audit"
for x in four six; do
 (
  cd "$W/$x"
  python3 -B "$A/audit-input-redundant.py" candidate.dat candidate.json
  python3 -B "$PRE/pad-live-ternary.py"
  b=$B4; [[ "$x" == four ]] || b=$B6
  python3 -B "$PRE/guard-finite.py" "$b" 20 10933/2500 111332/121321 111321/121331
 )
done
cd "$W/four-wide"
python3 - <<'PY'
from pathlib import Path
m=bytearray(Path('../four/pilot.bin').read_bytes())
ix=lambda g,k,t:(g*281+k+140)*32+t
child=ix(472,69,15);parent=ix(382,-61,4)
assert m[child] and m[parent]
for lbl,off in [('root',parent),('kid',child)]:
 n=bytearray(len(m));n[off]=1;Path(lbl+'-par0.bin').write_bytes(n)
 b=m.copy()
 if lbl=='root':b[child]=0
 Path(lbl+'-in0.bin').write_bytes(b)
PY
for k in root kid;do
 python3 -B "$W/widen-ratio.py" ../four-d5/candidate stretch 190 "$k-in0.bin" 1 "$k-w.bin"
 python3 -B "$W/widen-ratio.py" ../four-d5/candidate stretch 190 "$k-par0.bin" 0 "$k-p.bin"
 cmp stretch.dat candidate.dat
done
python3 -B "$A/four-wide/min-wide.py" >min-wide.log
grep -E 'first_symmetric|min_left|min_right' min-wide.log
cd "$W/mixed"
printf '%s\n' '123,131,133,213,232,233,312,313,321,323,331,332,333' >255328.bans
printf '%s\n' '131,133,213,223,232,233,312,313,322,323,331,332,333' >259392.bans
cd "$W/mode-switch"
cp "$A/mode-switch/"{switch-chart.py,audit-switch.py,minimal-switch.py} .
python3 -B switch-chart.py fixed 0 190
python3 -B switch-chart.py switched 1 190
python3 -B audit-switch.py switched
restore mode-cloned cloned.bin
restore mode-selected all-local.bin
for x in fixed switched;do
 rc=0; ../audit "$x.dat" cloned.bin 0 1024 all-local.bin >"$x.log" 2>&1||rc=$?
 [[ "$x" == fixed && "$rc" == 1 || "$x" == switched && "$rc" == 0 ]]
 tail -n1 "$x.log"
done
python3 -B minimal-switch.py
printf 'Finite controls only, not stable successor closure. Working files: %s\n' "$W"
