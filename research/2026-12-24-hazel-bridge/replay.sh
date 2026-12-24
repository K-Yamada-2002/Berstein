#!/usr/bin/env bash
set -euo pipefail
export BERSTEIN_REPO=$(realpath "$1")
here=$(dirname "$(realpath "$0")")
out=$(realpath -m "$2")
test ! -e "$out";mkdir -p "$out/P"
export P_BASE="$out/P" X_CONFIG="$here/receipts/X.json"
p="$BERSTEIN_REPO/research/2026-12-24-hazel-ratio-support"
xz -dc "$p/chart.xz" > "$P_BASE/chart"
cp "$p"/{shape.mask,geometry.mask,state-map.json} "$P_BASE/"
cp "$here"/source/* "$out/"
cd "$out"
python3 -B build_bridge.py > bridge.json
python3 -B shape_mask.py out 16 6 > out/shape-summary.json
python3 - <<'PY'
from pathlib import Path
import json,os
old=Path(os.environ['P_BASE']+'/shape.mask').read_text().split()[2:]
new=Path('out/shape.mask').read_text().split()[2:]
z=[];changed=[]
for i,(a,b) in enumerate(zip(old,new)):
 m=''.join('1'if '1'in(x,y)else'0'for x,y in zip(a,b));z.append(m)
 if m!=a:changed.append((i,a,m))
z+=new[len(old):];assert not changed
Path('out/shape.mask').write_text(f'{len(z)} 16\n'+'\n'.join(z)+'\n')
Path('out/changed-shapes.json').write_text(json.dumps(changed,indent=2))
PY
python3 -B audit_shape.py out/chart out/shape.mask out/state-map.json > out/shape-audit.json
python3 -B audit_bridge.py > out/audit-bridge.json
cmp bridge.json "$here/receipts/bridge.json"
for f in chart geometry.mask shape.mask state-map.json root-bindings.json changed-shapes.json shape-summary.json shape-audit.json audit-bridge.json;do cmp "out/$f" "$here/receipts/$f";done
g++ -std=c++17 -O3 transport.cpp -o transport
for D in 208 3328;do
 python3 - "$D" <<'PY'
import struct,sys
D=int(sys.argv[1]);s=D//208
h=[0x48475a31,53,419,D,16,8,1,73299,1,2,90*s,91*s,0,s,2*s,73299,90*s,90*s+1]
open('toy.bin','wb').write(struct.pack('<'+'I'*len(h),*h))
PY
 ./transport toy.bin toy-new.bin
 python3 - "$D" <<'PY'
import struct,sys
D=int(sys.argv[1]);s=D//208
h=[0x48475a31,57,419,D,16,8,1,76651,1,2,90*s,91*s,0,s,2*s,76651,90*s,90*s+1]
assert open('toy-new.bin','rb').read()==struct.pack('<'+'I'*len(h),*h)
PY
done
test "$(echo '73299 1450 1451'|python3 -B remap_text.py --root)" = '76651 1450 1451'
echo 'All geometry-preservation, graph containment, shape support and checkpoint remapping controls passed.'
