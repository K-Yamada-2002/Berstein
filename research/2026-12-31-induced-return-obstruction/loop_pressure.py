'''Exact first-return binding and derivative pressure lower signs. Each loop
is prefix-free first return in the literal deterministic quotient graph.'''
from fractions import Fraction as F
from pathlib import Path
import json,sys
SCALE=10**12
def read(path):
 it=iter(Path(path).read_text().split());N,Q=map(int,[next(it),next(it)]);S=[]
 for _ in range(N):
  name=next(it);a,b,l,h=[F(int(next(it)),Q)for _ in range(4)];k=int(next(it));E=[]
  for j in range(k):E.append((int(next(it)),next(it),tuple(map(int,[next(it)for _ in range(4)]))))
  S.append((a,b,l,h,E))
 return S
def mat(w):
 a,b,c,d=1,0,0,1
 for x in map(int,w):a,b,c,d=b,a+x*b,d,c+x*d
 return a,b,c,d
def val(M,x):a,b,c,d=M;return (a*x+b)/(c*x+d)
def tr(M):a,b,c,d=M;return a,c,b,d
def root_lower(x,p):
 n,d=p.numerator,p.denominator;a=x.numerator**n*SCALE**d;b=x.denominator**n;lo,hi=0,SCALE+1
 while hi-lo>1:
  m=(lo+hi)//2
  if m**d*b<=a:lo=m
  else:hi=m
 assert lo**d*b<=a<(lo+1)**d*b;return lo
base=read(sys.argv[1]);E=[{w:j for j,w,M in e if len(w)==1 and w in '123'}for a,b,l,h,e in base];i=int(sys.argv[2]);L=int(sys.argv[3]);A=read(sys.argv[4]);assert len(A)==1;a,b,l,h,V=A[0];W={w for j,w,M in V};assert len(W)==len(V)and len(W)>1
for j,w,M in V:
 assert j==0 and M==mat(w);q=i
 for k,d in enumerate(w):q=E[q][d];assert (q==i)==(k==len(w)-1)
 assert all(not u.startswith(w)for u in W-{w});assert all(a<=val(M,x)<=b for x in (a,b));assert all(l<=val(tr(M),x)<=h for x in (l,h));assert len(w)<=L
# Check no first return of length<=L omitted.
Q0=[(i,'')];allw=set()
for q,w in Q0:
 if len(w)==L:continue
 for d,j in E[q].items():
  z=w+d
  if j==i:allw.add(z)
  else:Q0.append((j,z))
assert W==allw
rows=[]
for s in (F(1,2),F(3,5)):
 lo=sum(root_lower(F(1,c*b+d),2*s)for _,w,(a0,b0,c,d)in V); rows.append(dict(s=str(s),scaled_sum_lower=lo,scale=SCALE,strict_pressure_lower=lo>SCALE))
print(json.dumps(dict(state=i,L=L,loops=len(W),past=[str(l),str(h)],tail=[str(a),str(b)],returns=sorted(W),pressure=rows),indent=2))
