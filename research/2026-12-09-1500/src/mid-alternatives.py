from fractions import Fraction as F
import json,re,sys
from pathlib import Path
D=Path(sys.argv[1]);l,h=map(F,sys.argv[2:4]);limit=int(sys.argv[5])
x=json.loads(Path(sys.argv[6]).read_text())
G={}
for p in x:
 a,b,u,v,g,k,i,z,j=p
 if not F(a)<=l<h<=F(b):continue
 r=tuple([g,k,i,j,z])
 op=[str(l),str(h),u,v,g,k,i,z,j]
 if r not in G or (len(u)+len(v),u,v)<(len(G[r][2])+len(G[r][3]),G[r][2],G[r][3]):G[r]=op
keys=sorted(G,key=lambda k:(k[3]-k[2],abs(k[1]),len(G[k][2])+len(G[k][3]),G[k]))
shape=D/'candidate.dat';s=Path(D/'seed.bin').stat().st_size
out=Path(sys.argv[4]);out.mkdir(exist_ok=True)
for idx,k in enumerate(keys[:limit]):
 y=G[k];n=out/f'{idx:02}';n.mkdir(exist_ok=True)
 (n/'entry.json').write_text(json.dumps(dict(guard_floor=str(l),upper=str(h),chain=[y]))+'\n')
 with (n/'demand.bin').open('wb') as f:
  f.truncate(s);f.seek(y[-2]);f.write(b'\1'*(y[-1]-y[-3]+1))
print(json.dumps({ 'proposed':len(keys),'kept':min(len(keys),limit),'height':[str(l),str(h)] }))
