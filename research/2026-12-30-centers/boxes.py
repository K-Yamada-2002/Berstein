"""Outward rational intervals for (2), (3) and all three-plane systems."""
from itertools import permutations
from math import isqrt

if not __debug__:
    raise SystemExit("enable assertions")

Q=10**80
PLACES=42


def up(n,d):
    return -((-n)//d)


class I:
    __slots__=("l","h")

    def __init__(self,n,h=None):
        if h is None:
            if isinstance(n,I):
                self.l,self.h=n.l,n.h
            else:
                assert type(n) is int
                self.l=self.h=n*Q
        else:
            assert type(n) is type(h) is int and n<=h
            self.l,self.h=n,h

    def __repr__(self):
        return f"I({self.l},{self.h})"

    def __add__(self,b):
        x=I(b)
        return I(self.l+x.l,self.h+x.h)

    __radd__=__add__

    def __neg__(self):
        return I(-self.h,-self.l)

    def __sub__(self,b):
        return self+-I(b)

    def __rsub__(self,b):
        return I(b)+-self

    def __mul__(self,b):
        x=I(b)
        v=(self.l*x.l,self.l*x.h,self.h*x.l,self.h*x.h)
        return I(min(v)//Q,up(max(v),Q))

    __rmul__=__mul__

    def __truediv__(self,b):
        x=I(b)
        assert x.l>0 or x.h<0
        v=((self.l*Q,x.l),(self.l*Q,x.h),(self.h*Q,x.l),(self.h*Q,x.h))
        return I(min(n//d for n,d in v),max(up(n,d) for n,d in v))

    def __rtruediv__(self,b):
        return I(b)/self

    def sqrt(self):
        assert self.l>=0
        return I(isqrt(Q*self.l),isqrt(Q*self.h)+1)

    def floor(self,n=PLACES):
        d=10**n
        k=self.l*d//Q
        assert k*Q<=d*self.l<=d*self.h<(k+1)*Q
        return k

    def __lt__(self,y):
        return self.h<I(y).l

    def __gt__(self,y):
        return self.l>I(y).h


def dot(a,b):
    assert len(a)==len(b)==3
    return sum(x*y for x,y in zip(a,b))


def det(A):
    a,b,c=A
    return sum((1 if j==(i+1)%3 else -1)*a[i]*b[j]*c[k]
               for i,j,k in permutations(range(3)))


def solve(A,b):
    d=det(A)
    assert d<0 or d>0
    def insert(j):
        return tuple(tuple(y if k==j else t for k,t in enumerate(row))
                     for row,y in zip(A,b))
    return tuple(det(insert(k))/d for k in range(3))


def normal(x,y):
    return (x+y,I(1),-x*y)


def side(z,x,y):
    t,u,v=z
    return x-y+(x+y)*t+u-v*x*y


def value(z,x):
    t,u,v=z
    d=1-t+v*x
    assert d>0
    return ((1+t)*x+u)/d


def norm(z):
    t,u,v=z
    return (2*t*t+u*u+v*v).sqrt()


def center(entries):
    assert len(entries)==4
    x,y,s=zip(*entries)
    assert all(v in (1,-1) for v in s) and s==tuple(s[0]*(-1)**i for i in range(4))
    assert all(t[0]<t[1]<t[2]<t[3] for t in (x,y))
    B=(x[1]-x[0])*(x[3]-x[2])/((x[2]-x[0])*(x[3]-x[1]))
    a,b=y[1]-y[0],y[3]-y[2]
    c=(y[2]-y[0])*(y[3]-y[1])*B
    assert 0<B<1 and c>0
    e=s[0]*(a*b-c)/(a+b+((a-b)*(a-b)+4*c).sqrt())
    assert e>0
    w=tuple(v+p*e for v,p in zip(y,s))
    assert w[0]<w[1]<w[2]<w[3]
    A=tuple(normal(x[j],w[j]) for j in range(3))
    z=solve(A,tuple(w[j]-x[j] for j in range(3)))
    assert 2*norm(z)<1
    # Exact equality at all four pairs follows from (3) and injectivity.
    # Also check that no computed enclosure contradicts that identity.
    for t,v in zip(x,w):
        u=value(z,t)-v
        assert u.l<=0<=u.h
    return z,e
