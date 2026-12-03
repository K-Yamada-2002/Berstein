"""Direct rational finite-window guard and L padding for a proposed sparse restriction."""
import argparse, json
from collections import deque, Counter
from fractions import Fraction as Q
from functools import cache
from itertools import product
P=argparse.ArgumentParser(description=__doc__)
P.add_argument('threshold',type=Q);P.add_argument('radius',type=int)
P.add_argument('root');P.add_argument('extra')
P.add_argument("--near-only",action="store_true")
P.add_argument("--bulk-extrema",action="store_true")
o=P.parse_args()
J=(Q(1,4),Q(4,5));A="123"; T=o.threshold;N=o.radius
B0=tuple("1313,21312,311131213,312131113,3131,131212131".split(','))
E=tuple(filter(None,o.extra.split(',')));B=B0+E
L,R=o.root.split('/')
assert set(B)=={w[::-1]for w in B}
assert all(J[0]<=1/(d+J[1])<=1/(d+J[0])<=J[1]for d in (1,2,3))
assert 2+2*J[1]<T
def good(w,ban=B):return not any(b in w for b in ban)
@cache
def box(w):
 a,b=J
 for d in reversed(w):a,b=1/(int(d)+b),1/(int(d)+a)
 return a,b
def wider(p,q):
 a,b=box(p);c,d=box(q)
 return b-a>=d-c
PREF={w[:i] for w in B for i in range(len(w))}
@cache
def suffix(v):return max((w for w in PREF if v.endswith(w)),key=len)
@cache
def legal_upper(v):
 # Alternating digit choice gives upper tail by strict cylinder order.
 # All retained suffixes can be extended with a single binary choice
 # to the all-2 loop, verified again in the pad stage below.
 u=suffix(v)
 for i in range(53):
  order=A if (len(v)%2==0)else A[::-1]
  d=next(d for d in order if good(u+d))
  v+=d;u=suffix(u+d)
 return box(v)[1]
assert box('3')[1]<box('2')[0]<box('2')[1]<box('1')[0]
# Bulk: retain the original 6 legality, not the new restrictions, up to depth N.
# Then require each unresolved centered window contains one of the new banned words.
todo=[('','')];v=0;hit=[]
if o.near_only:todo=[]
while todo:
 p,q=todo.pop();v+=1
 if 3+box(p)[1]+box(q)[1]<=T:continue
 if o.bulk_extrema and (not good(p[::-1]+"3"+q) or 3+legal_upper(p)+legal_upper(q)<=T):continue
 if len(p)==len(q)==N:
  w=p[::-1]+"3"+q
  assert not good(w,E),(p,q)
  hit.append(w);continue
 if len(q)==N or len(p)<N and wider(p,q):
  todo.extend((p+d,q)for d in A if good((p+d)[::-1]+"3"+q,B0))
 else:
  todo.extend((p,q+d)for d in A if good(p[::-1]+"3"+q+d,B0))
# Root-near: every position -N..N except zero. Ignore cross-mark forbidden
# words entirely, which gives the most conservative bound valid for this root.
def one(a,b,j):
 assert good(a)and good(b)
 stack=[(a,b)]; count=0; pmax=j+N; qmax=max(len(b),N+1-j)
 peak=Q(0)
 while stack:
  p,q=stack.pop();count+=1
  if len(p)<j:
   stack.extend((p+d,q)for d in A if good(p+d));continue
  if p[j-1]!='3':continue
  x=p[:j-1][::-1]+'3'+q; y=p[j:]
  ux=box(x)[1];uy=box(y)[1]
  t=3+ux+uy
  if t<=T:
   peak=max(peak,t);continue
  if len(p)>=pmax and len(q)>=qmax:
   raise AssertionError((j,p,q,t))
  if len(p)>=pmax or len(q)<qmax and wider(x,y):
   stack.extend((p,q+d)for d in A if good(q+d))
  else:
   stack.extend((p+d,q)for d in A if good(p+d))
 return count,peak
near=[]
for a,b in ((L,R),(R,L)):
 for j in range(1,N+1):
  v0,peak=one(a,b,j)
  near.append((a,j,v0,str(peak)))
# Explicit exhaustive pad pairs in prefix quotient.
S={w[:i] for w in B for i in range(len(w))}
def state(w):return max((s for s in S if w.endswith(s)),key=len)
states={s for s in S if good(s)}
while True:
 t={s for s in states if any(good(s+d)and state(s+d) in states for d in A)}
 if t==states:break
 states=t
assert states=={s for s in S if good(s)}
sep="2"*max(map(len,B))
def pad(s):
 todo=deque([(s,'')]); seen={s}
 while todo:
  c,w=todo.popleft()
  if good(c+sep):return w
  for d in A:
   f=state(c+d)
   if good(c+d) and f not in seen:seen.add(f);todo.append((f,w+d))
 raise AssertionError(s)
pads={s:pad(s) for s in states}
for a,b in product(states,repeat=2):
 assert good(a+pads[a]+sep+pads[b][::-1]+b[::-1])
print(json.dumps(dict(threshold=str(T),radius=N,root=[L,R],extra=E,bulk_visits=v,bulk_excluded=hit,
 near=near,padding=dict(pairs=len(states)**2,separator=len(sep),counts=dict(Counter(pads.values())),pads=pads))))
