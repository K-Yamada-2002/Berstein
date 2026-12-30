#!/bin/bash
set -euo pipefail
start="$1";step="$2";stop="$3"
p=../rank127/state
while [ "$start" -lt "$stop" ]; do
 end=$((start+step)); [ "$end" -le "$stop" ] || end="$stop"
 b="ordinary-$start-$end"
 python3 - "$start" "$end" "$b" <<'PY'
import sys
from pathlib import Path
lo,hi,b=sys.argv[1:];lo,hi=int(lo),int(hi)
ids=Path('ordinary.ids').read_text().splitlines();assert 0<=lo<hi<=len(ids)
p=Path(b+'.ids');assert not p.exists();p.write_text('\n'.join(ids[lo:hi])+'\n')
PY
 ../core24/lean-core-restart/emitters/emitter "$p/chart" "$p/rows" 16 8 "$b.ids" >"$b.trace" 2>"$b.emitter.log"
 echo 0 >"$b.emitter.exit"
 ../core24/lean-core-restart/hazel-native "$p/rows" "$p/chart" "$b.trace" "$b.ids" 16 selected-cached >"$b.lean.log" 2>&1
 echo 0 >"$b.lean.exit"
 python3 -B audit-tree-flags.py "$b.trace" "$b.safe" >"$b.screen.log"
 python3 - "$b" <<'PY'
import sys
from pathlib import Path
p=sys.argv[1]
ids={int(x)for x in Path(p+'.ids').read_text().splitlines()}
strict={int(x)for x in Path(p+'.safe.strict-rows').read_text().splitlines()}
bad={int(x)for x in Path(p+'.safe.unprotected-rows').read_text().splitlines()}
assert bad<=strict<=ids
for k,v in [('clear',ids-strict),('bank',strict-bad),('repair',bad)]:
 Path(p+'.'+k+'.ids').write_text(''.join(f'{i}\n'for i in sorted(v)));print(p,k,len(v))
PY
 for m in clear bank; do
  if [ -s "$b.$m.ids" ]; then
   if [ "$m" = clear ]; then ../stage27/work19/flag-only-native full-flags.txt "$b.trace" "$b.$m.ids" >"$b.$m.lean.log" 2>&1
   else ../stage28/work19/hybrid-only-native full-flags.txt ../stage28/work19/protected-bank.txt "$b.trace" "$b.$m.ids" >"$b.$m.lean.log" 2>&1; fi
   echo 0 >"$b.$m.exit"
   tail -1 "$b.$m.lean.log"
  fi
 done
 zstd -3 -T1 -q -o "$b.trace.zst" "$b.trace"
 python3 - "$b" "$start" "$end" <<'PY'
import sys,json,hashlib,re
from pathlib import Path
b,a,z=sys.argv[1:];a,z=int(a),int(z)
def sha(s):return hashlib.sha256(Path(s).read_bytes()).hexdigest()
rows=[int(x)for x in Path(b+'.ids').read_text().splitlines()]
assert rows==[int(x)for x in Path('ordinary.ids').read_text().splitlines()[a:z]]
m=re.search(r'selected-cached: \{ rows := (\d+), boxes := (\d+), donors := (\d+), leaves := (\d+), splits := (\d+) \}',Path(b+'.lean.log').read_text())
assert m and int(m[1])==len(rows)==z-a
groups={k:[int(x)for x in Path(b+'.'+k+'.ids').read_text().splitlines()] for k in ['clear','bank','repair']}
assert sorted(sum(groups.values(),[]))==rows
for k in ['clear','bank']:
 if groups[k]:
  assert f'{len(groups[k])} selected rows of {len(rows)} exact original rows' in Path(b+'.'+k+'.lean.log').read_text()
  assert Path(b+'.'+k+'.exit').read_text().strip()=='0'
names=[b+x for x in ['.ids','.trace.zst','.emitter.log','.emitter.exit','.lean.log','.lean.exit','.safe.json','.clear.ids','.bank.ids','.repair.ids']]
for k in ['clear','bank']:
 if groups[k]:names.extend([b+'.'+k+'.lean.log',b+'.'+k+'.exit'])
result=dict(start=a,end=z,geometry=len(rows),boxes=int(m[2]),donors=int(m[3]),counts={k:len(v)for k,v in groups.items()},source_ids_sha256=sha('ordinary.ids'),flags_sha256=sha('full-flags.txt'),bank_sha256=sha('../stage28/work19/protected-bank.txt'),sha256s={s:sha(s)for s in names},scope='ordinary geometry on exact same traces plus verified flag-only/hybrid-only; repairs outstanding')
Path(b+'.receipt.json').write_text(json.dumps(result,indent=2)+'\n')
print(b,result['counts'],flush=True)
PY
 # Verified compressed trace is the durable exact byte stream.
 cmp "$b.trace" <(zstd -dc "$b.trace.zst")
 rm "$b.trace"
 start="$end"
done
