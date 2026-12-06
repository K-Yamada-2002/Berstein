#!/usr/bin/env bash
set -euo pipefail
cd /tmp/bz0415
W="$PWD/repo/research/2026-12-03-w13-closed/src"
q=$1; jobs=${2:-6}; A=$PWD/$q
cd "$A"
test -s closed.bin
mapfile -t params < <(python3 - <<'PY'
import json
from pathlib import Path
j=json.loads(Path('entry.json').read_text())
print(j['guard_floor']);print(j['upper'])
print(','.join(dict.fromkeys(x[2]+'/'+x[3] for x in j['chain'])))
print(Path('candidate.dat').open().readline().split()[1])
PY
)
node "$W/audit-split-physical.mjs" candidate.dat candidate.json closed.bin entry.json "${params[0]}" "${params[1]}" "${params[2]}" | tee final-entry.log
sha256sum candidate.dat candidate.json closed.bin entry.json | tee final-sha.txt
n=${params[3]}; pids=(); S=$((n*n))
for ((i=0;i<jobs;i++));do
 ../checker candidate.dat closed.bin "$((S*i/jobs))" "$((S*(i+1)/jobs))" closed.bin > shard-$i.log 2>&1 &
 pids+=("$!")
done
bad=0
for p in "${pids[@]}";do wait "$p" || bad=1;done
if ((bad));then tail -n3 shard-*.log;exit 3;fi
python3 - "$jobs" "$S" <<'PY' | tee final-closure.json
import json,sys
from pathlib import Path
N,G=map(int,sys.argv[1:])
r=[json.loads(Path(f'shard-{i}.log').read_text().splitlines()[-1])for i in range(N)]
assert all(x['passed'] and x['failed_cells']==0 and x['geometry_range']==[G*i//N,G*(i+1)//N] for i,x in enumerate(r))
b=Path('closed.bin').read_bytes()
C=sum(x['adopted_rows'] for x in r)
assert C==b.count(1) and set(b)<={0,1} and C>0
print(json.dumps(dict(passed=True,geometry=G,adopted_rows=C,shards=r)))
PY
