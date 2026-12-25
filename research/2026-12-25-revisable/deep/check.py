"""Rational checks and a concrete family of two-sided replacements."""
from fractions import Fraction as F
from itertools import product
from math import isqrt
from hashlib import sha256
import json

A = '121222112221121211122222222222'
B = '212211222112121212121222222222'
W = '3133'
J = (F(5,19), F(19,24))
K = (F(1,3), F(3,4))
R = (F('.41421'), F('.41422'))
L = (F('.960'), F('.961'))
M = (F('.959'), F('.962'))


def add(m, d):
    a,b,c,e = m
    return b,a+b*d,e,c+e*d


def mat(w):
    m = 1,0,0,1
    for d in w:
        m = add(m, int(d))
    return m


def value(m, x):
    a,b,c,d = m
    p,q = x.numerator, x.denominator
    return F(a*p+b*q,c*p+d*q)


def hull(m, ij):
    return tuple(sorted(value(m,x) for x in ij))


def P(r,x):
    return x/(1+r*x)


def endpoint(k, digits):
    unit = 10**digits
    n = isqrt(k*unit**2)
    return F(n,unit), F(n+1,unit)


def matrix_constants(digits=20):
    assert mat(W)==(4,13,15,49)
    assert mat('23')==(1,3,2,7)
    return tuple((x-45)/30 for x in endpoint(2805,digits))


def constants():
    a = matrix_constants()
    b = hull(mat('23'),a)
    assert F('.2654') < a[0] <= a[1] < F('.2655')
    x0,x1 = J
    assert 3+2/(1+x1) > F('4.11')
    assert 3+1/(1+1/(3+x0))+1/(2+x1) > F('4.11')
    assert 3+1/(1+x0)+1/(3+x0) < F('4.099')
    m = hull(mat('2'*8), (F(0),F(1)))
    assert R[0] < m[0] < m[1] < R[1]
    assert 3+m[1]+hull(mat('1'*6),K)[1] < F('4.04')
    assert R[0] < endpoint(2,20)[0]-1 < endpoint(2,20)[1]-1 < R[1]
    for r,s,p,q,t in product(R,R,b,b,L):
        z = ((1+r*p)/(1+s*q))**2
        assert M[0] < z*t < M[1]
        assert F('.080') < F('.081')*z and F('.085')*z < F('.086')
    assert F('.085')/49 < F('.002')
    for r,q in product(R,b):
        def dev(x):
            return P(r,x)-P(r,q)
        assert dev(0) < -F('.30') and dev(1) > F('.30')
        assert dev(hull(mat('1'),J)[0]) > F('.08')
        assert dev(hull(mat('3'),J)[1]) < -F('.09')
        assert -F('.056') < dev(hull(mat('2'),J)[0])
        assert dev(hull(mat('2'),J)[1]) < F('.006')
        for w in ('21','22'):
            assert dev(hull(mat(w),J)[1]) < -F('.0068')
    assert (F('.056')+F('.002'))/L[0] < F('.07')
    assert L[0]*F('.0068') > F('.006')
    assert (1+M[1])*(1/(3+x0)-a[0]) < F('.081')
    t = 1/(2+x1)
    assert M[0]*(t-a[1])*(1+a[0]/3)/(1+t/3) > F('.085')
    for r,p in product(R,b):
        for x,y in product(hull(mat('3'+'1'*24),K),hull(mat('1'*25),K)):
            u,v = P(r,p)-P(r,x), P(r,y)-P(r,p)
            assert u>0 and v>0
    # The limiting logarithmic projection uses r=s=sqrt(2)-1.
    for r,p,x,y in product(tuple(v-1 for v in endpoint(2,20)),b,
                           hull(mat('3'+'1'*24),K),hull(mat('1'*25),K)):
        q = (P(r,p)-P(r,x))/(P(r,y)-P(r,p))
        assert L[0] < q < L[1]
    phi = tuple((v-1)/2 for v in endpoint(5,20))
    for r,p,x,y in product(tuple(v-1 for v in endpoint(2,20)),b,
                           hull(mat('3'),phi),phi):
        assert 1/((1+r*p)*(7+2*a[0]))**2 < F('.013')
        u,v = P(r,p)-P(r,x),P(r,y)-P(r,p)
        assert v>F('.124') and L[0]<u/v
        assert (u+F('.083')*F('.013')/52**2)/v < L[1]


def witness(low, high):
    # Seek whole pairs of cylinders. No negative conclusion on a cutoff.
    u, v = A+'3'+'1'*6, B+'1'+'1'*6
    todo = [(u,v,mat(u),mat(v))]
    for n in range(1,20001):
        x,y,m,k = todo.pop()
        p,q = hull(m,K)
        r,s = hull(k,K)
        if p+r > high or q+s < low:
            continue
        if low < p+r and q+s < high:
            return x[len(A):],y[len(B):],n
        for d in (1,2):
            if q-p > s-r:
                todo.append((x+str(d),y,add(m,d),k))
            else:
                todo.append((x,y+str(d),m,add(k,d)))
    raise RuntimeError('search inconclusive')


def examples():
    for u in (A,B):
        assert not len(u)%2 and set(u)=={'1','2'} and u.endswith('2'*8)
    assert L[0] < F(mat(A)[3],mat(B)[3])**2 < L[1]
    for x,y in product(J,J):
        z = 3+value(mat(A),x)+value(mat(B),y)
        assert F('4.1') < z < F('4.100001')
    a = matrix_constants(260)
    p,q = (value(mat(A+'23'),x)+value(mat(B+'23'),x) for x in a)
    assert F('4.10000001244934') < 3+p <= 3+q < F('4.10000001244935')
    records = []
    for h in range(1,41):
        _,_,c,d = mat(A+'23'+W*h)
        lo = q+F('.082')/(d+c*a[0])**2
        hi = p+F('.084')/(d+c*a[1])**2
        assert lo < hi
        x,y,n = witness(lo,hi)
        assert x.startswith('3'+'1'*6) and y.startswith('1'*7)
        assert set(x[1:]+y)<={'1','2'}
        for t,u in product(K,K):
            z = value(mat(A+x),t)+value(mat(B+y),u)
            assert lo < z < hi
        records.append((h,x,y,n))
    return dict(A=A,B=B,first=records[0],last=records[-1],
                count=len(records),nodes=sum(t[-1] for t in records),
                sha256=sha256(json.dumps(records).encode()).hexdigest())


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('enable assertions')
    constants()
    print(json.dumps(examples(),indent=2))
