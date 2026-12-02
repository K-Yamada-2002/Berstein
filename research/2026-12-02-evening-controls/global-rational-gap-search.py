"""Screen exact rational heights in the unrestricted Markov spectrum for 4<T<4.4."""
from pathlib import Path
from fractions import Fraction as Q
from functools import cache
from itertools import product
import os,sys,json
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'research/2026-12-01-rational-state'))
from rational_cf_product import main
T=Q(sys.argv[1]); depth=int(sys.argv[2]);nmax=int(sys.argv[3])
assert 4<T<Q('4.4') # every 4 entry has height ≥4.4; larger digit exceeds T
J=Q(5,19),Q(19,24);A='123'
assert all(J[0]<=1/(i+J[1])<=1/(i+J[0])<=J[1]for i in range(1,4))
@cache
def hull(w):
 a,b=J
 for d in reversed(w):a,b=1/(int(d)+b),1/(int(d)+a)
 return a,b
found=set()
stack=[('','')];visits=0
while stack:
 p,q=stack.pop();l,h=hull(p);a,b=hull(q);visits+=1
 if 3+h+b<=T:continue
 if 3+l+a>T:
  w=p[::-1]+'3'+q
  found|={w,w[::-1]}
  continue
 if len(p)==len(q)==depth:continue
 if len(q)==depth or len(p)<depth and h-l>=b-a:stack.extend((p+d,q)for d in A)
 else:stack.extend((p,q+d)for d in A)
bans=[]
for w in sorted(found,key=lambda x:(len(x),x)):
 if not any(v in w for v in bans):bans.append(w)
assert set(bans)=={w[::-1]for w in bans}
print(json.dumps(dict(stage='necessary-words',height=str(T),depth=depth,bans=bans,visits=visits)),flush=True)
print(json.dumps(main(str(T),tuple(bans),'/',nmax,True)),flush=True)
