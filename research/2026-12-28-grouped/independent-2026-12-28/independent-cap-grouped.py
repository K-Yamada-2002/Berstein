"""Independent forward prefix-length automaton and mixed quadratic extremal bound for grouped history.
No imports from Berstein checker, guard, literal or projective code.
Input only pinned chart and freshly generated six-rule plan from the replay.
"""
from pathlib import Path
from collections import deque,defaultdict,Counter
from fractions import Fraction as F
import hashlib,math,json,sys
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path('pr152-replay')
H=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
chart=root/'chart'; alarms=root/'alarms'
assert H(chart)=='8ebf9c3df98756f5f58741be21344aa61a2c9217ef153b046f2f0f9d34a775fd'
assert H(alarms)=="2ca0bbc0a391d8ce16e681bed65897dfe2d1e9be815d5c16d04518411d6d9de4"
rounded='4.311772865443973885'
rows=chart.read_text().splitlines()
adj=[tuple(map(int,line.split()[:3])) for line in rows[1:35]]
with alarms.open() as f:
 active=tuple(map(int,next(f).split()));nr=int(next(f))
 patterns=[]
 for _ in range(nr):
  x=next(f).split();ns=int(x[0]);pfx,core,sfx=x[1+ns:]
  for o in map(int,x[1:1+ns]):
   for s in sfx.split(','):
    seq=tuple(map(int,('' if pfx=='-' else pfx)+core+('' if s=='-' else s)))
    patterns.append((o,seq))
patterns.extend((i,tuple(map(int,w))) for i,w in ((6,'1321131211231'),(6,'121321131211231'),(5,'121321131211231')))
# Use explicit prefix identities, rather than keeping merged leftover suffixes.
# At state (i,P), P stores (pattern,positive matched length); start a new
# one for each pattern at i, then advance all on the next digit.
initial=[(i,()) for i in range(34)]; states=initial.copy();ids={x:i for i,x in enumerate(states)}
edges=[]
for q,(i,P) in enumerate(states):
 for d,j in enumerate(adj[i],1):
  if j<0:continue
  nextset=[]
  for p,k in list(P)+[(p,0) for p,(o,w) in enumerate(patterns) if o==i]:
   w=patterns[p][1]
   if w[k]==d:nextset.append((p,k+1))
  if any(k==len(patterns[p][1]) for p,k in nextset):continue
  u=(j,tuple(sorted(set(nextset))))
  if u not in ids:ids[u]=len(states);states.append(u)
  edges.append((q,d,ids[u]))
# Padding via shortest distance in the reversed finite automaton.
pred=defaultdict(list)
for i,d,j in edges:pred[j].append(i)
dst=16;assert states[dst]==(16,()) and (dst,2,dst) in edges
q=deque([dst]);distance={dst:0}
while q:
 i=q.popleft()
 for j in pred[i]:
  if j not in distance:distance[j]=distance[i]+1;q.append(j)
assert len(distance)==len(states) and max(distance.values())<=4
# For noncentral positions in either arm, include both reverse language
# and possible crossing of the fixed central block.
G=defaultdict(list)
for i,d,j in edges:G[('o',i)].append((d,('o',j)));G[('i',j)].append((d,('i',i)))
stems=('111111','1231');roots=(1,32)
for i,(w,r) in enumerate(zip(stems,roots)):
 s=('i',r); word=w[::-1]+'3'+stems[1-i]
 for k,d in enumerate(map(int,word)):
  t=('o',roots[1-i]) if k==len(word)-1 else ('x',i,k)
  G[s].append((d,t));s=t
live=set(G)
while True:
 nxt={s for s in live if any(t in live for d,t in G[s])}
 if nxt==live:break
 live=nxt
def best(start,maximize=True):
 # Alternating lexicographic extremum of all infinite words.
 choices=frozenset([start]);p=1;seen={};out=[]
 while (choices,p) not in seen:
  seen[(choices,p)]=len(out)
  legal=[(d,t) for s in choices for d,t in G[s] if t in live]
  m=sorted({d for d,t in legal},reverse=((p==0)==maximize))[0]
  out.append(m);choices=frozenset(t for d,t in legal if d==m);p^=1
 k=seen[(choices,p)]
 return tuple(out[:k]),tuple(out[k:])
def cf(w,x):
 for d in reversed(w):x=1/(d+x)
 return x
def bound(pair):
 p,q=pair
 assert len(q)>0
 w=(p+q*((200+len(q)-1)//len(q)))[:180]
 a,b=sorted((cf(w,F(0)),cf(w,F(1))))
 return a,b
candidates=[]
for i,d,j in edges:
 if d!=3 or ('o',j) not in live or ('i',i) not in live:continue
 p,q=best(('i',i)),best(('o',j))
 l0,l1=bound(p);r0,r1=bound(q)
 candidates.append((3+l0+r0,3+l1+r1,i,j,p,q))
maxlo=max(x[0] for x in candidates)
maxhi=max(x[1] for x in candidates)
assert maxlo<=maxhi
# All potential maxima are resolved algebraically. Evaluate the periodic
# quadratic fixed point from a Möbius matrix product.
def mat(w):
 a,b,c,d=1,0,0,1
 for n in w:a,b,c,d=b,a+n*b,d,c+n*d
 return a,b,c,d
def qmul(x,y,m):return x[0]*y[0]+m*x[1]*y[1],x[0]*y[1]+x[1]*y[0]
def qadd(x,y):return x[0]+y[0],x[1]+y[1]
def scale(n,x):return n*x[0],n*x[1]
def divide(x,y,m):
 t=y[0]**2-m*y[1]**2
 assert t
 return scale(1/t,qmul(x,(y[0],-y[1]),m))
def algebraic(pair,m):
 p,q=pair;a,b,c,d=mat(q)
 disc=(a-d)**2+4*b*c
 assert disc%m==0 and math.isqrt(disc//m)**2==disc//m
 x=(F(a-d,2*c),F(math.isqrt(disc//m),2*c))
 a,b,c,d=mat(p)
 return divide(qadd(scale(a,x),(F(b),F(0))),qadd(scale(c,x),(F(d),F(0))),m)
exact=(F(54874265423,12726276186),F(-1,126410),F(-2,503373))
near=[]
for l,h,i,j,p,q in candidates:
 if h<maxlo:continue
 a,b=algebraic(p,165),algebraic(q,10)
 assert a==(F(14927,25282),F(-1,126410))
 assert b==(F(363167,503373),F(-2,503373))
 assert (F(3)+a[0]+b[0],a[1],b[1])==exact
 near.append((i,j,''.join(map(str,p[0])),''.join(map(str,p[1])),''.join(map(str,q[0])),''.join(map(str,q[1]))))
assert near
# Direct exact radical bounds, no mixed radical floating comparisons.
den=10**250
def rad(n):
 k=math.isqrt(n*den*den)
 return F(k,den),F(k+1,den)
d0,d1=rad(165);e0,e1=rad(10)
r0=exact[0]+exact[1]*d1+exact[2]*e1
r1=exact[0]+exact[1]*d0+exact[2]*e0
hi=F(rounded);lo=hi-F(1,10**18)
assert lo<r0<=r1<hi
assert maxlo<r0<=r1<maxhi
# Sole noncentral 3 in the fixed central stem, surrounds by fixed words
# 213111111 and 1 before the two outward roots. Use best/outer bound.
left=(bound(best(('o',roots[0]),False))[0],bound(best(('o',roots[0]),True))[1]);right=(bound(best(('o',roots[1]),False))[0],bound(best(('o',roots[1]),True))[1])
fixed=3+max(cf(tuple(map(int,'213111111')),x) for x in left)+max(cf((1,),x) for x in right)
assert fixed<lo
print(json.dumps(dict(patterns=len(patterns),state_count=len(states),edge_count=len(edges),
 padding_max=max(distance.values()),candidates=len(candidates),near_ties=near,
 exact=list(map(str,exact)),fixed_upper=float(fixed),fixed_upper_fraction=str(fixed),strict_decimal_upper=rounded),indent=2))
