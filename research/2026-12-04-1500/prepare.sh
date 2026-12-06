#!/usr/bin/env bash
set -euo pipefail
cd /tmp/bz0415
W=$PWD/repo/research/2026-12-03-w13-closed/src
S=$PWD/repo/research/2026-12-03-2200/below-left-edge
python3 -c 'import pathlib;pathlib.Path("base/all.bin").write_bytes(b"\1"*(60*60*281*32))'
for q in x5 y5;do
  E=12121; [[ $q == y5 ]] && E='3121213 21212'
  python3 "$W/restrict-product.py" base/full "$q/candidate" base/all.bin "$q/mask.bin" split $E > "$q/build.log"
  python3 "$W/audit-product.py" base/full "$q/candidate" >> "$q/build.log"
  python3 "$S/trim-entry.py" "$q" 4.373456,4.37347684 11133/12132 0 "$q/entry" "$q/mask.bin" 0 > "$q/entry.log"
  node "$W/audit-split-physical.mjs" "$q/candidate.dat" "$q/candidate.json" "$q/mask.bin" "$q/entry.json" 273341/62500 109336921/25000000 11133/12132 >> "$q/entry.log"
done
cat > pref.py <<'PY'
from pathlib import Path
import numpy as np,json,sys
q=Path(sys.argv[1])
A=json.loads(Path('base/candidate.json').read_text())['copied_base_states']
B=json.loads((q/'candidate.json').read_text())['copied_base_states']
D=np.fromfile('base/adopted.bin',dtype='u1').reshape(len(A),len(A),281,32)
V=np.zeros((60,60,281,32),dtype='u1')
for i,(a,_) in enumerate(A):
 for j,(b,_) in enumerate(A):V[a,b]|=D[i,j]
J=np.array([i for i,_ in B]);V[J[:,None],J[None,:]].tofile(q/'pref.bin')
PY
for q in x5 y5;do python3 pref.py "$q"; done
