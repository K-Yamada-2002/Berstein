#!/bin/bash
set -euo pipefail
r="$1";start="$2";step="$3";stop="$4"
n=$(printf '%02d' "$r")
out="persistent-rank$n-$start-$stop"
p=../rank127/state
source=../stage/data19/first19.txt
python3 - "$r" "$start" "$step" "$stop" "$out" <<'PY'
import sys
from pathlib import Path
r,a,s,b,out=sys.argv[1:];r,a,s,b=map(int,(r,a,s,b))
ids=Path(f'rank{r:02d}.ids').read_text().splitlines();assert 0<=a<b<=len(ids)
with Path(out+'.manifest').open('w')as f:
 for lo in range(a,b,s):
  hi=min(b,lo+s);base=f'rank{r:02d}-{lo}-{hi}'
  ip=Path(base+'.ids');assert not ip.exists();vs=ids[lo:hi]
  ip.write_text('\n'.join(vs)+'\n');f.write(f'{ip} {base}.fifo\n')
PY
fifos=()
while read -r ids fifo; do mkfifo "$fifo"; fifos+=("$fifo"); done < "$out.manifest"
trap 'rm -f "${fifos[@]}"' EXIT
../newnative/rank-batch-native "$p/rows" "$p/chart" "$source" "$out.manifest" "$r" selected >"$out.lean.log" 2>"$out.progress.log" &
checker=$!
while read -r ids fifo; do
 base=${ids%.ids}
 echo "BEGIN $base $(date -Iseconds)" >> "$out.run.log"
 kill -0 "$checker" || exit 1
 cap=$((r+3)); [ "$cap" -le 8 ] || cap=8
 set +e
 ./emitter "$p/chart" "$p/rows" 16 "$cap" "$ids" "$source" "$r" 2>"$base.emitter.log" | tee "$fifo" | zstd -3 -T1 -q -o "$base.trace.zst.tmp"
 codes=("${PIPESTATUS[@]}")
 set -e
 [ "${codes[*]}" = "0 0 0" ] || exit 2
 # The full trace has been fed, but wait for the exact EOF receipt for this batch.
 for tries in $(seq 1 120); do
  grep -F "BATCH $ids:" "$out.lean.log" > "$base.lean.log" && break
  kill -0 "$checker" || break
  sleep 1
 done
 grep -F "BATCH $ids:" "$base.lean.log" >/dev/null
 mv "$base.trace.zst.tmp" "$base.trace.zst"
 printf '%s\n' "0 0 0 0" > "$base.exit"
 python3 - "$base" "$r" "$out" <<'PY'
import sys,re,json,hashlib
from pathlib import Path
base,r,out=sys.argv[1:];r=int(r);a,b=map(int,base.split('-')[1:])
m=re.search(r'BATCH .*: \{ rows := (\d+), boxes := (\d+), donors := (\d+), leaves := (\d+), splits := (\d+) \}',Path(base+'.lean.log').read_text())
assert m and int(m[1])==b-a
e=json.loads(Path(base+'.emitter.log').read_text().strip().splitlines()[-1]);assert e['cells']==b-a and e['failures']==0
names=[base+x for x in ['.ids','.trace.zst','.lean.log','.emitter.log','.exit']]
def sha(n):return hashlib.sha256(Path(n).read_bytes()).hexdigest()
data=dict(rank=r,start=a,end=b,rows=int(m[1]),boxes=int(m[2]),donors=int(m[3]),leaves=int(m[4]),splits=int(m[5]),source_sha256=sha('rank%02d.ids'%r),sha256s={n:sha(n)for n in names},mode='selected-cached-batch',manifest_sha256=sha(out+'.manifest'))
Path(base+'.receipt.json').write_text(json.dumps(data,indent=2)+'\n');print(data,flush=True)
PY
 echo "DONE $base $(date -Iseconds)" >> "$out.run.log"
done < "$out.manifest"
wait "$checker"
grep -F "rank $r selected-batch-total:" "$out.lean.log"
