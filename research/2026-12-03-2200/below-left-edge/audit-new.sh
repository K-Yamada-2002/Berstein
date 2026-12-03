#!/usr/bin/env bash
# Independent fixed-family revalidation after any search has actually closed.
set -euo pipefail
caseDir=$1;bitmap=$2;out=$3;N=$4;needed=$5;rootSpec=${6:-111321/121331}
mkdir -p "$out"
python3 - "$bitmap" "$needed" "$N" <<'PY' | tee "$out/mask-count.json"
from pathlib import Path
import numpy as np,sys,json
a,b=[np.fromfile(f,dtype='u1')for f in sys.argv[1:3]];N=int(sys.argv[3])
assert len(a)==len(b)==N*N*281*32 and a.min()==0 and a.max()==1 and np.all(a>=b)
print(json.dumps(dict(adopted=int(a.sum()),demand=int(b.sum()),geometries=N*N)))
PY
date -u +%FT%TZ > "$out/start"
sha256sum "$bitmap" > "$out/hash"
node research/2026-12-02-evening-controls/audit-split-physical.mjs "$caseDir/candidate.dat" "$caseDir/candidate.json" "$bitmap" "$caseDir/entry.json" \
  "$(python3 -c 'import json,sys;print(json.load(open(sys.argv[1]))["guard_floor"])' "$caseDir/entry.json")" \
  "$(python3 -c 'import json,sys;print(json.load(open(sys.argv[1]))["upper"])' "$caseDir/entry.json")" "$rootSpec" > "$out/entry.log"
pids=()
for i in {0..7}; do
 { time audit/independent "$caseDir/candidate.dat" "$bitmap" "$((N*N*i/8))" "$((N*N*(i+1)/8))" "$bitmap"; } > "$out/shard-$i.log" 2>&1 &
 pids+=("$!")
done
status=0
for pid in "${pids[@]}"; do wait "$pid" || status=1; done
echo "$status" > "$out/rc"
date -u +%FT%TZ > "$out/end"
exit "$status"
