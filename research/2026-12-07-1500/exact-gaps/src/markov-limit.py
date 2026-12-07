"""Independent exact tail extrema for the subshift of necessarily allowed words."""
from pathlib import Path
from fractions import Fraction as F
from functools import cache
from itertools import product
from collections import Counter
import argparse,json,time
p=argparse.ArgumentParser()
p.add_argument('point',type=F);p.add_argument('ceiling',type=F);p.add_argument('bans')
p.add_argument('--terms',type=int,default=95);p.add_argument('--budget',type=int,default=200000)
p.add_argument('--depth',type=int,default=33)
p.add_argument('--center-bans')
q=p.parse_args()
T,U=q.point,q.ceiling
assert F(18,5)<T<=U<F(22,5)
J=(F(1,4),F(4,5));A='123'
W=sorted(set(Path(q.bans).read_text().split()))
@cache
def box(w):
 l,h=J
 for d in reversed(w):l,h=1/(int(d)+h),1/(int(d)+l)
 return l,h
C0=[]
def pose(w,i):
 l,h=box(w[:i][::-1]),box(w[i+1:]); a=int(w[i])
 return a+l[0]+h[0],a+l[1]+h[1]
if q.center_bans:
 for row in Path(q.center_bans).read_text().splitlines():
  x,y,i=row.split();i=int(i);w=x[::-1]+'3'+y
  assert pose(w,len(x)+i)[0]>pose(w,len(x))[1]
  C0.extend([(x,y),(y,x)])
# Do not trust the input list: every ban must have a forced local violation.
proof={}
for w in W:
 assert set(w)<=set(A)
 zs=[(i,3+box(w[:i][::-1])[0]+box(w[i+1:])[0]) for i,d in enumerate(w) if d=='3']
 assert zs,w
 i,z=max(zs,key=lambda z:z[1]);assert z>U,(w,z,U)
 proof[w]=(i,str(z))
Q={w[:i] for w in W for i in range(len(w)) if all(z not in w[:i] for z in W)}|{''}
def update(s,d):
 v=s+d
 if any(v.endswith(z) for z in W):return None
 return max((u for u in Q if v.endswith(u)),key=len)
E=[(s,d,u) for s in sorted(Q) for d in A if (u:=update(s,d)) is not None]
# Independent graph trimming: vertices of bi-infinite paths must have a
# predecessor and successor in the remaining graph at every iteration.
while True:
 R={s for s,d,u in E}&{u for s,d,u in E}
 H=[(s,d,u) for s,d,u in E if s in R and u in R]
 if H==E:break
 E=H
G={(b,s,d):set() for b,s,d in product([0,1],R,A)}
for s,d,u in E:G[1,s,d].add(u);G[0,u,d].add(s)
@cache
def ray(s,b,high,odd):
 active=frozenset([s]);seen={};w=''
 while (active,odd) not in seen:
  seen[active,odd]=len(w)
  z=tuple(reversed(A)) if high==odd else A
  for d in z:
   N=frozenset(u for v in active for u in G[b,v,d])
   if N:
    w+=d;active=N;odd=not odd;break
  else:raise RuntimeError(('dead path',s,active))
 k=seen[active,odd]
 return w[:k],w[k:]
def finish(w,s,b,high):
 r,p=ray(s,b,high,bool(len(w)%2))
 x=w+r
 assert p
 for k in range(1,len(p)+1):
  if len(p)%k==0 and p[:k]*(len(p)//k)==p:
   p=p[:k];break
 while x and x[-1]==p[-1]:
  x=x[:-1];p=p[-1]+p[:-1]
 return x,p
@cache
def enclose_ray(s):
 a,b=s;assert b
 return box((a+b*(q.terms+1))[:q.terms])
@cache
def bound(w,s,b,high):
 v=finish(w,s,b,high);return enclose_ray(v),v
def calc(x,s,y,u,high):
 a,ar=bound(x,s,0,high);b,br=bound(y,u,1,high)
 return (3+a[0]+b[0],3+a[1]+b[1]),tuple(sorted((ar,br)))
todo=[('',s,'',u)for s,d,u in E if d=='3'];stats=Counter();fail=[];M=[None,None];P=[[],[]]
while todo:
 x,s,y,u=todo.pop();stats['nodes']+=1
 l,L=calc(x,s,y,u,False);h,H=calc(x,s,y,u,True)
 if l[0]>U:stats['above_ceiling']+=1;continue
 if M[0] is not None and h[1]<M[0][0]:stats['dom_below']+=1;continue
 if M[1] is not None and l[0]>M[1][1]:stats['dom_above']+=1;continue
 if any(x.startswith(a) and y.startswith(b) for a,b in C0):stats['center_prune']+=1;continue
 overlap=[(a,b) for a,b in C0 if (x.startswith(a) or a.startswith(x)) and (y.startswith(b) or b.startswith(y))]
 if overlap:
  if stats['nodes']>q.budget or len(x)==len(y)==q.depth:
   stats['unresolved']+=1
   if len(fail)<8:fail.append((x,s,y,u))
  else:
   a,b=overlap[0]
   if len(x)<len(a):
    todo.extend((x+d,z,y,u)for d in A for z in sorted(G[0,s,d]))
   else:
    assert len(y)<len(b)
    todo.extend((x,s,y+d,z)for d in A for z in sorted(G[1,u,d]))
  continue
 if h[1]<T:
  stats['below']+=1
  if M[0] is None or h[0]>M[0][0]:M[0]=h
  P[0].append((h,H,(x,s,y,u)))
 elif l[0]>T:
  stats['above']+=1
  if M[1] is None or l[1]<M[1][1]:M[1]=l
  P[1].append((l,L,(x,s,y,u)))
 elif stats['nodes']>q.budget or len(x)==len(y)==q.depth:
  stats['unresolved']+=1
  if len(fail)<8:fail.append((x,s,y,u))
 elif len(y)==q.depth or (len(x)<q.depth and box(x)[1]-box(x)[0]>=box(y)[1]-box(y)[0]):
  todo.extend((x+d,z,y,u)for d in A for z in sorted(G[0,s,d]))
 else:todo.extend((x,s,y+d,z)for d in A for z in sorted(G[1,u,d]))
gap=None; winners=[[],[]]
if M[0] and not fail:
 for i in range(2):
  if M[i] is None:continue
  W0={r:(v,r,z) for v,r,z in P[i] if (v[1]>=M[0][0] if i==0 else v[0]<=M[1][1])}
  winners[i]=list(W0.values())
 lo=max(v[1]for v,*_ in winners[0]);hi=min(U,min((v[0]for v,*_ in winners[1]),default=U))
 if lo<hi:gap=[lo,hi]
def default(z):
 assert isinstance(z,F)
 return str(z)
print(json.dumps(dict(window=list(map(str,(T,U))),states=len(R),proof_bans=proof,edges=len(E),
 stats=dict(stats),center_bans=C0,fail=fail,winners=winners,excluded_open_interval=gap,
 interval_approx=list(map(float,gap))if gap else None),indent=2,default=default))
