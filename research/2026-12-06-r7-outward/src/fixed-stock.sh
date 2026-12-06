#!/usr/bin/env bash
set -euo pipefail
d=$1; mask=$2; tasks=$3
mapfile -t sz < <(awk 'NR==1{print $2*$2}' "$d/candidate.dat")
n=${sz[0]}; pids=()
for ((i=0;i<tasks;i++));do
 a=$((n*i/tasks));b=$((n*(i+1)/tasks))
 ./stock-reclose "$d/candidate.dat" "$mask" "$a" "$b" "$mask" >"$d/stock-$i.log" 2>&1 &
 pids+=("$!")
done
bad=0
for pid in "${pids[@]}";do wait "$pid"||bad=1;done
python3 - "$d" "$mask" "$n" "$tasks" "$bad" <<'PY'
from pathlib import Path
from hashlib import sha256
import json,sys
d,b,n,j,bad=sys.argv[1:];n,j,bad=map(int,(n,j,bad));x=Path(d); A=Path(b).read_bytes();assert set(A)<=set([0,1])
out=[json.loads((x/f'stock-{i}.log').read_text().splitlines()[-1])for i in range(j)]
passed=not bad and all(r['passed'] and not r['failed_cells'] and r['geometry_range']==[i*n//j,(i+1)*n//j]for i,r in enumerate(out)) and sum(r['adopted_rows'] for r in out)==A.count(1)
print(json.dumps(dict(passed=passed,sizes=[n,A.count(1)],input_sha256=sha256((x/'candidate.dat').read_bytes()).hexdigest(),mask_sha256=sha256(A).hexdigest(),shards=out),indent=2))
assert passed
PY
