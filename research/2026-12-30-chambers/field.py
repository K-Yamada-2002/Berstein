"""Basic real arithmetic in Q(sqrt(26)) and the trace chart."""
from fractions import Fraction as F
from functools import total_ordering
from math import isqrt

if not __debug__:
    raise SystemExit("assertions required")


@total_ordering
class K:
    def __init__(self,a=0,b=0):
        if isinstance(a,K):
            assert not b
            self.a,self.b=a.a,a.b
        else:
            self.a,self.b=F(a),F(b)

    def __add__(self,y):
        y=K(y)
        return K(self.a+y.a,self.b+y.b)

    __radd__=__add__

    def __neg__(self):
        return K(-self.a,-self.b)

    def __sub__(self,y):
        return self+-K(y)

    def __rsub__(self,y):
        return -self+y

    def __mul__(self,y):
        y=K(y)
        return K(self.a*y.a+26*self.b*y.b,self.a*y.b+self.b*y.a)

    __rmul__=__mul__

    def conj(self):
        return K(self.a,-self.b)

    def __truediv__(self,y):
        y=K(y)
        z=self*y.conj()
        d=y.a*y.a-26*y.b*y.b
        return K(z.a/d,z.b/d)

    def __rtruediv__(self,y):
        return K(y)/self

    def __eq__(self,y):
        z=self-K(y)
        return z.a==z.b==0

    def __lt__(self,y):
        z=self-K(y)
        a,b=z.a,z.b
        if a==0: return b<0
        if b==0: return a<0
        if (a<0)==(b<0): return a<0
        return (a*a>26*b*b)==(a<0)

    def __abs__(self):
        return -self if self<0 else self

    def __repr__(self):
        return f"K({self.a},{self.b})"

    def data(self):
        return [str(self.a),str(self.b)]

    def floor(self,n):
        q=10**n
        root=isqrt(26*q*q)
        while True:
            x,y=(self.a+self.b*F(root+j,q) for j in range(2))
            a=x*10**n//1
            if a==y*10**n//1:
                assert K(a)<=self*10**n<a+1
                return a
            q*=10
            root=isqrt(26*q*q)


def sqrt_floor(x,n):
    h=isqrt(x.floor(2*n))
    assert K(h*h)<=x*10**(2*n)<(h+1)**2
    return h


def sq(x):
    return x*x


def dot(x,y):
    assert len(x)==len(y)
    return sum(a*b for a,b in zip(x,y))


def norm(z):
    return dot(z,z)+sq(z[0])


def transpose(A):
    return list(zip(*A))


def solve(A,b):
    rows=[[K(t) for t in a]+[K(y)] for a,y in zip(A,b)]
    assert len(rows)==len(b)==3
    for i in range(3):
        k=next(k for k in range(i,3) if rows[k][i]!=0)
        rows[k],rows[i]=rows[i],rows[k]
        rows[i]=[x/rows[i][i] for x in rows[i]]
        for j in range(3):
            if j!=i:
                v=rows[j][i]
                rows[j]=[x-v*y for x,y in zip(rows[j],rows[i])]
    z=[r[-1] for r in rows]
    assert all(dot(a,z)==y for a,y in zip(A,b))
    return z


def matrix(w):
    a,b,c,d=1,0,0,1
    for k in map(int,w):
        a,b,c,d=b,a+k*b,d,c+k*d
    return a,b,c,d


def act(w,x):
    a,b,c,d=matrix(w)
    return (a*x+b)/(c*x+d)


def period(w):
    a,b,c,d=matrix(w)
    assert a*d-b*c==1 and a+d==102
    x=K(a-d,20)/(2*c)
    assert 0<x<1 and act(w,x)==x
    return x


def row(x,y):
    return (x+y,K(1),-x*y)


def side(z,x,y):
    t,u,v=z
    return (1+t)*x+u-(1-t+v*x)*y
