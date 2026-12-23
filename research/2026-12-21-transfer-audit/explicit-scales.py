"""Explicit log-grid paths for a conditional band at q=41/10, not a certificate of H."""
from fractions import Fraction as F
from math import isqrt
from decimal import Decimal, localcontext
import json
# Integer matrix traces for the doubled binary returns.
def tr(w):
    a,b,c,d=1,0,0,1
    for v in w:
        a,b,c,d=b,a+int(v)*b,d,c+int(v)*d
    assert a*d-b*c==1
    return a+d

def ln_atanh(x,steps=46):
    assert 1<=x<=2
    z=(x-1)/(x+1)
    p=z
    s=F()
    for i in range(steps):
        s+=2*p/(2*i+1)
        p*=z*z
    return s,s+2*p/((2*steps+1)*(1-z*z))
ln2=ln_atanh(F(2))
def log(x):
    n=0
    while x>2:
        n+=1;x/=2
    l,u=ln_atanh(x)
    return l+n*ln2[0],u+n*ln2[1]
def log_eigen(T):
    s=10**32
    r=isqrt((T*T-4)*s*s)
    a=F(T*s+r,2*s)
    b=F(T*s+r+1,2*s)
    return 2*log(a)[0],2*log(b)[1]
Q=10**26
def bracket(pair):
    lo,hi=pair
    return lo*Q//1, -(-hi*Q//1)
A=bracket(log_eigen(tr('12221'*2)))
B=bracket(log_eigen(tr('1221122'*2)))
import sys
if len(sys.argv)>1:
    x,y=sys.argv[1:3]
    w={'A':'12221'*2,'B':'1221122'*2}
    A=bracket(log_eigen(tr(''.join(w[k] for k in x))))
    B=bracket(log_eigen(tr(''.join(w[k] for k in y))))
    cases=[tuple(map(int,c.split(':'))) for c in sys.argv[3:]]
else:
    cases=[(10,512,1),(100,8192,1),(1000,32768,0),(1000,2097152,1),(10000,4194304,1)]
print(Q,*A,*B)
for d,k,pass_ in cases:
    print(d,k,pass_,*bracket(log(1+F(1,d))))
