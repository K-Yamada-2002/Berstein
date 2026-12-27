#!/bin/bash
set -euo pipefail
r="$1"; start="$2"; end="$3"; cap=$((r+3)); [ "$cap" -le 8 ] || cap=8
n=$(printf '%02d' "$r")
base="rank$n-$start-$end"
p=../rank127/state; source=../restored/data19/first19.txt
python3 - "$n" "$start" "$end" "$base" <<'PY'
import sys
from pathlib import Path
n,a,b,base=sys.argv[1:];a,b=int(a),int(b)
ids=Path('rank'+n+'.ids').read_text().splitlines()
assert 0<=a<b<=len(ids)
p=Path(base+'.ids');assert not p.exists()
sel=ids[a:b];assert all(int(x)<int(y)for x,y in zip(sel,sel[1:]))
p.write_text('\n'.join(sel)+'\n')
PY
fifo="$base.fifo"; mkfifo "$fifo"; trap 'rm -f "$fifo"' EXIT
../restored/native19/first-at-native "$p/rows" "$p/chart" "$source" "$fifo" "$base.ids" "$r" selected-cached >"$base.lean.log" 2>&1 &
pid=$!
set +e
./emitter "$p/chart" "$p/rows" 16 "$cap" "$base.ids" "$source" "$r" 2>"$base.emitter.log" | tee "$fifo" | zstd -3 -T1 -q -o "$base.trace.zst.tmp"
codes=("${PIPESTATUS[@]}")
wait "$pid"; lc=$?
set -e
printf '%s\n' "${codes[*]} $lc" > "$base.exit"
[ "${codes[*]} $lc" = "0 0 0 0" ]
grep -F "rank $r selected-cached:" "$base.lean.log"
mv "$base.trace.zst.tmp" "$base.trace.zst"
python3 - "$base" "$r" "$start" "$end" <<'PY'
import sys,re,json,hashlib
from pathlib import Path
base,r,a,b=sys.argv[1:];r,a,b=int(r),int(a),int(b)
p=Path(base+'.lean.log')
s=p.read_text()
m=re.search(r'rank (\d+) selected-cached: \{ rows := (\d+), boxes := (\d+), donors := (\d+), leaves := (\d+), splits := (\d+) \}',s)
assert m and int(m[1])==r and int(m[2])==b-a
e=json.loads(Path(base+'.emitter.log').read_text().strip().splitlines()[-1]);assert e['cells']==b-a and e['failures']==0
names=[base+x for x in ['.ids','.trace.zst','.lean.log','.emitter.log','.exit']]
def sha(n):return hashlib.sha256(Path(n).read_bytes()).hexdigest()
out=dict(rank=r,start=a,end=b,rows=int(m[2]),boxes=int(m[3]),donors=int(m[4]),leaves=int(m[5]),splits=int(m[6]),source_sha256=sha('rank%02d.ids'%r),sha256s={n:sha(n) for n in names},mode='selected-cached')
Path(base+'.receipt.json').write_text(json.dumps(out,indent=2)+'\n')
print(out)
PY
