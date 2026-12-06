"""Extract the exact single exceptional maximum, to be used with outward windows."""
from pathlib import Path
from fractions import Fraction as F
from math import isqrt
import json,sys
a,b=(json.loads(Path(f).read_text())for f in sys.argv[1:3])
assert a['root']==b['root']==['11133','12132'] and a['radius']==b['radius']==24
assert F(a['threshold'])==F(b['threshold'])
assert a['bulk']['unresolved_count']==1 and a['bulk']['unresolved'][0][:2]==b['bulk']['exceptional'][0]
assert all(x['passed']for x in a['near']) and all(not x['exceptional']for x in b['near'])
P,Q=b['bulk']['exceptional'][0]; W=a['bans'];V=[v[::-1]for v in W]
def greedy(w,W):
 states=sorted({s[:i]for s in W for i in range(len(s))if all(p not in s[:i]for p in W)},key=lambda s:(-len(s),s))
 def ctx(w):return next(x for x in states if w.endswith(x))
 live={s:{d:ctx(s+d)for d in '123' if not any(v in s+d for v in W)}for s in states}
 assert all(live.values())
 s=ctx('3'+w); past={}
 while (s,len(w)%2)not in past:
  past[s,len(w)%2]=len(w);d=(max if len(w)%2 else min)(live[s]);w+=d;s=live[s][d]
 k=past[s,len(w)%2];return w[:k],w[k:]
L,R=greedy(P,V),greedy(Q,W)
def matrix(w):
 a,b,c,d=1,0,0,1
 for x in map(int,w): a,b,c,d=b,a+x*b,d,c+x*d
 return a,b,c,d
def squarefree(D):
 a=1;b=2
 while b*b<=D:
  while D%(b*b)==0:D//=b*b;a*=b
  b+=1
 return a,D
def expr(w,p):
 a,b,c,d=matrix(p);k,D=squarefree((a-d)**2+4*b*c)
 x=F(a-d,2*c);y=F(k,2*c)
 a,b,c,d=matrix(w);u,v=a*x+b,a*y;z,s=c*x+d,c*y
 q=z*z-D*s*s
 return (u*z-v*s*D)/q,(v*z-u*s)/q,D
u,v=expr(*L),expr(*R)
z=10**70
def bracket(f):
 a,b,d=f;k=isqrt(d*z*z)
 return sorted([a+b*F(k,z),a+b*F(k+1,z)])
x,y=bracket(u),bracket(v);lo,hi=3+x[0]+y[0],3+x[1]+y[1]
def contains(w,p):
 x,y=w
 return p in x+y*max(4,len(p))
# Both exact maximizing rays lack both forced crossing markers.
# For every possible crossing in the real chart, one forced marker
# appears before the marked 3, so equality is impossible.
strict_crossing=not any(contains(w,p)for w in (L,R)for p in ('33','23121'))
print(json.dumps(dict(left=L,right=R,strict_crossing=strict_crossing,
  rational=str(3+u[0]+v[0]),radicals=[(str(w[1]),w[2])for w in (u,v)],
  bracket=list(map(str,(lo,hi))),rational_test=a['threshold'],threshold_leq_lower=F(a['threshold'])<=lo),indent=2))
