from pathlib import Path
import numpy as np,json
d=json.loads(Path('../restore/research/2026-11-30-1500-two-root/four-wide-fold/shifted-exact.chain.json').read_text())
s=np.fromfile('seed.bin',dtype=np.uint8).reshape(900,298,32);n=np.zeros_like(s)
for row in d['chain']:
 _,_,p,q,g,k,t,_,e=row
 row[7]=(g*298+k+149)*32+t
 assert all(s[g,k+149,t:e+1])
 n[g,k+149,t:e+1]=1
p=Path('../restore/research/2026-11-30-1500-two-root/slim-fold/slim.log')
r=np.copy(s);flat=r.ravel()
for line in p.read_text().splitlines():
 q=json.loads(line);f=q.get('failed_atoms',[])
 if f:
  assert all(0<=x<len(flat) for x in f)
  flat[f]=0
print("crop seeds",int(s.sum()),"roots",int(n.sum()),"roots after prior trim",int((r*n).sum()),"trim size",int(r.sum()))
n.tofile('shift.demand.bin');Path('shift.chain.json').write_text(json.dumps(d,indent=2)+'\n')
r.tofile('replayed-trim.bin')
