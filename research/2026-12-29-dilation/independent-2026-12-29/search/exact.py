"""Independent literal DFA + outward rational extrema; finite exclusion only."""
from fractions import Fraction as F
from math import isqrt
import json,sys
from functools import lru_cache
from pathlib import Path
B=Path(__file__).with_name('bans.txt').read_text().splitlines()
# All proper prefixes of literal forbidden strings; longest suffix state.
S=sorted({''}|{w[:i] for w in B for i in range(1,len(w))})
def state(w):return max((s for s in S if w.endswith(s)),key=len)
G={s:tuple((int(d),state(s+d)) for d in '123' if not any((s+d).endswith(b) for b in B)) for s in S}
assert all(G.values())
o,j=state('222'),state('111')
Q=10**28
def sqrt(n):
 a=isqrt(n*Q*Q);assert a*a<n*Q*Q<(a+1)**2
 return F(a,Q),F(a+1,Q)
alpha=tuple(x-1 for x in sqrt(2));m=tuple((2*x-7)/11 for x in sqrt(26));s=tuple((2*x-7)/5 for x in sqrt(26))
L={i:F(1,4) for i in S};H={i:F(4,5) for i in S}
for _ in range(48):
 L,H=({i:min(1/(d+H[k]) for d,k in G[i]) for i in S},{i:max(1/(d+L[k]) for d,k in G[i]) for i in S})
def append(M,d):a,b,c,e=M;return b,a+d*b,e,c+d*e
def val(M,x):a,b,c,d=M;return (a*x+b)/(c*x+d)
def delta(x,y,r):return (x-y)/((1+r*x)*(1+r*y))
I=(1,0,0,1)
def raw(M,i,center,shape):
 lo,hi=sorted((val(M,L[i]),val(M,H[i])))
 # For positive arguments derivative of signed difference wrt r has opposite
 # sign; use both endpoints for each ordered numerator extremum.
 return min(delta(lo,center[1],r) for r in shape),max(delta(hi,center[0],r) for r in shape)
def check_min():
 M=I;i=j;diff=[]
 for c in '323111':
  d=int(c)
  for k,v in G[i]:
   if k!=d:diff.append(raw(append(M,k),v,m,s)[0])
  i=dict(G[i])[d];M=append(M,d)
 assert i==j and M==(16,25,55,86)
 assert len(diff)==9 and min(diff)>F(437,10**7)
 return len(diff)
def audit(t0,t1,e0,e1,rad,limit=100000):
 R=(alpha[0]-rad,alpha[1]+rad)
 @lru_cache(maxsize=20000)
 def node(side,M,i):
  a,b=raw(M,i,m if side else alpha,s if side else R)
  if side:a=max(a,0)
  return a,b,M,i
 stack=[(node(0,I,o),node(1,I,j),0)];internal=leaves=maxdep=0
 while stack:
  x,y,k=stack.pop();maxdep=max(maxdep,k)
  a=x[0]+t0*y[0]+e0;b=x[1]+t1*y[1]+e1
  assert a<=b
  if a>0 or b<0:leaves+=1;continue
  internal+=1
  if internal>=limit or k>=100:return None
  if x[1]-x[0]>=t1*(y[1]-y[0]):
   stack.extend((node(0,append(x[2],d),i),y,k+1) for d,i in G[x[3]])
  else:
   stack.extend((x,node(1,append(y[2],d),i),k+1) for d,i in G[y[3]])
 return dict(internal=internal,leaves=leaves,max_depth=maxdep,T=[str(t0),str(t1)],e=[str(e0),str(e1)],shape_radius=str(rad))
if __name__=='__main__':
 assert check_min()==9
 a=list(map(F,sys.argv[1:6])) if len(sys.argv)>1 else list(map(F,['225.9','226.1','0.00006095','0.00006105','0.000001']))
 print(json.dumps(audit(*a),indent=2))
