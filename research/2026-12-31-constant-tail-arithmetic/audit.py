"""Independent quadratic reciprocal fold and short-language guard audit."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
import json,sys,gzip
B=('131','2132','2312','2313','3132');assert set(B)=={w[::-1]for w in B}
J=F(5,19),F(19,24)
def legal(w):return not any(b in w for b in B)
def interval(w):
 a,b=J
 for k in reversed(w):a,b=1/(int(k)+b),1/(int(k)+a)
 return a,b
assert all(J[0]<=1/(int(k)+J[1])<=1/(int(k)+J[0])<=J[1]for k in '123')
# All physical radius-two windows for every noncentral 3.
g=[3+interval(w[:2][::-1])[1]+interval(w[3:])[1]
 for w in map(''.join,product('123',repeat=5))if w[2]=='3' and legal(w)]
guard=max(g);assert guard==F(139957,34155)<F('4.097702')
@lru_cache(maxsize=100000)
def exact(w):
 assert len(w)>=2 and set(w[:2])<={'1','2'} and not set(w)-set('123')
 assert legal(w+'2222')
 a,b=F(-1),F(1)
 for k in reversed(w):
  a+=int(k);d=a*a-2*b*b;assert d
  a,b=a/d,-b/d
 return a,b
lo,hi=map(F,sys.argv[2:4]);seen=set();count=0;maxden=0;maxlen=0;minval=F(100);maxval=F(0);winner=None;large=set()
for line in (gzip.open(sys.argv[1],'rt') if sys.argv[1].endswith('.gz') else open(sys.argv[1])):
 r=json.loads(line);u,v=r['u'],r['v'];t=F(r['t'])
 a,b=exact(u);c,d=exact(v)
 assert b+d==0 and 3+a+c==t
 assert t.denominator==r['den'] and lo<=t<=hi and t>guard
 assert F('4.082')<t<F('4.52173')
 seen.add(t);count+=1;maxval=max(maxval,t);minval=min(minval,t);maxlen=max(maxlen,len(u),len(v))
 if t.denominator>maxden:maxden=t.denominator;winner=r
 if t.denominator>10**6:large.add(t)
assert count
print(json.dumps(dict(rows=count,distinct_values=len(seen),distinct_den_gt_1e6=len(large),
 minimum=str(minval),maximum=str(maxval),max_denominator=maxden,highest_denominator=winner,
 max_literal_prefix=maxlen,unique_prefixes=exact.cache_info().misses,
 noncentral_bound=str(guard),guard_patterns=len(g)),indent=2))
