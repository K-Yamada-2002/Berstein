#!/usr/bin/env bash
set -euo pipefail
here=$(cd -- "$(dirname -- "$0")" && pwd)
old="$here/../2026-12-01-evening-numerical"
: "${PRE:?set PRE to the pinned #44 source directory from main}"
: "${BOOK44:?set BOOK44 to independently verified raw #44 adopted.bin}"
g=$(realpath -m "$1");mkdir -p "$g"
cd "$g"
[[ $(sha256sum "$BOOK44"|cut -d' ' -f1) == fa8261bc0b8f3a305010db584f4acea02e12716bbc811fd9fb264985a837a63f ]]
python3 -B "$PRE/generate-selective.py" base 1313,21312,311131213,312131113,3131,131212131 --memory 2 --depth 4 --spine 10 --width 140 --pitch 51/50 --shape-steps 10 --grid 32
python3 -B "$PRE/bands-atomic.py" base atom
python3 -B "$PRE/add-balanced.py" atom full 3/2
python3 -B "$old/source/restrict-product.py" full candidate "$BOOK44" mask.bin split 2121311131212
python3 "$here/audit-product.py" full candidate
python3 - "$here/logs/blocker-W13split-broad-chain.json" "$here/logs/blocker-W13split-demand-graft.json" <<'PY'
from pathlib import Path
from fractions import Fraction as F
import hashlib,json,sys
M=Path('mask.bin').read_bytes()
for f,s in zip(sys.argv[1:],('broad-demand.bin','demand.bin')):
 x=json.load(open(f));x=x['chain'] if isinstance(x,dict) else [x]
 D=bytearray(len(M))
 for o in x:
  a,i,b=o[-3:];assert all(M[i:i+b-a+1]);D[i:i+b-a+1]=b'\1'*(b-a+1)
 Path(s).write_bytes(D)
 print(s,sum(D),hashlib.sha256(D).hexdigest())
PY
sha256sum candidate.dat mask.bin
