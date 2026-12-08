"""Exact outer cover in one language/central entrance. No global claim."""
from functools import lru_cache
from fractions import Fraction as F
import json,sys
A='123'; B=set();R=('11133','12132')
for f in sys.argv[1:2]:
 x=json.load(open(f));B.update(x['forbidden']+x['additional_bans'])
P=sorted({''}|{w[:i]for w in B for i in range(1,len(w))if not any(z in w[:i]for z in B)},key=lambda w:(-len(w),w))
G={}
for p in P:
 G[p]={d:next(q for q in P if (p+d).endswith(q)) for d in A if not any(z in p+d for z in B)}
while any(not G[p] for p in G):
 Q={p for p in G if G[p]};G={p:{d:q for d,q in G[p].items()if q in Q}for p in Q}
def state(w):return next(q for q in P if w.endswith(q))
assert all(not any(z in w for z in B)for w in R)
I=10**30
div=lambda a,b:a//b
up=lambda a,b:-(-a//b)
S={p:(I//4,4*I//5)for p in G}
for _ in range(50):
 S={p:(min(div(I*I,int(d)*I+S[q][1])for d,q in e.items()),
       max(up(I*I,int(d)*I+S[q][0])for d,q in e.items()))for p,e in G.items()}
@lru_cache(maxsize=110000)
def bound(w,p):
 l,h=S[p]
 for d in reversed(w):l,h=div(I*I,int(d)*I+h),up(I*I,int(d)*I+l)
 return l,h
x,y=map(F,sys.argv[2:4]); lo=div(x.numerator*I,x.denominator);hi=up(y.numerator*I,y.denominator)
res,budget=map(int,sys.argv[4:6])
tol=(hi-lo)//res
Q=[(R[0],state(R[0]),R[1],state(R[1]))];leaves=[];n=0
while Q and n<budget:
 u,p,v,q=Q.pop();n+=1
 a,b=bound(u,p);c,d=bound(v,q)
 l,h=3*I+a+c,3*I+b+d
 if l>hi or h<lo:continue
 if h-l<=tol:
  leaves.append((max(lo,l),min(hi,h)));continue
 if b-a>=d-c:Q.extend((u+k,s,v,q)for k,s in G[p].items())
 else:Q.extend((u,p,v+k,s)for k,s in G[q].items())
best=[]
if not Q:
 curr=lo
 for a,b in sorted(leaves):
  if a>curr:best.append((curr,a))
  curr=max(curr,b)
 if curr<hi:best.append((curr,hi))
print(json.dumps(dict(file=sys.argv[1],bans=sorted(B),resolution=res,window=[str(x),str(y)],
 nodes=n,leaves=len(leaves),incomplete=len(Q),gaps=len(best)if not Q else None,
 largest=[[str(F(a,I)),str(F(b,I))]for a,b in sorted(best,key=lambda g:g[0]-g[1])[:5]])))
