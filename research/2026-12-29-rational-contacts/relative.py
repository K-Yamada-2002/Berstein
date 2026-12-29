"""Exact, small sample test of the reductions used in the second moment."""
from collections import Counter
from math import gcd, isqrt
from graphs import det, multiply, roots


def check(m):
    n = m**4
    unit = isqrt(n)
    counts = Counter()
    totals = [0,0,0]
    box = list(roots(m,10))
    for A in box:
        a,b,c,d = A
        for B in box:
            X = multiply((d,-b,-c,a),B)
            q = gcd(*X)
            assert n%q==0
            D = n//q
            P = tuple(x//q for x in X)
            assert det(P)==D*D and gcd(*P)==1
            assert multiply(A,P)==tuple(D*x for x in B)
            u,v,w,z = P
            t = u+z-2*D
            u-=D
            assert v*w==D*t+u*(t-u)
            h = max(abs(x-y) for x,y in zip(A,B))
            assert 5*unit*max(abs(u),abs(v),abs(w),abs(t-u))<=6*h*D
            assert abs(t)*unit**2<=3*h*h*D
            counts[q,P]+=1
            for j in range(3):
                totals[j]+=h**3*m**(j+2)<=unit**3
    for (q,P),count in counts.items():
        # No two different representatives of one row lattice in this box.
        s = sum(j+q//j if j*j!=q else j for j in range(1,isqrt(q)+1) if q%j==0)
        assert count<=s
    print(m,len(box),len(counts),max(counts.values(),default=0),*totals)
    return sum(totals)


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    print("total",sum(check(m) for m in range(1,15)))
