"""Farey exclusion for one-sided Perron bounds. Only standard-library rational arithmetic."""
from dataclasses import dataclass
from fractions import Fraction as F
from functools import lru_cache
from math import isqrt
import json


@dataclass(frozen=True)
class I:
    lo: F
    hi: F

    def __post_init__(self):
        assert self.lo <= self.hi and type(self.lo) == type(self.hi) == F

    def __add__(self, t):
        t = iv(t)
        return I(self.lo+t.lo, self.hi+t.hi)
    __radd__ = __add__

    def __neg__(self):
        return I(-self.hi, -self.lo)

    def __sub__(self, t):
        return self + (-iv(t))

    def __rsub__(self, t):
        return iv(t) + (-self)

    def __mul__(self, t):
        t = iv(t)
        z = [a*b for a in (self.lo, self.hi) for b in (t.lo, t.hi)]
        return I(min(z), max(z))
    __rmul__ = __mul__

    def __truediv__(self, t):
        t = iv(t)
        assert t.lo > 0
        return self*I(1/t.hi, 1/t.lo)


def iv(t):
    return t if isinstance(t, I) else I(F(t), F(t))


Q = 10**18
A = isqrt(2*Q*Q)
xi = I(F(A-Q, Q), F(A+1-Q, Q))
d = (2+xi)*(2+xi)/((1+xi*xi)*(1+xi*xi))


class Test:
    def __init__(self, cap, eps, l, h):
        self.r = xi + I(-F(eps), F(eps))
        self.cap = F(cap)
        self.lam = I(F(l),F(h))
        self.visits = 0
        self.deep = 0
        self.big = 0
        self.scale = d*(1+self.r*xi)*(1+self.r*xi)/self.cap

    @lru_cache(None)
    def cut(self, p, q):
        r = self.r
        c = d*(1+r*xi)*(p-q*xi)/(q+p*r)
        a = self.scale/((q+p*r)*(q+p*r))
        self.big = max(self.big, q)
        return (c-a).hi, (c+a).lo

    def node(self, a, b, c, e, low=None, high=None):
        assert b*c-a*e == 1
        l = self.cut(a,b)[1]
        h = self.cut(c,e)[0]
        return (a,b,c,e,l if low is None else max(low,l),
                h if high is None else min(high,h))

    def split(self, x):
        a,b,c,e,l,h = x
        return self.node(a,b,a+c,b+e,l,h), self.node(a+c,b+e,c,e,l,h)

    def prove(self, x, y, n=0):
        self.visits += 1
        self.deep = max(n, self.deep)
        if x[4] > x[5] or y[4] > y[5]:
            return
        z = I(x[4],x[5]) + self.lam*I(y[4],y[5])
        if z.hi < self.query.lo or z.lo > self.query.hi:
            return
        if n >= 55:
            raise ValueError((x[:4], y[:4], float(z.lo), float(z.hi)))
        if x[5]-x[4] >= self.lam.hi*(y[5]-y[4]):
            for a in self.split(x):
                self.prove(a,y,n+1)
        else:
            for a in self.split(y):
                self.prove(x,a,n+1)

    def verify(self, u, v, alt=False):
        self.query = I(F(u), F(v))
        p = self.node(0,1,1,1)
        if alt:
            low, high = self.split(p)
            left, mid = self.split(low)
            for other in (high, left):
                self.prove(other,p)
                self.prove(mid,other)
        else:
            self.prove(p,p)
        out = dict(nodes=self.visits, depth=self.deep, denominator=self.big)
        if not alt:
            j = self.query - 2*iv(1)/(2*(1+xi))
            width = 2*((2+xi)-(2+xi)*(2+xi)/self.cap) + j
            # In E coordinates min(right_x, t-left_y) = t-left_y
            # for the nominal parameters, and max(left_x,t-right_y) = left_x.
            assert j.hi < (-(2+xi)+(2+xi)*(2+xi)/self.cap
                           + (2+xi)/(1+xi) - ((2+xi)/(1+xi))*((2+xi)/(1+xi))/self.cap).lo
            out['overlap_lower'] = str(width.lo*10**6//1) + '/1000000'
        return out


def run():
    if not __debug__:
        raise RuntimeError('assertions required')
    ans = {}
    for cap, eps, l, h, a, b, alt in [
        ('4.11', '1e-7', '.999995', '1.000005', '.431', '.4314', False),
        ('4.2361', '1e-9', '.9999999', '1.0000001', '.35228', '.352285', False),
        ('4.108', '1e-7', '.961', '.962', '-.002', '.002', True),
    ]:
        ans[cap] = Test(cap,eps,l,h).verify(a,b,alt)
    print(json.dumps(ans,indent=2))


if __name__ == '__main__':
    run()
