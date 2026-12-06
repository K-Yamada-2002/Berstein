"""Physical #44 prefix witnesses; diagnostic only until a distant guard is supplied."""
import argparse,json,sys
from pathlib import Path
from fractions import Fraction as F
from functools import cache
from bisect import bisect_right
from collections import Counter
from itertools import product

P=argparse.ArgumentParser(description=__doc__)
P.add_argument("graph"); P.add_argument("meta"); P.add_argument("mask")
P.add_argument("lo",type=F); P.add_argument("hi",type=F)
P.add_argument("--root",default="111321/121331")
P.add_argument("--depth",type=int,default=12)
P.add_argument("--arms",default="123")
P.add_argument("--require-window",default="")
P.add_argument("--extra-bans",default="")
P.add_argument("--log")
P.add_argument("--exact-hulls",action="store_true")
P.add_argument("--min-atoms",action="store_true")
o=P.parse_args()
assert o.lo<=o.hi
A,B=o.root.split("/")
D=1<<48
raw=Path(o.graph).read_text().splitlines()
magic,n,e,lo,hi,T,pc,r=raw[0].split()
n,e,lo,hi,T,pc,r=map(int,(n,e,lo,hi,T,pc,r))
assert magic=="FREIMAN_DYADIC_GRAPH_V1"
meta=json.loads(Path(o.meta).read_text())
mask=Path(o.mask).read_bytes()
assert len(mask)==n*n*(hi-lo+1)*T
span=hi-lo+1
dy=lambda s:tuple(F(int(x),D) for x in s.split())
bands=list(map(dy,raw[1:1+T]))
i=1+T+pc
grid=list(map(dy,raw[i:i+span+1])); i+=span+1
upper_knots=[x[1]for x in grid]
G=[]
for a in range(n):
 _,rl,rh,anch,m=map(int,raw[i+1].split())
 tails=list(map(dy,raw[i+2:i+2+m]));i+=2+m
 row=list(map(int,raw[i].split()))
 assert row[0]==a and row[-2]==anch
 G.append((F(rl,D),F(rh,D),tails[row[-2]],tails[row[-1]]))
 i+=e
assert i==len(raw)
bans=tuple(dict.fromkeys(tuple(meta["forbidden"])+tuple(meta.get("additional_bans",[]))+tuple(s for s in o.extra_bans.split(",") if s)))
prohibited_stops=set(meta.get("unallowed_terminal_contexts",[]))
monitor_prefixes={w[:i]for w in meta.get("additional_bans",[])for i in range(len(w))}|{""}
def viable_stop(a): return max((s for s in monitor_prefixes if a.endswith(s)),key=len) not in prohibited_stops
initial=A[::-1]+"3"+B
allowed={(v,i-len(A)) for v in bans for i in range(len(initial)-len(v)+1) if initial.startswith(v,i)}
def legal(a,b):
 w=a[::-1]+"3"+b
 return all((v,i-len(a)) in allowed for v in bans for i in range(len(w)-len(v)+1) if w.startswith(v,i))
K={tuple(k):i for i,k in enumerate(meta["geometry"])}
su=sorted({w[:j] for w in meta["forbidden"] for j in range(len(w))},key=len,reverse=True)
@cache
def ctx(w):return next(x for x in su if w.endswith(x))
@cache
def mat(w):
 a,b,c,d=1,0,0,1
 for x in map(int,w):a,b,c,d=b,a+x*b,d,c+x*d
 return a,b,c,d
def app(M,x):
 a,b,c,d=M
 return (a*x+b)/(c*x+d)
@cache
def external(w):
 return tuple(sorted(map(lambda x:app(mat(w),x),(F(1,4),F(4,5)))))
def clip(x,y,lo,hi):
 a,b=x;c,d=y
 return {(u,v) for u,v in list(product(x,y))+[(u,t-u) for u,t in product(x,(lo,hi))]+[(t-v,v) for v,t in product(y,(lo,hi))] if a<=u<=b and c<=v<=d and lo<=u+v<=hi}
@cache
def pivots(w):
 n=[]
 for i,c in enumerate(w):
  if c!="3":continue
  # p/q = [3; w[:i]]=3+f_{w[:i]}(0).
  _,b,_,d=mat(w[:i])
  n.append((i+1,3*d+b,d))
 return n
def margins(pts,a,b):
 d=[]
 for side,w in [(0,a),(1,b)]:
  for j,p,q in pivots(w):
   s=1 if j%2 else -1
   xy=[(u,v) if side else (v,u) for u,v in pts]
   vals=[]
   for x,y in xy:
    u=q*x+p; v=s*(q*(3+y)-p)
    if min(u,v)<=0:return None
    vals.append(u*v-1)
   d.append((min(vals),side,j,p,q))
 return sorted(d)
@cache
def physical(w):
 z=K.get((ctx(w),len(w)%2,w[-2:]))
 if z is None: return
 rl,rh,S,E=G[z]
 a,b,c,d=mat(w)
 if not rl<=F(c,d)<=rh:return
 # S,E are endpoints in normalized traversal order; sort after the actual Möbius map.
 x,y=tuple(sorted(app((a,b,c,d),p) for p in S)),tuple(sorted(app((a,b,c,d),p) for p in E))
 assert x[1]<y[0]
 Q=(tuple(sorted((d+c*p)**2 for p in S)))
 return z,x,y,Q
def runs(bits):
 i=0
 while i<len(bits):
  if not bits[i]:i+=1;continue
  j=i
  while j+1<len(bits) and bits[j+1]:j+=1
  yield i,j
  i=j+1
@cache
def ixbox(a,b):
 x,y=physical(a),physical(b)
 if x is None or y is None:return []
 i,L,R,P=x;j,S,T,Q=y
 low,high=(F(1),F(1)) if a==b else (P[0]/Q[1],P[1]/Q[0])
 k=min(span-1,bisect_right(upper_knots,low)-1)
 if k<0:return []
 if not grid[k][1]<=low<=high<=grid[k+1][0]:return []
 g=i*n+j
 I=(g*span+k)*len(bands)
 def mix(A,B,t):return (1-t)*A+t*B
 z=[]
 for f,h in runs(mask[I:I+len(bands)]):
  l=mix(L[1]+S[1],R[1]+T[1],bands[f][0])+3
  u=mix(L[0]+S[0],R[0]+T[0],bands[h][1])+3
  a0,b0=max(l,o.lo),min(u,o.hi)
  if a0<=b0:
   if o.min_atoms:
    while f<h and mix(L[1]+S[1],R[1]+T[1],bands[f+1][0])+3<=a0:f+=1
    while f<h and mix(L[0]+S[0],R[0]+T[0],bands[h-1][1])+3>=b0:h-=1
   z.append((a0,b0,g,k+lo,f,h))
 return z
def covers(ls):
 ls=sorted(ls);out=[]
 for l,h in ls:
  if not out or l>out[-1][1]:out.append((l,h))
  elif h>out[-1][1]:out[-1]=(out[-1][0],h)
 return out
stack=[(A,B)]; C=Counter(); rows=[]
while stack:
 a,b=stack.pop();C["pop"]+=1
 if not legal(a,b):continue
 x,y=external(a),external(b)
 v=clip(x,y,o.lo-3,o.hi-3)
 if not v:continue
 d=max(len(a),len(b))
 C["slab@"+str(d)]+=1
 if viable_stop(a) and viable_stop(b) and (not o.require_window or o.require_window in a[::-1]+"3"+b):
  bands_here=ixbox(a,b)
  if bands_here:
   if o.exact_hulls:
    _,p,q,_=physical(a);x=(p[0],q[1]);_,p,q,_=physical(b);y=(p[0],q[1])
   C["boxes"]+=1
   for l,h,g,k,f,t in bands_here:
    sat=margins(clip(x,y,l-3,h-3),a,b)
    raw=margins(set(product(x,y)),a,b)
    ms=lambda m:str(m[0][0]) if m else (None if m is None else "no-rivals")
    if sat is not None and (not sat or sat[0][0]>=0):
     ok=raw is not None and (not raw or raw[0][0]>=0)
     if not ok:C["rescued"]=C["rescued"]+1
     rows.append((l,h,a,b,g,k,f,t,ms(sat),ms(raw),"unconditional" if ok else "conditioned"))
    else:C["unresolved_boxes"]+=1
 if d>=o.depth and min(len(a),len(b))>=o.depth:continue
 x,y=external(a),external(b)
 if len(a)>=o.depth or (len(b)<o.depth and y[1]-y[0]>x[1]-x[0]):
  stack.extend((a,b+c) for c in o.arms)
 else:stack.extend((a+c,b) for c in o.arms)
for mode,data in [
 ("raw-prefix",[(r[0],r[1]) for r in rows if r[-1]=="unconditional"]),
 ("slab",[(r[0],r[1]) for r in rows])]:
 cv=covers(data)
 print(json.dumps(dict(mode=mode,segments=[[str(l),str(h)] for l,h in cv],complete=cv==[(o.lo,o.hi)])))
print(json.dumps(dict(stats=C,rows=len(rows))))
if o.log:
 Path(o.log).write_text(json.dumps([[str(v) if isinstance(v,F) else v for v in r] for r in rows],indent=2)+"\n")
