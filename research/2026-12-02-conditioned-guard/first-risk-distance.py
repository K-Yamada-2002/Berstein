"""Find earliest shifted rival excursion within the original marked model."""
from pathlib import Path
from fractions import Fraction as F
from itertools import product
from functools import cache
import json,sys
H=json.loads(Path(sys.argv[1]).read_text())
N=H['radius']; target=F(H['goal']); R0=('111321','121331')
B=tuple('1313,21312,311131213,312131113,3131,131212131'.split(','))
# The radius input must be the complete RAW box screening, not a sample.
words=[t[2]for t in H['words']]
J=(F(1,4),F(4,5)); D='123'
P={v[:i] for v in B for i in range(len(v))}
def good(w):return not any(b in w for b in B)
@cache
def st(w):return max((p for p in P if w.endswith(p)),key=len)
@cache
def hull(w):
 l,h=J
 for d in reversed(w):l,h=1/(int(d)+h),1/(int(d)+l)
 return l,h
@cache
def strongest(s,parity):
 w=''
 for _ in range(46):
  d=next(d for d in (D if parity==0 else D[::-1])if good(s+d))
  s=st(s+d);w+=d;parity=1-parity
 return w
def compatible(a,n,w):
 # word w begins at position n+1 in the outward arm
 if n>=len(a):
  for mid in map(''.join,product(D,repeat=n-len(a))):
   v=a+mid+w
   if good(v):yield v
 elif a[n:min(len(a),n+len(w))]==w[:max(0,len(a)-n)]:
  v=a[:n]+w
  if good(v):yield v
out=[]
for j in range(N+1,30):
 count=0; lower_witness=None; max_hi=F(0)
 for side in (0,1):
  a,b=R0[side],R0[1-side]
  for w in words:
   for p in compatible(a,j-N-1,w):
    assert p[j-1]=='3' and len(p)==j+N
    count+=1
    x,y=p[:j-1][::-1]+'3'+b,p[j:]
    X=x+strongest(st(b),len(x)%2);Y=y+strongest(st(p),len(y)%2)
    l,v=hull(X);r,s=hull(Y);lo,hi=3+l+r,3+v+s
    max_hi=max(hi,max_hi)
    if lo>target:
     lower_witness=dict(side=a,j=j,block=p,other=b,max_lower=str(lo),max_upper=str(hi),forward_continuation=Y[len(y):],other_continuation=X[len(x):])
 if lower_witness:
  out.append(dict(j=j,candidates=count,upper_display=float(max_hi),earliest_witness=lower_witness));break
 assert max_hi<=target,(j,max_hi)
 out.append(dict(j=j,candidates=count,upper_display=float(max_hi),earliest_witness=None))
else:raise RuntimeError("no witness before limit")
print(json.dumps(dict(target=str(target),radius=N,checks=out),indent=2))
