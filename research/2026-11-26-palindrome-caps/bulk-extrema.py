"""Isolate the exact extremizers of a background, not only an upper bound."""
from guard import cap,H,BULKS
from itertools import product
from fractions import Fraction as Q
import sys
bans=tuple(sorted(sys.argv[1].split(',')))
cap(bans,'1221','1332')
(_,p,q),_=BULKS[bans]
size=len(p)
assert size==len(q)>=max(map(len,bans))
P={w[:i] for w in bans for i in range(len(w))}
def legal(w):return not any(v in w for v in bans)
def state(w):return max((v for v in P if w.endswith(v)),key=len)
def orbit(w):
 p0=state('3'+w);s=p0;seen={};u=''
 while (s,(len(w)+len(u))%2) not in seen:
  o=(len(w)+len(u))%2;seen[s,o]=len(u)
  d=next(t for t in ('321' if o else '123') if legal(s+t))
  u+=d;s=state(s+d)
 j=seen[s,(len(w)+len(u))%2];v,z=w+u[:j],u[j:]
 assert legal('3'+v+z*(4+max(map(len,bans))//len(z)))
 return v,z
r,s=orbit(p),orbit(q)
lo=3+H(r[0]+r[1]*20)[0]+H(s[0]+s[1]*20)[0]
hi=3+H(r[0]+r[1]*20)[1]+H(s[0]+s[1]*20)[1]
# Separate all other simultaneous radius cylinders using the exact
# candidate's lower enclosure. Uses no shared greedy cap in recursion.
found=set()
n=0
def rec(a,b):
 global n
 n+=1
 if 3+H(a)[1]+H(b)[1]<lo:return
 if len(a)==size and len(b)==size:
  found.add((a,b));return
 args=[(a+d,b) if len(a)<=len(b) else (a,b+d) for d in '123']
 for a,b in args:
  if legal(a[::-1]+'3'+b):rec(a,b)
rec('','')
print('background bound and limit',bans,float(lo),float(hi),'rational 10^-18 bracket',
      (lo*10**18).__floor__(),(hi*10**18).__ceil__(),'radius',size,'checked',n,flush=True)
print('candidate periods',r,s,'remaining prefix pairs',len(found))
assert found<={(p,q),(q,p)},found
