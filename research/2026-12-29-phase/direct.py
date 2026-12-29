"""Direct form comparisons at actual finite event heights."""
from math import isqrt
from phase import *
from profile import start_at, last, squared


def check(label,pair,Q):
    a,b = [F(*last(label,arm,Q)) for arm in pair]
    C = 3+a+b
    u,v = F(1,a.denominator**2),F(1,b.denominator**2)
    e = 1 if label[1]=="L" else -1
    z = a-(C+e*(u-v)/C)/2
    T = squared(label,pair,Q)/4
    # Express (p-zq)^2 - Tq^2 with one common denominator.
    D,S = z.denominator,z.numerator
    r,s = T.numerator,T.denominator
    lower = isqrt((r*D*D*10**60)//s)
    assert Q<10**30
    equality = []
    for q in range(1,Q+1):
        # Include both neighbors of both roots, allowing one unit
        # of extra floor error in either direction.
        for sign in (-1,1):
            p0 = (S*q*10**30+sign*q*lower)//(D*10**30)
            for p in range(p0-1,p0+3):
                numerator = s*(D*p-S*q)**2-r*q*q*D*D
                assert abs(numerator)>=s*D*D
                if abs(numerator)==s*D*D:
                    equality.append((F(p,q),1 if numerator>0 else -1))
    if label==PERIODIC:
        assert {(a,e),(-3-b,e)}<=set(equality)
    else:
        assert set(equality)=={(a,e),(-3-b,e)}
    return len(set(equality))


if __name__=="__main__":
    counts = [0,0]
    for lab,e,pair,*_ in cases():
        Q = start_at(lab,pair)
        for q in sorted({Q,max(Q,200000)}):
            print(lab,q,check(lab,pair,q),flush=True)
            counts[0] += 1
            counts[1] += q
    print(*counts)
