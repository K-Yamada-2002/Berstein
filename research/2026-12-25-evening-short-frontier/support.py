from fractions import Fraction as F
from pathlib import Path
import json,sys
S,K=16,8
Q=2**40
for name in ['short3211','short21123','shortboth']:
 d=Path(name);lines=(d/'chart').read_text().splitlines();N,W,D,T,_=map(int,lines[0].split())
 st=[list(map(int,l.split()))for l in lines[1:N+1]]
 extra=list(map(int,lines[-1].split()))
 box=[(F(s[3],Q),F(s[4],Q))for s in st]
 bins=[[(F(s[3]+(s[4]-s[3])*j//S,Q),F(s[3]+(s[4]-s[3])*(j+1)//S,Q))for j in range(S)]for s in st]
 mark=[[False]*S for _ in st]
 def step(r,a):l,h=r;return 1/(a+h),1/(a+l)
 def add(i,r):
  l,h=r;assert box[i][0]<=l<=h<=box[i][1]
  for j,(x,y) in enumerate(bins[i]):
   if max(x,l)<=min(y,h):mark[i][j]=True
  if extra[i]>=0:add(extra[i],r)
 def visit(i,r,k):
  if not k:add(i,r);return 1
  return sum(visit(j,step(r,a),k-1)for a,j in enumerate(st[i][:3],1)if j>=0)
 # All length-K paths from any possible prior state and full prior shapes.
 counts=sum(visit(i,box[i],K)for i in range(N))
 # For shorter rooted prefixes use exact entry shape. The ordinary
 # transitions are a superset of optional next-digit restrictions.
 data=json.load(open(d/'roots.json'))['roots'][0];i,j=divmod(data['full']['cell']//W//2,N)
 # Determine which root is long by comparing exact shape bins and
 # chart root states from known entry. Both root lengths are even.
 # Existing Binding swaps by widths; compute actual sides using Chart.
 p=Path('../../guard22/research/2026-12-20-width').resolve();sys.path.insert(0,str(p))
 from chart import Chart,digits
 cfg=json.load(open(p/'hazel.json'));c=Chart(tuple(cfg['bans']+json.load(open(d/'roots.json'))['bans']),W,D,cfg['scale'],split=tuple(cfg['split']),memory=cfg.get('memory',2),group='23')
 early=0
 for w in data['pair']:
  a=c.index[c.key(digits(w))];q=F(0)
  for digit in w:q=1/(int(digit)+q)
  for k in range(K):early+=visit(a,(q,q),k)
 assert all(any(row)for row in mark)
 (d/'shape.mask').write_text(f'{N} {S}\n'+''.join(''.join('1'if a else '0'for a in row)+'\n'for row in mark))
 (d/'shape.json').write_text(json.dumps(dict(K=K,S=S,paths=counts,early=early,marked=sum(sum(r)for r in mark),total=N*S),indent=2)+'\n')
 print(name,counts,early,sum(sum(r)for r in mark),N*S,flush=True)
