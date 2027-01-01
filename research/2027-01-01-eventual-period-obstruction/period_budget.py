from itertools import product
from math import gcd,log,prod
from fractions import Fraction as F
import sys,json
P=int(sys.argv[1]);PR=[p for p in range(2,300) if all(p%d for d in range(2,int(p**.5)+1))]
def val(d,p):
 e=0
 while d%p==0:d//=p;e+=1
 return e,d
def nonsplit(d,p):
 e,u=val(d,p)
 return e%2 or (u%8!=1 if p==2 else pow(u%p,(p-1)//2,p)!=1)
def D(w):
 a,b,c,d=1,0,0,1
 for k in w:a,b,c,d=b,a+k*b,d,c+k*d
 A,B,C=c,d-a,-b;g=gcd(gcd(A,B),C)
 A,B,C=A//g,B//g,C//g
 return B*B-4*A*C
def necklace(w):return all(w<=w[j:]+w[:j] for j in range(1,len(w)))
Ds=set();out=[]
for l in range(1,P+1):
 for w in product(range(1,4),repeat=l):
  if necklace(w):Ds.add(D(w))
 if l not in (4,6,8,10,12,P):continue
 # build p coverage among all discriminants. Exponent e ensures the
 # valuation bound fails for every possible tail at p, not just one.
 rows=[]
 for p in PR:
  covered={d for d in Ds if nonsplit(d,p)}
  if not covered:continue
  maxv=max(val(d,p)[0] for d in covered)
  e=maxv//2+1
  rows.append((p,e,covered,maxv))
 remain=Ds.copy();choices=[]
 while remain:
  p,e,cover,mx=max(rows,key=lambda r:len(remain&r[2])/(log(r[0])*r[1]))
  got=len(remain&cover)
  if not got:raise RuntimeError("increase prime budget")
  choices.append((p,e,mx,got));remain-=cover
 n=prod(p**e for p,e,_,_ in choices)
 lo=max(F('4.311350055452570359'),F('4.31135'))
 a=(lo*n).numerator//(lo*n).denominator+1
 while gcd(a,n)>1:a+=1
 t=F(a,n)
 if t>F('4.52'):
  # increase one denominator exponent to guarantee an admissible rational
  p,e,mx,got=choices[0]
  while t>F('4.52'):
   n*=p;a=(lo*n).numerator//(lo*n).denominator+1
   while gcd(a,n)>1:a+=1
   t=F(a,n)
  choices[0]=(p,val(n,p)[0],mx,got)
 result=dict(period_budget=l,discriminants=len(Ds),choices=choices,t=str(t),approx=float(t))
 out.append(result);print(result,flush=True)
open('period-budget.json','w').write(json.dumps(out,indent=2)+'\n')
