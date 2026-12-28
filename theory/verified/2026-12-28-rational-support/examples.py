#!/usr/bin/env python3
"""Pure rational illustrations of the arbitrary-length binary trace lemma."""
from fractions import Fraction as Q
from itertools import product
from math import isqrt
import json

def mat(w):
    a,b,c,d=1,0,0,1
    for k in map(int,w):
        a,b,c,d=b,a+k*b,d,c+k*d
    assert a*d-b*c==(-1)**len(w)
    return a,b,c,d

def value(w,x):
    a,b,c,d=mat(w)
    return (a*x+b)/(c*x+d)

def bar(w):
    assert len(w)>=2
    if w[0]=='1':
        z=str(int(w[1])+1)+w[2:]
    else:
        z="1"+str(int(w[0])-1)+w[1:]
    a,b,c,d=mat(w)
    assert mat(z)==(c-a,d-b,c,d)
    return z

def prefix(w,p,n):
    return (w+p*n)[:n]

def check(U,V,t,letters):
    assert set(U+V)<=set("12") and len(U)>=2 and len(V)>=2
    P=U+bar(V)[::-1]; T=U+V[::-1]
    a,b,c,d=mat(P)
    delta=Q(b-c,d);r=4+delta
    error=Q(1,mat(U)[3]**2)+Q(1,mat(V)[3]**2)
    assert max(abs(r-t[0]),abs(r-t[1]))<error
    if '3' in P:
        assert letters=="23"
        for s,z,x in product(letters,repeat=3):
            w=P+s+T+"3"+P+z+P+x+"2"
            center=len(P+s+T)
            assert w[center]=="3"
            for i,k in enumerate(w):
                if k=="3" and i!=center:
                    assert w[i-1] in "23" or w[i+1] in "23",w
        cap=3+Q(4,9)+Q(4,5)
    else:
        assert letters=="12" and set(P+T)<=set("12")
        cap=2+Q(8,5)
    assert t[0]-error>cap
    # Exact invariant ternary interval; two first-letter ranges disjoint.
    J=(Q(1,4),Q(4,5))
    def hull(w):
        return sorted(value(w,x) for x in J)
    assert all(J[0]<=hull(k)[0]<=hull(k)[1]<=J[1] for k in "123")
    h0,h1=hull(letters[0]),hull(letters[1])
    assert h0[0]>h1[1]
    # Check 64 exact finite parallel compositions, including reversal.
    for code in product(letters,repeat=6):
        x,z=Q(b,d),Q(c,d)
        for s in code[::-1]:
            x,z=value(P+s,x),value(P[::-1]+s,z)
            assert x-z==delta and 0<x<1 and 0<z<1
        y=1-z
        assert 3+x+y==r
    # Exact positive min derivative usable for Cantor mass argument.
    l=[]
    for s in letters:
        aa,bb,cc,dd=mat(P+s)
        l.append(Q(1,(cc+dd*J[1])**2))
    lam=min(l)
    assert 0<lam<1
    return dict(length=len(U),U=U,V=V,P_length=len(P),digits=letters,
                rational=str(r),error_bound=str(error),
                competitor_cap=str(cap),minimum_derivative_lower=str(lam),
                exact_compositions=64)

out=[]
for n in [8,12,20,40]:
    U=prefix("121221122122","1122122",n)
    V=prefix("212212211221","2211221",n)
    out.append(dict(target="4.1",**check(U,V,(Q(41,10),)*2,"12")))
D=10**100; a=isqrt(3*D*D)
assert a*a<3*D*D<(a+1)**2
t=1+Q(2*a,D),1+Q(2*(a+1),D)
for n in [8,12,20,40]:
    U=V=prefix("","12",n)
    out.append(dict(target="1+2sqrt(3)",**check(U,V,t,"23")))
print(json.dumps(out,indent=2))
