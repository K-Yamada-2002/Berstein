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
p.add_argument('--bins',type=int,default=128)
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

# Full partition survives, even when the refinement budget is exhausted.
import heapq
todo=[]; count=0; stats=Counter(); S=[0]*(q.bins+1); Wd=(U-T)/q.bins
def push(x,s,y,u):
 global count
 stats['boxes']+=1
 l,L=calc(x,s,y,u,False);h,H=calc(x,s,y,u,True)
 a,b=max(T,l[0]),min(U,h[1])
 if a>b:stats['outside']+=1;return
 count+=1;heapq.heappush(todo,(-(b-a),count,a,b,x,s,y,u))
def close(a,b):
 lo=(a-T)//Wd
 hi=(b-T)//Wd
 if T+lo*Wd==a:lo-=1
 # Count every bin a safe cylinder can intersect, including shared endpoints.
 l=max(0,lo);h=min(q.bins-1,hi)
 if l<=h:S[l]+=1;S[h+1]-=1
for s,d,u in E:
 if d=='3':push('',s,'',u)
while todo:
 w,_,a,b,x,s,y,u=heapq.heappop(todo);stats['popped']+=1
 if -w<=Wd/2 or stats['popped']>=q.budget or len(x)==len(y)==q.depth:
  close(a,b)
 else:
  if len(y)==q.depth or (len(x)<q.depth and box(x)[1]-box(x)[0]>=box(y)[1]-box(y)[0]):
   for d in A:
    for z in sorted(G[0,s,d]):push(x+d,z,y,u)
  else:
   for d in A:
    for z in sorted(G[1,u,d]):push(x,s,y+d,z)
 if stats['popped']>=q.budget:
  for _,_,a,b,*_ in todo:close(a,b)
  stats['budget_retained']=len(todo);break
n=0;gaps=[]
for i,m in enumerate(S[:-1]):
 n+=m;assert n>=0
 if not n:
  a=T+i*Wd;b=a+Wd
  if gaps and gaps[-1][1]==a:gaps[-1][1]=b
  else:gaps.append([a,b])
print(json.dumps(dict(a=str(T),b=str(U),states=len(R),bans=len(W),stats=dict(stats),excluded=[[str(a),str(b)] for a,b in gaps],decimals=[[float(a),float(b)] for a,b in gaps]),indent=2))
