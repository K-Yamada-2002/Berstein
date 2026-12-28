"""Arithmetic as in ../2026-12-28-projective/annuli.py, for sqrt(13) and sqrt(5)."""
from fractions import Fraction as F


class Q:
    """a+b sqrt(13)."""
    radicand = 13
    __slots__ = ("a","b")

    def __init__(self,a,b=0):
        if isinstance(a,Q):
            assert self.radicand==a.radicand
            self.a,self.b = a.a,a.b
        else:
            self.a,self.b = F(a),F(b)

    def __neg__(self):
        return type(self)(-self.a,-self.b)

    def __add__(self,r):
        r=type(self)(r)
        return type(self)(self.a+r.a,self.b+r.b)

    __radd__=__add__

    def __sub__(self,r):
        return self+(-r)

    def __rsub__(self,r):
        return -self+r

    def __mul__(self,r):
        r=type(self)(r)
        return type(self)(self.a*r.a+self.radicand*self.b*r.b,self.a*r.b+self.b*r.a)

    __rmul__=__mul__

    def __truediv__(self,r):
        r=type(self)(r)
        q=r.a*r.a-self.radicand*r.b*r.b
        return self*type(self)(r.a/q,-r.b/q)

    def __rtruediv__(self,r):
        return type(self)(r)/self

    def __eq__(self,r):
        r=type(self)(r)
        return self.a==r.a and self.b==r.b

    def __gt__(self,r):
        t=self-r
        a,b=t.a,t.b
        if b==0:
            return a>0
        if b>0:
            return a>=0 or self.radicand*b*b>a*a
        return a>0 and a*a>self.radicand*b*b

    def __lt__(self,r):
        return type(self)(r)>self


class Golden(Q):
    radicand = 5
