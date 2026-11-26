"""Exact concrete q successor intervals with vs without the sparse unequal menu."""
from pathlib import Path
from fractions import Fraction as Q
import json,sys,bisect
from functools import cache
from roots import cfmat
D=2**48
p=Path(sys.argv[1]);mask=Path(sys.argv[2]).read_bytes();m=json.loads(p.with_suffix('.json').read_text())
z=iter(map(int,p.read_text().split()[1:]))
S,E,L,H,T,P,_=(next(z) for i in range(7))
V=m['ext'];extra={tuple(x) for x in m['extra']}
def iv():return Q(next(z),D),Q(next(z),D)
bands=[iv() for _ in range(T)];pairs=[tuple(next(z) for _ in range(3)) for _ in range(P)]
G=[iv() for _ in range(H-L+2)]
wides=[y for _,y in G]
Tails=[];Arcs=[];Refs=[]
for _ in range(S):
 w=iv();p0=next(z);s=iv();ref=next(z);count=next(z)
 tails=[iv() for _ in range(count)];Refs.append(tails[ref])
 edges=[]
 for u in V:
  to=next(z)
  if to<0:edges.append(None);continue
  spine,t=next(z),next(z);scale=iv();u0,u1=iv(),iv()
  a,b=next(z),next(z);edges.append((to,bool(spine),t,tails[a],tails[b]))
 Arcs.append(edges)
assert next(z,None) is None
B=H-L+1
assert len(mask)==S*S*B*T
@cache
def side(w,i):
 a,b,c,d=cfmat(w)
 def im(X):return sorted((a*x+b)/(c*x+d) for x in X)
 _,sp,ct,low,high=Arcs[i][0]
 x,y=Refs[i]
 return (1/(c*y+d)**2,1/(c*x+d)**2),im(low),im(high)
def stage(root):
 u,v=root['l'],root['r'];a,b=divmod(root['geom'],S)
 R=Q('4.1');ret={}
 for i,j,sp in pairs:
  Lx=Arcs[a][i];Rx=Arcs[b][j]
  if Lx is None or Rx is None or sp and not (Lx[1] and Rx[1]):continue
  l,r=Lx[0],Rx[0]
  (sx,x),p,q=side(u+V[i],l)
  (sy,y),g,h=side(v+V[j],r)
  ix=bisect.bisect_right(wides,sy/x)-1
  if not 0<=ix<B or y/sx>G[ix+1][0]:continue
  a0,a1=3+p[0]+g[0],3+p[1]+g[1]
  b0,b1=3+q[0]+h[0],3+q[1]+h[1]
  off=((l*S+r)*B+ix)*T
  for t,(f,g) in enumerate(bands):
   if not mask[off+t]:continue
   P=(1-f)*a1+f*b1;QR=(1-g)*a0+g*b0
   if P>=QR:continue
   ret[P-R,QR-R]=(V[i],V[j],ix+L,t,off+t)
 def bundle(exclude,require):
  pts=[(p,q,ab) for (p,q),ab in ret.items() if (not exclude or ab[:2] not in extra) and (not require or ab[:2] in extra)]
  comps=[]
  for a,b,_ in sorted(pts):
   if comps and a<=comps[-1][1]:comps[-1][1]=max(b,comps[-1][1])
   else:comps.append([a,b])
  c=next((list(map(float,x)) for x in comps if x[0]<=0<=x[1]),None)
  return {'arcs':len(pts),'component_at_q':c,'q_crossings':[a for x,y,a in pts if x<=0<=y]}
 print('root',root['geom'],root['bins'], {x:bundle(u,v) for x,u,v in (('ordinary',True,False),('entire',False,False),('unequal_only',False,True))})
for rt in m['root'][2:4]:stage(rt)
