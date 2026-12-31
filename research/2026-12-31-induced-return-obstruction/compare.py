import hashlib,json
from pathlib import Path
P=Path('.')
def read(p):return [int(l.split()[2])for l in p.read_text().splitlines()]
x=read(P/'n5-220-loop6-0-point-necessary.log');y=read(P/'n5-220-loop6-direct.log');assert x==y and len(x)==19 and x[-1]==0
u=P/'n5-220-loop6-0-point-necessary.sparse';v=P/'n5-220-loop6-direct.sparse';assert u.read_bytes()==v.read_bytes()
def mask(p):
 s=p.read_text().splitlines();N,Q,Z=map(int,s.pop(0).split()[:3]);assert len(s)==2*N*N*Q;n=0
 for line in s:
  k,*r=map(int,line.split());assert len(r)==2*k;end=0
  for l,h in zip(r[::2],r[1::2]):assert end<=l<h<=Z;end=h;n+=h-l
 return dict(rows=len(s),cells=n,sha256=hashlib.sha256(p.read_bytes()).hexdigest())
a=mask(u);b=mask(P/'n5-222-loop5-0-point-necessary.sparse');assert a['cells']==0 and b['cells']==488092
assert read(P/'n5-222-loop5-0-point-necessary.log')[-2:]==[488092,488092]
print(json.dumps(dict(identical_220_round_counts=x,final_220=a,final_222=b),indent=2))
