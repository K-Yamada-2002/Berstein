"""Independent coefficient proof of the transfer operator signs.
Coordinate z=1-2x, |z|<=7/12. Unlike the repository's atanh/exp
bounds, compute (2/h)^a with binomial sum in (h-2)/h, exact
Fractions, independent rational coefficients, and quantize at 10^50.
"""
from fractions import Fraction as F
from math import comb
from functools import lru_cache
from independent import langs,graph,audit,short
from pathlib import Path
import json
Q=10**50
R=72
@lru_cache(None)
def power(a,h):
  x=F(h-2,h); c=F(1); total=c
  for k in range(1,401):
    c*=F(k-1-a,k)*x
    total+=c
  # 1<a<2: coefficients from k=2 positive. ratio < x.
  assert 1<a<2 and c>0
  return total,total+c*x/(1-x)
def bounds(x):return x.numerator//x.denominator,-((-x.numerator)//x.denominator)
def coeff(h,j,a):
  lo,hi=power(a,h)
  z=F((-4)**j,h**j)
  factor=abs(z); coeffs=[]
  for k in range(R+1):
    x=lo*factor*Q;y=hi*factor*Q
    if z>0:coeffs.append((bounds(x)[0],bounds(y)[1]))
    else:coeffs.append((-bounds(y)[1],-bounds(x)[0]))
    factor *= (a+j+k)/(h*(k+1))
  # first omitted abs coeff multiplied by worst domain x^(R+1).
  # ratio next/first decreases in n, max bound at n=R+1.
  x=F(7,12)
  tail=hi*factor*Q*x**(R+1)/(1-x*(a+j+R+1)/(h*(R+2)))
  return coeffs,bounds(tail)[1]
def verify(n,s,lower):
  E,live,strong=graph(langs[n]); states=sorted(live)
  index={p:i for i,p in enumerate(states)}
  vec=[list(map(int,l.split())) for l in (audit/(n+'.poly')).read_text().splitlines()]
  assert len(vec)==len(states) and strong
  translated=[[sum(v[k]*comb(k,j) for k in range(j,len(v))) for j in range(len(v))] for v in vec]
  coeffs={d:[coeff(2*d+1,j,2*s) for j in range(len(vec[0]))] for d in range(1,4)}
  minimum=None
  for i,p in enumerate(states):
    v=vec[i];assert v[0]>sum(map(abs,v[1:]))
    A=[-a*Q for a in v]+[0]*(R+1-len(v));B=A.copy();err=0
    for c,t in E[p].items():
      if t not in live:continue
      for z,(terms,tail) in zip(translated[index[t]],coeffs[int(c)]):
        err+=abs(z)*tail
        for k,(a,b) in enumerate(terms):
          A[k]+=min(a*z,b*z);B[k]+=max(a*z,b*z)
    err += sum((max(abs(a),abs(b))*7**k+12**k-1)//12**k for k,(a,b) in enumerate(zip(A[1:],B[1:]),1))
    margin=(A[0] if lower else -B[0])-err
    assert margin>0,(n,s,lower,p)
    rate=F(margin,Q*v[0])
    if minimum is None or rate<minimum:minimum=rate
  return bounds(minimum*10**22)[0]
if __name__=="__main__":
    out={}
    for name in ('short13','short17'):
      out[name]={}
      for side in ('lower','upper'):
        s=F(short[name][side]['bound'])
        m=verify(name,s,side=='lower')
        out[name][side]=dict(bound=str(s),margin_times_10_22=m)
    
    print(json.dumps(out,indent=2))
