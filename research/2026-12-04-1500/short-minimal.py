#!/usr/bin/env python3
from functools import lru_cache
from fractions import Fraction as F
from itertools import combinations
import json,sys
BASE=('1313','21312','311131213','312131113','3131','131212131')
target=F(sys.argv[1]) if len(sys.argv)>1 else F('4.373456')
add=tuple(sys.argv[2:]) or ('12121',)
J=(F(1,4),F(4,5)); A='123'
assert all(J[0]<=1/(int(d)+J[1])<=1/(int(d)+J[0])<=J[1] for d in A)
assert 2+2*J[1]<target
@lru_cache(None)
def box(w):
 x,y=J
 for d in reversed(w):x,y=1/(int(d)+y),1/(int(d)+x)
 return x,y
def test(B):
 assert set(B)=={w[::-1] for w in B}
 def legal(w):return not any(u in w for u in B)
 pre=sorted({w[:i] for w in B for i in range(len(w))}|{''},key=lambda w:(-len(w),w))
 def st(w):return next(s for s in pre if w.endswith(s))
 @lru_cache(None)
 def greedy(u,parity,k=18):
  out=''
  for _ in range(k):
   order=A[::-1] if parity else A
   opt=next((a for a in order if legal(u+a)),None)
   assert opt is not None
   out+=opt;u=st(u+opt);parity=not parity
  return out
 assert box('3')[1]<box('2')[0]<box('2')[1]<box('1')[0]
 peak=F(0); seen=0
 todo=[('','')]
 while todo:
  a,b=todo.pop();seen+=1
  if not legal(a[::-1]+'3'+b):continue
  c,d=a+greedy(st(a),len(a)%2),b+greedy(st(b),len(b)%2)
  cap=3+box(c)[1]+box(d)[1]
  if cap<=target:peak=max(peak,cap);continue
  # Try a bounded suffix extension with all 2's, obeying restrictions
  # all our candidate words have no all-2 factor so this tests infinite legality.
  if legal(c[::-1]+'3'+d) and legal('2'*12+c[::-1]+'3'+d+'2'*12):
   low=3+box(c)[0]+box(d)[0]
   if low>target:return dict(bans=B,kind='rival',nodes=seen,witness=[c,d],min=str(low),lower=float(low))
  if seen>=100000 or (len(a)>=18 and len(b)>=18):return dict(bans=B,kind='unknown',nodes=seen,open=[a,b])
  wa=box(a)[1]-box(a)[0];wb=box(b)[1]-box(b)[0]
  if len(b)>=18 or len(a)<18 and wa>=wb:todo.extend((a+x,b)for x in A)
  else:todo.extend((a,b+x)for x in A)
 return dict(bans=B,kind='guard',nodes=seen,cap=str(peak),upper=float(peak))
groups=tuple(dict.fromkeys([tuple(sorted(set([w,w[::-1]]))) for w in BASE+add]))
seen={}
for k in range(1,len(groups)+1):
 for P in combinations(groups,k):
  B=tuple(sorted(w for z in P for w in z))
  if not all(w in B for w in add):continue
  if any(t['kind']=='guard' and set(bs)<=set(B) for bs,t in seen.items()):continue
  t=test(B);seen[B]=t;print(json.dumps(t),flush=True)
