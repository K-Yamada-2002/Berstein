"""Exact boundaries of a 131,132,231 model gap around a supplied empty point."""
from fractions import Fraction as F
from functools import cache
from pathlib import Path
import json,sys
B=['131','132','231']; J=F(5,19),F(19,24)
good=lambda s:not any(w in s for w in B)
@cache
def box(s):
 a,b=J
 for c in s[::-1]:a,b=1/(int(c)+b),1/(int(c)+a)
 return a,b
root=json.load(open(sys.argv[1]))[0]; l,h=map(F,root['window']); c=(l+h)/2
# A legal two-suffix can always be continued; use 13->133 then 2s.
assert all(good(w+('3' if w=='13' else '')+'222')for w in (a+b for a in '123' for b in '123'))
def canonical(f,p):
 for k in range(1,len(p)):
  if len(p)%k==0 and p[:k]*(len(p)//k)==p:p=p[:k];break
 while f and f[-1]==p[-1]:f=f[:-1];p=p[-1]+p[:-1]
 return f,p
@cache
def opt(w,upper):
 f=w;s=w[-2:]; seen={}
 while (s,upper) not in seen:
  seen[s,upper]=len(f)
  d=next(x for x in ('123' if upper else '321') if good(s+x))
  f+=d;s=(s+d)[-2:];upper=not upper
 k=seen[s,upper];return canonical(f[:k],f[k:])
def cand(a,b,up):
 u,v=sorted((opt(a,len(a)%2==int(not up)),opt(b,len(b)%2==int(not up))))
 x,y=box((u[0]+u[1]*150)[:120]);z,w=box((v[0]+v[1]*150)[:120])
 return 3+x+z,3+y+w,u,v
t=[('11','11')]; L={};H={};n=0
while t:
 a,b=t.pop();n+=1
 x,y=box(a);z,w=box(b)
 if 3+y+w<c:
  s,t0,u,v=cand(a,b,True);L[u,v]=(s,t0);continue
 if 3+x+z>c:
  s,t0,u,v=cand(a,b,False);H[u,v]=(s,t0);continue
 assert len(a+b)<64
 if y-x>=w-z:t.extend((a+d,b)for d in '123' if good(a+d))
 else:t.extend((a,b+d)for d in '123' if good(b+d))
u=max(L,key=L.get);v=min(H,key=H.get)
assert all(x==u or L[x][1]<L[u][0]for x in L)
assert all(x==v or H[v][1]<H[x][0]for x in H)
assert L[u][1]<l<h<H[v][0]
print(json.dumps(dict(visits=n,left_candidates=len(L),right_candidates=len(H),alpha=u,beta=v,approx=[float(L[u][0]),float(H[v][0])],certificate_bounds=[[str(y)for y in x]for x in [L[u],H[v]]]),indent=2))
