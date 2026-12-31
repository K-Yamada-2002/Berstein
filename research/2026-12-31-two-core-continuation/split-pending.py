from pathlib import Path
from collections import defaultdict
from hashlib import sha256
import json,sys
path,stem,nn=sys.argv[1:4];nn=int(nn);F=[tuple(map(int,l.split()))for l in Path(path).read_text().splitlines()];assert len(F)==len(set(F))>0;G=defaultdict(list)
for r in F:G[r[:2]].append(r)
P=[[]for _ in range(nn)]
for i,k in enumerate(sorted(G)):P[i%nn].extend(G[k])
assert set().union(*(set(v)for v in P))==set(F) and sum(map(len,P))==len(F)
O=[]
for i,v in enumerate(P):
 f=Path(f'{stem}{i}.txt');f.write_text(''.join(' '.join(map(str,r))+'\n'for r in sorted(v)));O.append({'file':str(f),'flags':len(v),'cells':len({r[:2]for r in v}),'sha256':sha256(f.read_bytes()).hexdigest()})
print(json.dumps(O,indent=2))
