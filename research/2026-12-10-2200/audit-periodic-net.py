"""Independently audit exact periodic maxima by rotation conjugation.
Cross-check a deterministic subsample using alternating dyadic fold bounds.
"""
from collections import Counter,defaultdict
from itertools import islice
from pathlib import Path
import hashlib,json,sys
D=1<<105
def fold(w):
 a,b=D//4,(4*D+4)//5
 for d in reversed(w):
  x=int(d)*D;a,b=D*D//(x+b),-(-D*D//(x+a))
 return a,b
def check(p):
 with p.open() as f:
  meta=json.loads(next(f));rows=f.read().splitlines()
 scale,lo,hi,step=map(int,[meta['scale'],meta['lo'],meta['hi'],meta['step']])
 m=set();R=defaultdict(Counter);K=defaultdict(dict);bounds=[]
 maxdigits=0;nonstrict=0
 for k,s in enumerate(rows):
  i,u,v=s.split();i=int(i)
  assert 0<=i<meta['bins'] and i not in m;m.add(i)
  w=u[::-1]+'3'+v+'2'*meta['pad'];n=len(w);maxdigits=max(n,maxdigits)
  X,Y,Z,T=1,0,0,1
  for c in reversed(w):
   d=int(c);X,Y,Z,T=d*X+Z,d*Y+T,X,Y
  det=(-1)**n; tr=X+T;assert X*T-Y*Z==det
  U=tr**2-4*det
  # Rotation is D_c^{-1} A D_c; exact positivity and integral determinant.
  C=[]
  for c in w:
   d=int(c);C.append(Z)
   X,Y,Z,T=d*Z+T,Z,d*X+Y-d*(d*Z+T),X-d*Z
  assert X+T==tr and X*T-Y*Z==det
  side=min(C)
  assert C[len(u)]==side and w[len(u)]=='3'
  nonstrict+=C.count(side)>1
  l=lo+step*i;r=min(hi,l+step)
  assert (l*side)**2<U*scale*scale<(r*side)**2
  if k%max(1,len(rows)//96)==0:
   V=[]
   for j,c in enumerate(w):
    if c!='3':continue
    F=w[j+1:]+w[:j+1];B=(w[:j][::-1]+w[j:][::-1])
    fl,fh=fold(F*3);bl,bh=fold(B*3)
    V.append((3*D+fl+bl,3*D+fh+bh))
   assert max(x[0]for x in V)*scale>l*D and max(x[1]for x in V)*scale<r*D
  for k in range(3, min(10,len(u),len(v))+1):
   r0='/'.join(sorted([u[:k],v[:k]]));R[k][r0]+=1;K[k].setdefault(r0,[]).append(i)
  bounds.append((i,l,r))
 assert len(m)==meta['got']
 out=dict(file=p.name,total=len(m),largest_period=maxdigits,nonstrict=nonstrict,root_top={str(k):v.most_common(8)for k,v in R.items()},sha256=hashlib.sha256(p.read_bytes()).hexdigest())
 with open(p.stem+'.charts.json','w') as f:
  json.dump({str(k):{r:sorted(v) for r,v in a.items() if len(v)>=10} for k,a in K.items()},f)
 if len(bounds)>1:
  bounds.sort()
  out['certified_max_gap_inside_bins']=max(b[2]-a[1]for a,b in zip(bounds,bounds[1:]))
 print(json.dumps(out),flush=True)
for t in sys.argv[1:]:check(Path(t))
