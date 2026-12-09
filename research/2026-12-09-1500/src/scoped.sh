#!/bin/bash
set -euo pipefail
d=/tmp/ber-dec9-1500;k=$1; n=$2; mode=${3:-normal}
cd "$d/$k";test -s physical.json
date -u +%FT%TZ > "$mode.begin"
jq -r '.parents[]' projection.json > parents
"$d/check-transfer" "$d/base18/candidate.dat" "$d/base18/adopted.bin" candidate.dat projected.bin parents affected.bin 2 > transfer.json
if [[ "$mode" == impact ]];then exit 0;fi
python - <<'PY'
import numpy as np
from pathlib import Path
N=Path('projected.bin').stat().st_size
a=np.memmap('projected.bin',dtype='u1',mode='r',shape=(N,))
b=np.memmap('affected.bin',dtype='u1',mode='r',shape=(N,))
c=np.memmap('prefer.bin',dtype='u1',mode='w+',shape=(N,))
for i in range(0,len(a),2**20):
 j=i+2**20;c[i:j]=a[i:j]-b[i:j]
c.flush()
PY
rm affected.bin
set +e
PREFERENCE_LIVE=1 PREFERENCE_VERIFIED=1 SCOPE_REOPEN_FIRST=1 PREFERENCE_ORBITS=1 PREFER_ATOMS="$PWD/prefer.bin" SCOPE_BATCH=48 SCOPE_THREADS=2 SCOPE_CHECKPOINT="$PWD/$mode.zst" SCOPE_CHECKPOINT_ZSTD=1 SCOPE_CHECKPOINT_EVERY=40000 SCOPE_LAZY_INVERSE=1 SCOPE_CELL_INVERSE=1 "$d/scope" candidate.dat projected.bin demand.bin "$n" "$mode.bin" regular > "$mode.jsonl" 2> "$mode.err"
e=$?;set -e;echo "$e" > "$mode.exit";date -u +%FT%TZ > "$mode.end";exit "$e"
