"""Compare fixed-point interval primitives with exact rational values.
This is an arithmetic regression, not a substitute for the algebraic proof."""
from fractions import Fraction as F
import random,json
R=random.Random(20261229); Q=1<<40; H=1<<59
def over(p,q,z):
    return (p[0]*z//(q[0] if p[0]<0 else q[1]), -(-p[1]*z//(q[1] if p[1]<0 else q[0])))
def product(p,q):
    return (p[0]*(q[1] if p[0]<0 else q[0])//Q,-(-p[1]*(q[0] if p[1]<0 else q[1])//Q))
def factor(r,a,b):
    def f(t,u,hi):return H+(t*u+(Q-1 if hi else 0))//Q
    x=[(Q*f(t,a[0],False)//f(t,b[1],True),-(-Q*f(t,a[1],True)//f(t,b[0],False)))for t in r]
    return min(u[0]for u in x),max(u[1]for u in x)
def diff(p,q):return p[0]-q[1],p[1]-q[0]
def bracket(j,n):return R.randint(j[0],j[1])/n
def enc(x,scale,spread):
    p=x*scale;l=p.numerator//p.denominator
    return max(0,l-spread),min(scale,l+1+spread)
def center(r,a,b,s,p,z):
    return product(product(over(diff(p,s),diff(b,a),z),factor(r,a,s)),factor(r,b,p))
def within(v,r,z):return F(r[0],z)<=v<=F(r[1],z)
def cf():
    return F(R.randint(1,99999),100000)
tested=0; sign=[0,0]; max_scaled=0
for _ in range(40000):
    # Parent hull and reference are positive CFs. Use both pivot signs,
    # broad/narrow r-intervals, and all centered scale choices.
    a,b=sorted((cf(),cf()));s,p=cf(),cf()
    if a==b:continue
    r=cf();z=Q<<R.randrange(12)
    A,B,S,P=[enc(t,H,R.randrange(5))for t in (a,b,s,p)]
    h=R.randrange(1<<32)
    T=enc(r,Q,h)
    if diff(B,A)[0]<=z//2:continue
    val=lambda x:(x-a)/(b-a)*(1+r*b)/(1+r*x)
    exact=val(p)-val(s)
    itr=center(T,A,B,S,P,z)
    assert within(exact,itr,z),(r,a,b,s,p,itr,exact)
    assert within(-exact,(-itr[1],-itr[0]),z)
    assert exact==(p-s)/(b-a)*(1+r*a)/(1+r*s)*(1+r*b)/(1+r*p)
    tested+=1;sign[exact<0]+=1
    max_scaled=max(max_scaled,abs(itr[0]),abs(itr[1]))
print(json.dumps(dict(tested=tested,sign_counts=sign,max_magnitude=max_scaled),indent=2))
