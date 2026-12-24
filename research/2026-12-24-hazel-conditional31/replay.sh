#!/usr/bin/env bash
set -euo pipefail
here=$(dirname "$(realpath "$0")")
base=$(realpath "$1")
out=$(realpath -m "$2")
test ! -e "$out"; mkdir -p "$out/outY"
for n in chart shape.mask geometry.mask state-map.json root-bindings.json;do cp "$base/$n" "$out/outY/";done
cp "$here/receipts/Y.json" "$out/Y.json"
cp "$here/source/"* "$out/"
cd "$out"
python3 -B language_inclusion.py > y58-language.log
grep -q '131211231' y58-language.log
python3 -B build_conditional31_v2.py > conditional31-v2-receipt.json
python3 -B shape_mask.py out70 16 6 > out70/shape-summary.json
python3 - <<'PY'
from pathlib import Path
import json
a=Path('outY/shape.mask').read_text().split()[2:];b=Path('out70/shape.mask').read_text().split()[2:];m=json.load(open('conditional31-v2.json'))
changed=[]
for i,z in enumerate(m):
 j=z['base'];u=''.join('1'if '1'in(x,y)else'0'for x,y in zip(a[j],b[i]))
 if u!=a[j]:changed.append([i,j,a[j],u])
 b[i]=u
Path('out70/shape.mask').write_text(f'{len(b)} 16\n'+'\n'.join(b)+'\n')
assert not changed
Path('out70/changed-shapes.json').write_text(json.dumps(changed))
PY
python3 -B audit_shape_70.py out70/chart out70/shape.mask out70/state-map.json > out70/shape-audit.json
for n in conditional31-v2.json conditional31-v2-receipt.json;do cmp "$n" "$here/receipts/$n";done
for n in chart geometry.mask root-bindings.json shape.mask state-map.json changed-shapes.json shape-summary.json shape-audit.json;do cmp "out70/$n" "$here/receipts/$n";done
echo 'Independent conditional 31 bridge static receipts identical.'
