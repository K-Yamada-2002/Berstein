"""Bound exact background for 1–2 reversal orbits of length 3 plus one of length 4."""
from fractions import Fraction as Q
from itertools import product,combinations
from functools import cache
from math import floor,ceil
import json,time
D='123';C=(''.join(t) for t in product(D,repeat=3)); C=list(C);S=2**90
orbits=lambda n:sorted({tuple(sorted({w,w[::-1]})) for w in map(''.join,product(D,repeat=n))})
def cap(B):
 P={w[:i] for w in B for i in range(len(w))}
 def good(w):return all(x not in w for x in B)
 @cache
 def ctx(w):return max((p for p in P if w.endswith(p)),key=len)
 @cache
 def step(s,j):return ctx(s+j) if good(s+j) else None
 V=set(P)
 while (W:={s for s in V if any(step(s,j) in V for j in D)})!=V:V=W
 @cache
 def tail(s,p):
  w=[]
  for _ in range(34):
   j=next(j for j in (D[::-1] if p else D) if step(s,j) in V)
   w.append(int(j));s=step(s,j);p^=1
  return w
 xs=[]
 for w in C:
  if not good(w) or ctx(w) not in V:continue
  a,b,c,d=1,0,0,1
  for j in [*map(int,w),*tail(ctx(w),1)]:a,b,c,d=b,a+j*b,d,c+j*d
  x,y=b*S//d,(a+b)*S//(c+d);xs.append((w,min(x,y),max(x,y)+1))
 low=upper=0
 for p,l,h in xs:
  for q,ll,hh in xs:
   if good(p[::-1]+'3'+q):
    low=max(low,3*S+l+ll);upper=max(upper,3*S+h+hh)
 return low,upper
R=orbits(3);long=orbits(4)
keep=[];tested=redundant=unresolved=0;t=time.monotonic();T=Q('4.12')*S
for n in (1,2):
 for base in combinations(R,n):
  B=set().union(*base)
  for word in long:
   # An orbit is redundant precisely when a shorter forbidden word occurs.
   if any(b in word[0] for b in B):redundant+=1;continue
   U=B|set(word);a,b=cap(U);tested+=1
   if a<=T<b:unresolved+=1
   if 0<b<=T:keep.append(dict(bans=sorted(U),new=word,cap_display=b/S,upper=str(Q(b,S))))
print(json.dumps(dict(eligible=len(keep),tested=tested,redundant=redundant,unresolved=unresolved,elapsed=time.monotonic()-t,shortlist=keep)))
