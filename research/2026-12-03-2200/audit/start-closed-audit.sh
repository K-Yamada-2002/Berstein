#!/usr/bin/env bash
set -euo pipefail
bin=$1
mode=$2
out=$3
D=$4
mkdir -p "$out"
python3 - "$bin" "$D" <<'PY'
import numpy as np,sys
from pathlib import Path
a=np.fromfile(sys.argv[1],dtype='u1');b=np.fromfile(sys.argv[2],dtype='u1')
assert len(a)==len(b)==80*80*281*32
assert np.all(a<=1) and np.all(a>=b)
print('adopted',int(a.sum()),'demand',int(b.sum()))
PY
sha256sum "$bin" > "$out/hash.txt"
date -u +%FT%TZ > "$out/session.start"
set +e
if [[ $mode == narrow ]]; then
 node research/2026-12-02-evening-controls/audit-split-physical.mjs orig/candidate.dat orig/candidate.json "$bin" audit/narrow-entry.json 218683839401/50000000000 437367678807/100000000000 111321/121331 > "$out/physical.log"
else
 node research/2026-12-02-evening-controls/audit-split-physical.mjs orig/candidate.dat orig/candidate.json "$bin" research/2026-12-02-evening-controls/logs/blocker-W13split-broad-chain.json 4373637185009/1000000000000 4373676789/1000000000 111321/121331 > "$out/physical.log"
fi
echo $? > "$out/physical.rc"
for i in {0..7};do (
 { time audit/independent orig/candidate.dat "$bin" "$((800*i))" "$((800*i+800))" "$bin"; } > "$out/shard-$i.log" 2>&1
 echo $? > "$out/shard-$i.rc"
)&done
wait
date -u +%FT%TZ > "$out/session.end"
