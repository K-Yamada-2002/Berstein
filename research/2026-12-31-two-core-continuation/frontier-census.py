"""Exact residual-set census; characterize difficult target geometry without
confusing an unproved response with an actual spectral gap."""
import json,sys
from collections import Counter
from pathlib import Path
from hashlib import sha256
files=['new-flags.txt']+[f'global-active{j}.txt'for j in range(8)if Path(f'global-active{j}.txt').exists()];out=[]
for name in files:
 counts=Counter();geom=Counter();cube=Counter();cells=set();rows=set();n=0
 for l in open(name):
  i,z,h,s,k=map(int,l.split());g,b=divmod(i,419);a,c=divmod(g//2,42);counts[k,s]+=1;geom[a,c,g%2]+=1;cube[a,c,g%2,k,s]+=1;cells.add((i,z));rows.add(i);n+=1
 out.append(dict(file=name,flags=n,cells=len(cells),rows=len(rows),rule_count=[list(k)+[v]for k,v in sorted(counts.items())],top_geometries=[list(k)+[v]for k,v in geom.most_common(15)],top_complex=[list(k)+[v]for k,v in cube.most_common(15)],sha256=sha256(Path(name).read_bytes()).hexdigest()))
print(json.dumps(out,indent=2))
