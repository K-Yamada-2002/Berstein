"""Coefficient-by-coefficient checks of the normalized bilinear equations."""
from collections import Counter
from fractions import Fraction as F


class Poly(dict):
    """Sparse polynomials with sorted strings as monomials."""
    def __init__(self, arg):
        if isinstance(arg, str):
            arg = {arg: 1}
        if isinstance(arg, (int, F)):
            arg = {"": arg}
        super().__init__((k, v) for k, v in arg.items() if v)

    def __add__(self, other):
        out = Counter(self)
        out.update(Poly(other))
        return Poly(out)

    def __neg__(self):
        return Poly({k: -v for k, v in self.items()})

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return -self + other

    def __mul__(self, other):
        out = Counter()
        for k, x in self.items():
            for j, y in Poly(other).items():
                out["".join(sorted(k+j))] += x*y
        return Poly(out)

    __radd__ = __add__
    __rmul__ = __mul__


half = F(1, 2)


def physical():
    # Real physical height t with two shape changes a,b and weight w.
    x,y,a,b,w,t = map(Poly, "xyabwt")
    original = ((1-w)*(1+a)*x*(1+b*y) + w*(1+b)*y*(1+a*x)
                - t*(1+a*x)*(1+b*y))
    n = 1+(1-t)*(a+b+a*b)
    aa = (1-w)*(1+a)*b + w*(1+b)*a - t*a*b
    pp = w*(1+b)-t*b+half*aa
    assert original == (n-pp)*x + pp*y + aa*(x*y-half*(x+y))-t
    assert aa*(1+half*(a+b)) == (n-pp)*b + pp*a + t*a*b
    assert n == (1+a)*(1+b)-t*(a+b+a*b)


def normalized():
    p,k,x,y = map(Poly, "pkxy")

    def H(x, y, p=p, k=k):
        return (1-p)*x+p*y+k*(x*y-half*(x+y))

    assert H(0,0) == Poly(0) and H(1,1) == Poly(1)
    assert H(y,x,1-p,k) == H(x,y)
    assert H(1-x,1-y,p,-k) == 1-H(x,y)
    assert H(x,x) == x-k*x*(1-x)


def child():
    # At local coordinate u, X(u) = x + w*G_d(u), similarly for Y(v).
    x,y,w,r,d,e,p,k,z,u,v = map(Poly, "xywrdepkzuv")
    dx, dy = 1+d*u, 1+e*v
    X, Y = x*dx + w*(1+d)*u, y*dy + r*(1+e)*v
    original = ((1-p)*X*dy+p*Y*dx+k*(X*Y-half*(X*dy+Y*dx))-z*dx*dy)

    def H(x,y):
        return (1-p)*x+p*y+k*(x*y-half*(x+y))

    a, b = H(x,y), H(x+w,y+r)
    delta, prod = b-a, (1+d)*(1+e)
    U = w*(1+d)*(1-p+k*(y-half))
    V = r*(1+e)*(p+k*(x-half))
    mixed = U*e+V*d+k*w*r*prod
    A = mixed + (a-z)*d*e
    B, C = U+d*(a-z), V+e*(a-z)
    assert original == A*u*v+B*u+C*v+(a-z)
    norm = prod*(b-z)-(a-z)
    assert A+B+C == norm
    assert norm == delta*prod-(prod-1)*(z-a)
    # t' = (z-a)/norm. The ratio coordinate p'=(C+A/2)/norm
    # and the mixed coefficient k'=A/norm are affine functions of t'.
    for c0, slope, new in ((V+half*mixed, e*(1+half*d), C+half*A),
                           (mixed, d*e, A)):
        assert new == c0-slope*(z-a)
        assert (new*prod*delta ==
                c0*norm+(c0*(prod-1)-slope*prod*delta)*(z-a))
    assert ((z-a)*(norm+(prod-1)*(z-a)) == delta*prod*(z-a))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    physical()
    normalized()
    child()
    print("Polynomial identities verified over Q")
