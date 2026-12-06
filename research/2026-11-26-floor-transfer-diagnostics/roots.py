"""Bind a physical root to outward dyadic graph data; exact fractions."""
from fractions import Fraction as Q
from functools import cache
from itertools import product
from pathlib import Path
import json,sys
from guard import cap
D=2**48
def read(name):
 m=json.loads(Path(name+'.json').read_text())
 b=iter(map(int,Path(name+'.dat').read_text().split()[1:]))
 ns,ne,lo,hi,nt,nj,root=(next(b) for _ in range(7))
 assert ns==len(m['geometry']) and ne==len(m['ext'])
 def iv():return Q(next(b),D),Q(next(b),D)
 bands=[iv() for _ in range(nt)]
 for _ in range(3*nj):next(b)
 powB=[iv() for _ in range(hi-lo+2)]
 rows=[]
 for i in range(ns):
  _=iv()
  parity=next(b);shape=iv();anchor=next(b);n=next(b)
  tails=[iv() for _ in range(n)]
  assert next(b)>=0
  for _ in range(8):next(b)
  a,c=next(b),next(b)
  assert a==anchor or "anchor_overrides" in m
  rows.append((shape,tails[a],tails[c]))
  for _ in range(ne-1):
   if next(b)>=0:
    for _ in range(10):next(b)
 assert next(b,None) is None
 return m,lo,hi,bands,powB,rows
@cache
def cfmat(w):
 a,b,c,d=1,0,0,1
 for v in map(int,w):a,b,c,d=b,a+v*b,d,c+v*d
 return a,b,c,d
def roots(graph,mask,around,depth,extra=()):
 m,lo,hi,bands,pwb,rows=graph;n=len(rows)
 assert len(mask)==n*n*(hi-lo+1)*len(bands)
 bans=m['forbidden'];P={v[:i] for v in bans for i in range(len(v))}
 mem=len(m['geometry'][0][2]);sidx={tuple(x):i for i,x in enumerate(m['geometry'])}
 def key(w):return max((v for v in P if w.endswith(v)),key=len),len(w)%2,w[-mem:]
 def words(w):
  items=[w]
  for x in items:
   if len(x)>=len(w)+depth:continue
   items.extend(x+d for d in '123' if not any((x+d).endswith(v) for v in bans))
  return items
 @cache
 def side(w):
  k=sidx.get(key(w))
  if k is None:return None
  a,b,c,d=cfmat(w)
  R,X,Y=rows[k]
  if not R[0]<=Q(c,d)<=R[1]:return None
  def cf(x):return (a*x+b)/(c*x+d)
  def arc(I):return tuple(sorted(map(cf,I)))
  return k,arc(X),arc(Y),(1/(c*X[1]+d)**2,1/(c*X[0]+d)**2)
 candidates=[]
 for A,B in (*tuple(around),*extra):
  for p,q in product(words(A),words(B)):
   a,b=side(p),side(q)
   if a is None or b is None:continue
   i,L,H,x=a;j,M,K,y=b
   l=[3+l+m for l,m in zip(L,M)];h=[3+s+t for s,t in zip(H,K)]
   g=i*n+j
   dr=(y[0]/x[1],y[1]/x[0])
   import bisect
   jbin=bisect.bisect_right([s for _,s in pwb],dr[0])-1
   if not 0<=jbin<len(pwb)-1 or dr[1]>pwb[jbin+1][0]:continue
   for t,(c,d) in enumerate(bands):
    id=(g*(hi-lo+1)+jbin)*len(bands)+t
    if not mask[id]:continue
    lf=l[1]*(1-c)+h[1]*c;rg=l[0]*(1-d)+h[0]*d
    assert lf<rg
    # Keep only actual height bands crossing or close to sqrt(20)
    if lf*lf>=20 or rg<Q('4.4718'):continue
    candidates.append((lf,rg,p,q,g,jbin+lo,t,id))
 return sorted(set(candidates))
if __name__=='__main__':
 name=sys.argv[1];mask=Path(sys.argv[2]).read_bytes();depth=int(sys.argv[3]) if len(sys.argv)>3 else 3
 graph=read(name);pts=roots(graph,mask,[('1221','1332'),('1332','1221')],depth)
 bands=[]
 print('candidate count',len(pts))
 for l,r,a,b,g,k,t,i in pts:
  if r<=Q('4.47205'):continue
  v=cap(graph[0]['forbidden'],a,b)
  l=max(l,v)
  if l>=r or l*l>=20:continue
  bands.append((l,r,a,b,g,k,t,i))
 for v in sorted(bands)[:12]:
  print(float(v[0]),float(v[1]),*v[2:])
 comps=[]
 for lo,hi,*_ in sorted(bands):
  if comps and lo<=comps[-1][1]:comps[-1][1]=max(comps[-1][1],hi)
  else:comps.append([lo,hi])
 g=next(([l,r] for l,r in comps if l*l<20<r*r),None)
 if g:print('provisional touching interval',*[float(v) for v in g])
 print('components',len(comps))
