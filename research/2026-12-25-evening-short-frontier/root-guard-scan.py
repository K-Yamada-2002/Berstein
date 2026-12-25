"""Exact rational height-guard bound for shortlisted alternative literal roots."""
from pathlib import Path
from fractions import Fraction as F
from collections import defaultdict,deque
import sys,json
p=Path('../../guard22/research/2026-12-20-width').resolve();sys.path.insert(0,str(p))
from chart import Chart,digits
from verify import Binding
cfg=json.load(open(p/'hazel.json'));bans=['3211','21123','31123']
c=Chart(tuple(cfg['bans']+bans),cfg['width'],cfg['grid'],cfg['scale'],split=tuple(cfg['split']),memory=cfg.get('memory',2),group='23')
n=len(c.reps);adj=c.edges[:n];A=10**45
rows=['0 208']*(2*c.n*c.n*c.width);bind=Binding(c,rows)
edges=[(i,d,j)for i,row in enumerate(adj)for d,j in enumerate(row,1)if j>=0]
def step(d,r):a,b=r;return A*A//(d*A+b),-(-A*A//(d*A+a))
def prepend(w,v):
 for d in reversed(w):v=step(int(d),v)
 return v
def sweep(E,seed,base=None):
 v=[(0,A)]*n if base is None else base
 for _ in range(90):
  out=[(A,0)]*n
  for i,d,j in E:
   if v[j][0]>v[j][1]:continue
   a,b=step(d,v[j]);x,y=out[i];out[i]=min(a,x),max(b,y)
  for i,(a,b)in seed:
   x,y=out[i];out[i]=(min(a,x),max(b,y))
  v=out
 return v
R=sweep(edges,[])
rev=[(j,d,i)for i,d,j in edges]
out=[]
candidates=json.load(open('root-scan.json'))
# Best balance and widest window; union of 50 per ordering.
chosen={tuple(x['pair']):x for x in candidates[:50]+sorted(candidates,key=lambda x:abs(x['bin']))[:50]+sorted(candidates,key=lambda x:-x['window'])[:50]}
for x in chosen.values():
 w,v=x['pair'];assert '3'not in w+v
 i,j=[c.index[c.key(digits(a))]for a in [w,v]]
 L=sweep(rev,[(i,prepend(w[::-1]+'3'+v,R[j])),(j,prepend(v[::-1]+'3'+w,R[i]))])
 cap=max(3*A+L[i][1]+R[j][1]for i,d,j in edges if d==3 and L[i][0]<=L[i][1] and R[j][0]<=R[j][1])
 rows[x['cell']]=f"{x['atom']} {x['atom']+1}";lo,hi,r=next(bind.bands(w,v));rows[x['cell']]='0 208'
 if F(cap,A)+F(2,2**79)<lo:
  out.append(dict(**x,guard_upper=str(F(cap,A)),guard=float(F(cap,A)),exact_lo=str(lo),exact_hi=str(hi)))
out.sort(key=lambda x:(abs(x['bin']),x['len'],-x['window']))
json.dump(out,open('root-guard-scan.json','w'),indent=2)
for x in out[:15]:print(x['pair'],x['cell'],x['atom'],x['bin'],x['guard'],x['lo'],x['hi'])
print('accepted roots',len(out))
