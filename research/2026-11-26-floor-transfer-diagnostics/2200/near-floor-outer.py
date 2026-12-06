"""Finite necessary constraints and rigorous outer envelope; never tests inclusion."""
from fractions import Fraction as F
from functools import cache
from itertools import product
from collections import Counter
from pathlib import Path
import json,sys
J=(F('0.2637'),F('0.7914'))
D='123'
A=F(sys.argv[1]) if len(sys.argv)>1 else F('4.47197')
B=F(sys.argv[2]) if len(sys.argv)>2 else F('4.472135954999')
# Find every minimal-on-growth oriented center cut in the radius-limited test.
@cache
def mat(s):
 if not s:return 1,0,0,1
 a,b,c,d=mat(s[:-1]);v=int(s[-1]);return b,a+v*b,d,c+v*d
@cache
def hb(s):
 a,b,c,d=mat(s);x,y=((a*t+b)/(c*t+d) for t in J)
 return (x,y) if x<y else (y,x)
assert all(J[0] <= hb(d)[0] <= hb(d)[1] <= J[1] for d in D)
assert 2+2*J[1]<A and 0<A<=B<F(4498461954488373330162667,10**24) and B*B<20
ban={}
for m in range(2,13):
 out=sorted(ban)
 for k in range(1,m-1):
  l=m-1-k
  # A word with a lower bound already too large has no admissible extensions.
  for a in product(D, repeat=k):
   a=''.join(a);al=hb(a)[0]
   if 3+al+J[1]<=B:continue
   for b in product(D, repeat=l):
    b=''.join(b)
    if 3+al+hb(b)[0]<=B:continue
    c=a[::-1]+'3'+b
    if any(w in c for w in out):continue
    if c in ban:continue
    ban[c]=k
  # Cuts can be reused immediately for the next length; keep reflections.
 assert all(w[::-1] in ban for w in list(ban))
 print('cuts',m,len(ban),flush=True)
P=sorted({''}|{w[:i] for w in ban for i in range(len(w))},key=lambda p:(-len(p),p))
@cache
def nextctx(p,d):
 s=p+d
 if any(s.endswith(w) for w in ban):return None
 return next(w for w in P if s.endswith(w))
E={p:{d:x for d in D if (x:=nextctx(p,d)) is not None} for p in P}
live=set(E)
while True:
 q={p for p in live if set(E[p].values())&live}
 if q==live:break
 live=q
E={p:{d:x for d,x in E[p].items() if x in live} for p in live}
print('DFA',len(P),len(live),flush=True)
@cache
def ctx(w):
 return next(p for p in P if w.endswith(p))
@cache
def tail(p,increasing):
 w=''
 for _ in range(44):
  d=(min if increasing else max)(E[p]);p=E[p][d]
  w+=d;increasing=not increasing
 return hb(w)
@cache
def hull(w):
 p=ctx('3'+w)
 if p not in live:return None
 a,b,c,d=mat(w)
 x,y=tail(p,False)[0],tail(p,True)[1]
 v=((a*t+b)/(c*t+d) for t in (x,y))
 return tuple(sorted(v))
F0=[('','')];layers=[];gaps=[]
for depth in range(41):
 F1=[];ov=[]
 for a,b in F0:
  H,G=hull(a),hull(b)
  if H is None or G is None:continue
  l=3+H[0]+G[0];r=3+H[1]+G[1]
  if r<A or l>B:continue
  if b<a: a,b=b,a;H,G=G,H
  ov.append((max(A,l),min(B,r)))
  for digit in D:
   x,y=(a+digit,b) if H[1]-H[0]>=G[1]-G[0] else (a,b+digit)
   if not any(w in x[::-1]+'3'+y for w in ban):
    F1.append((x,y) if x<=y else (y,x))
 F1=list(set(F1));c=A;missing=[]
 for l,r in sorted(ov):
  if l>c:missing.append((c,l))
  c=max(c,r)
 if c<B:missing.append((c,B))
 m=max(missing,key=lambda v:v[1]-v[0],default=None)
 row=(depth,len(ov),len(F1),len(missing),None if m is None else tuple(map(str,m)))
 layers.append(row)
 print('depth',row[:4],None if m is None else tuple(map(float,m)),flush=True)
 gaps=missing
 if len(F1)>150000 or not F1 or missing:break
 F0=F1
Path('outer.json').write_text(json.dumps(dict(a=str(A),b=str(B),cuts=ban,layers=layers,gaps=[list(map(str,g)) for g in gaps]),indent=2))
