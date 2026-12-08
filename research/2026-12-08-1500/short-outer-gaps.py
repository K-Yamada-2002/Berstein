"""Directed arithmetic outer bounds on one selected marked-entry tail sum."""
import argparse,json
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
p=argparse.ArgumentParser();p.add_argument('bans');p.add_argument('root');p.add_argument('target')
p.add_argument('--nodes',type=int,default=120000);p.add_argument('--depth',type=int,default=22)
o=p.parse_args();B=o.bans.split(',');W=max(map(len,B));QL=1<<60
g=F(o.target)-3
def legal(s):return not any(b in s for b in B)
def suffix(s):return s[-(W-1):] if W>1 else ''
edges={s:[(d,suffix(s+d)) for d in '123' if legal(s+d)]
       for n in range(W) for z in product('123',repeat=n)
       if legal(s:=''.join(z))}
alive=set(edges)
while True:
 a={s for s in alive if any(t in alive for d,t in edges[s])}
 if a==alive:break
 alive=a
def allowed(s,d):return (d,suffix(s+d)) in edges[s] and suffix(s+d) in alive
@lru_cache(None)
def extremum(s,hi):
 # Alternately minimize digit, maximize digit, etc., for successive outward positions.
 out=''
 for q in range(55):
  d=next(d for d in ('123' if hi else '321') if allowed(s,d))
  s=suffix(s+d);out+=d;hi=not hi
 return out
def mob(m,d):
 a,b,c,e=m
 return b,a+d*b,e,c+d*e
def mat(s):
 m=(1,0,0,1)
 for d in s:m=mob(m,int(d))
 return m
@lru_cache(None)
def ext_bounds(s):
 a,b,c,e=mat(extremum(s,0));_,h,_,w=mat(extremum(s,1))
 return (a+b,c+e),(h,w)
def side(s,m,n):
 a,b,c,e=m
 # At 55 digits (odd), terminal 1 gives the lower bound; terminal 0 gives upper.
 l,u=ext_bounds(s)
 if n%2:l,u=u,l
 r,t=(a*l[0]+b*l[1],c*l[0]+e*l[1]),(a*u[0]+b*u[1],c*u[0]+e*u[1])
 L=QL*r[0]//r[1];H=-(-QL*t[0]//t[1]);assert L<=H
 return (L,H,s,m,n)
def split(q):
 _,_,s,m,n=q
 for d in '123':
  if allowed(s,d):yield side(suffix(s+d),mob(m,int(d)),n+1)
U,V=o.root.split('/')
assert all(legal(s) and suffix(s) in alive for s in (U,V))
x,y=[side(suffix(s),mat(s),len(s)) for s in (U,V)]
st=[(x,y)];maxleft=None;minright=None;spent=0; unresolved=0
G=g*QL
while st:
 x,y=st.pop()
 if spent>=o.nodes:
  unresolved+=1+len(st);break
 spent+=1
 a,b=x[0]+y[0],x[1]+y[1]
 if b<G:
  maxleft=b if maxleft is None else max(b,maxleft);continue
 if a>G:
  minright=a if minright is None else min(a,minright);continue
 chosen=int(y[1]-y[0]>x[1]-x[0])
 if (x,y)[chosen][4]>=o.depth:chosen=1-chosen
 if (x,y)[chosen][4]>=o.depth:
  unresolved+=1; continue
 st.extend((x,z) if chosen else (z,y) for z in split((x,y)[chosen]))
out=dict(bans=B,root=o.root,target=o.target,nodes=spent,remaining=unresolved,depth=o.depth,
        gap_certified=unresolved==0)
if unresolved==0:
 assert (maxleft is None or maxleft<G) and (minright is None or G<minright)
 out['interior_gap']=[None if z is None else str(3+F(z,QL)) for z in (maxleft,minright)]
print(json.dumps(out))
