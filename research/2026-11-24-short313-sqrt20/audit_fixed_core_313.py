"""All-position cap with fixed central exceptions and unrestricted legal tails."""
from fractions import Fraction as Q
from functools import lru_cache
from pathlib import Path
import json,sys
T=(Q(1,4),Q(4,5))
def cf(w,t):
 for d in reversed(w):t=1/(int(d)+t)
 return t
assert all(T[0]<=cf(d,T[1])<=cf(d,T[0])<=T[1] for d in '123')
A='123'; cycle='1213'
assert 3+T[1]+1/(2+T[0]) < Q(447213595499958,10**14)
@lru_cache(None)
def upper(prefix,history):
 history=history[-2:]
 tail=''
 # Outward digit at index j+1: for maximization alternate small, large.
 for j in range(len(prefix),len(prefix)+70):
  ds=[d for d in A if not (history+d).endswith('313')]
  assert '2' in ds
  digit=ds[0] if j%2==0 else ds[-1]
  history=(history+digit)[-2:];tail+=digit
 return max(cf(prefix+tail,x) for x in T)
def check(a,b):
 assert min(len(a),len(b))>=4 and '313' not in a and '313' not in b
 w=a[::-1]+'3'+b
 for v in (w,w[::-1]):
  for j in range(2,len(v)):
   if v[j-2:j+1]!='313':continue
   # All positions outside the core must see v[:j] before an improving
   # 3 closing this forbidden word. That segment already differs from
   # every phase of the greedy word, so all such tails are <= greedy.
   if any(all(d==cycle[(i+s)%4] for i,d in enumerate(v[:j])) for s in range(4)):
    return 'blocker failure',a,b,v,j
 bound=Q(0)
 for i,x in enumerate(w):
  if x!='3' or i==len(a):continue
  y=3+upper(w[:i][::-1],w[::-1])+upper(w[i+1:],w)
  bound=max(bound,y)
 if bound>=Q(447213595499958,10**14):return 'core peak failure',a,b,float(bound)
 return bound
def t20():
 # x=[0;overline(1213)] solves x^2+3x-11/4=0;
 # verify equality of the corresponding fractional-linear matrix.
 a,b,c,d=1,0,0,1
 for k in map(int,cycle):a,b,c,d=b,a+b*k,d,c+d*k
 assert d-a==3*c and 4*b==11*c
 # Therefore 3+2*x=sqrt(20). Comparisons are exact.
 assert Q(447213595499958,10**14)**2>20
def go():
 files=sys.argv[1:]
 roots={('1211','1311')}
 for f in files:
  roots.update((x['a'],x['b']) for x in json.loads(Path(f).read_text())['chain'])
 t20()
 vals=[check(a,b) for a,b in sorted(roots)]
 bad=[v for v in vals if isinstance(v,tuple)]
 good=[v for v in vals if not isinstance(v,tuple)]
 print(json.dumps({'roots':len(roots),'passed':len(good),'max_fixed':float(max(good,default=0)),'failures':bad},indent=2))
 assert not bad
if __name__=='__main__':go()
