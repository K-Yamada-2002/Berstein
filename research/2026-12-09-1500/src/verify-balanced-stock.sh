#!/bin/bash
set -euo pipefail
d=/tmp/ber-dec9-1500; b=$1; g=$2; k=$3; jobs=$4
mkdir -p "$k"
python - "$g" "$b" "$jobs" <<'PY' > "$k/partitions"
import numpy as np,sys
f,b,j=sys.argv[1:];n,e,l,h,t,*_=map(int,open(f).readline().split()[1:])
S=np.memmap(b,dtype='u1',mode='r',shape=(n*n,(h-l+1)*t))
s=np.cumsum(np.count_nonzero(S,axis=1));j=int(j)
I=[0]+[int(s.searchsorted((int(s[-1])*i)//j))+1 for i in range(1,j)]+[len(s)]
assert sorted(set(I))==I
print('\n'.join(f'{i} {a} {b}'for i,(a,b)in enumerate(zip(I,I[1:]))))
PY
bad=0; ids=()
while read -r i l h;do
 "$d/identical-parent-stock" "$g" "$b" "$l" "$h" > "$k/$i.out" 2> "$k/$i.err" & ids+=("$!")
done < "$k/partitions"
for p in "${ids[@]}";do wait "$p"||bad=1;done
python - "$k" "$g" "$b" "$bad" <<'PY'
from pathlib import Path
from hashlib import file_digest
import json,sys
d,g,b,e=sys.argv[1:];p=Path(d)
A=[]
for row in (p/'partitions').read_text().splitlines():
 i,l,h=map(int,row.split());t=json.loads((p/f'{i}.out').read_text().splitlines()[-1]);assert t['geometry_range']==[l,h]
 A.append(t)
n=int(Path(g).open().readline().split()[1]);assert A[0]['geometry_range'][0]==0 and A[-1]['geometry_range'][1]==n*n
B=Path(b).read_bytes();assert set(B)<={0,1}
ok=e=='0' and all(x['passed'] and not x['failed_cells']for x in A) and sum(x['adopted_rows']for x in A)==B.count(1)
val=dict(passed=ok,geometries=n*n,rows=B.count(1),shards=A,input_sha256=file_digest(open(g,'rb'),'sha256').hexdigest(),mask_sha256=file_digest(open(b,'rb'),'sha256').hexdigest())
(p/'receipt.json').write_text(json.dumps(val,indent=2)+'\n');print(val);assert ok
PY
