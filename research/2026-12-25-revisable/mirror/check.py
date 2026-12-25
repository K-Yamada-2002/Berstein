"""Exact finite part for the second blow-up. Only Python's standard library."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
import json


class Q:
    """a+b sqrt(5) with rational a,b."""

    def __init__(self, a=0, b=0):
        self.a, self.b = (a.a, a.b) if isinstance(a, Q) else (F(a), F(b))

    def __add__(self, y):
        y = Q(y)
        return Q(self.a+y.a, self.b+y.b)

    def __neg__(self):
        return Q(-self.a, -self.b)

    def __sub__(self, y):
        return self + (-Q(y))

    def __rsub__(self, y):
        return (-self) + y

    def __mul__(self, y):
        y = Q(y)
        return Q(self.a*y.a+5*self.b*y.b, self.a*y.b+self.b*y.a)

    def __truediv__(self, y):
        y = Q(y)
        d = y.a*y.a-5*y.b*y.b
        return self * Q(y.a/d, -y.b/d)

    def __rtruediv__(self, y):
        return Q(y)/self

    def __eq__(self, y):
        z = self-Q(y)
        return z.a == z.b == 0

    def __lt__(self, y):
        z = Q(y)-self
        if z.b == 0:
            return z.a > 0
        if z.b > 0:
            return z.a >= 0 or z.a*z.a < 5*z.b*z.b
        return z.a > 0 and z.a*z.a > 5*z.b*z.b

    def __gt__(self, y):
        return Q(y) < self

    def __pow__(self, n):
        if n < 0:
            return (1/self)**(-n)
        v = Q(1)
        for _ in range(n):
            v *= self
        return v

    def pair(self):
        return [str(self.a), str(self.b)]

    def norm(self):
        return self.a*self.a-5*self.b*self.b

    __radd__ = __add__
    __rmul__ = __mul__


s = Q(0, 1)
alpha = (s-1)/2
r = alpha*alpha
phi = 1+alpha
J = Q(F(5, 19)), Q(F(19, 24))


def T(z):
    return s*(alpha-z)/(phi+z)


@lru_cache(None)
def mat(w):
    if not w:
        return 1, 0, 0, 1
    a, b, c, d = mat(w[:-1])
    k = int(w[-1])
    return b, a+b*k, d, c+d*k


def cf(w, x=alpha):
    a, b, c, d = mat(w)
    return (a*x+b)/(c*x+d)


def speed(w):
    a, b, c, d = mat(w)
    return (-1)**len(w)*((1+alpha*alpha)/(c*alpha+d+alpha*(a*alpha+b)))**2


def bend(w):
    a, b, c, d = mat(w)
    u = (alpha*a+c)/(alpha*b+d)
    return (alpha-u)/((1+alpha*u)*(1+alpha*alpha))


p = (-r)**3
D = F(5, 2)-s
C = -r*D
g = 5*r/(1+phi*(2+alpha))**2
b0 = 1/s-phi/(1+phi*(2+alpha))
u = b0+p*g/(s+p*C)
v = -r*b0+p*g/(s+p*D)
lam = ((s+p*C)/(s+p*D))**2
target = r*r*D*(1-lam*r)
R = 3+cf('11112')+cf('11121')
pairs = [
    ('1121', '1112'),
    ('111211112112', '112112111121'),
    ('111211112121', '112112111112'),
    ('1112113112', '1121131121'),
    ('111212111121', '112111112112'),
    ('111212111112', '112111112121'),
    ('111212211112', '112111122121'),
    ('111211122112', '112112211121'),
    ('111211122121', '112112211112'),
    ('111211132112', '112112311121'),
    ('111211132121', '112112311112'),
    ('111212211121', '112111122112'),
    ('111212311121', '112111132112'),
    ('111212311112', '112111132121'),
    ('1112113121', '1121131112'),
    ('1112131121', '1121113112'),
    ('1112131112', '1121113121'),
]


@lru_cache(None)
def bounds(w):
    return sorted(T(cf(w, x)) for x in J)


def protected(w):
    pad = '1'*6
    good = True
    for i, d in enumerate(w):
        if d != '3':
            continue
        a = [cf(w[:i][::-1]+pad, x) for x in J]
        b = [cf(w[i+1:]+pad, x) for x in J]
        if 3+min(a)+min(b) > R+F(1, 100):
            good = False
        else:
            assert 3+max(a)+max(b) < R-F(1, 100)
    return good


def exhaust():
    visits = excluded = 0
    found = set()
    delta = Q(1)
    stack = [('', '')]
    while stack:
        x, y = stack.pop()
        visits += 1
        a, b = bounds(x)
        c, d = bounds(y)
        gap = max(a+lam*c-target, target-(b+lam*d))
        if gap > 0:
            delta = min(delta, gap)
            excluded += 1
            continue
        leaf = [(w, z) for w, z in pairs if x.startswith(w) and y.startswith(z)]
        if leaf:
            assert len(leaf) == 1
            found.add(leaf[0])
            continue
        assert max(len(x), len(y)) < 25
        for h in '123':
            stack.append((x+h, y) if b-a > lam*(d-c) else (x, y+h))
    assert found == set(pairs)
    assert delta > F(1, 10**9)
    return dict(nodes=visits, excluded=excluded, gap=delta.pair())


def verify():
    assert s*s == 5 and r == (3-s)/2
    assert target == Q(F(-244800, 961), F(109488, 961))
    assert lam == Q(F(7107, 1922), F(-2303, 1922))
    assert F('.02352') < target < F('.02354')
    assert 1 < lam < F('1.019')
    assert F('-.1612') < T(J[1]) < T(J[0]) < F('.422')
    assert bounds('2')[0] > F('.1912') and bounds('3')[0] > F('.1912')
    assert F('.1912')/(1+F('.145')*F('.1912')) - (
        F('1.019')*F('.1612')/(1-F('.145')*F('.1612'))) > F('.016')
    for (a, b), (c, d) in combinations(pairs, 2):
        assert not ((a.startswith(c) or c.startswith(a)) and
                    (b.startswith(d) or d.startswith(b)))
    result = exhaust()
    entries = []
    classes = []
    for i, (w, z) in enumerate(pairs, 1):
        X, Y = T(cf(w)), T(cf(z))
        assert X+lam*Y == target
        for name in (w, z):
            k = bend(name)
            assert F('-.145') < k < F('.145')
            for x in (*J, alpha):
                assert T(cf(name, x)) == T(cf(name))+speed(name)*T(x)/(1+k*T(x))
        l, h = sorted([speed(w), lam*speed(z)])
        assert l > F('0.00000025') and h == lam*l
        safe = protected(w) and protected(z)
        assert safe == (i <= 14)
        if not safe:
            continue
        shift = -u*X**2-lam*v*Y**2
        if (shift, l) not in classes:
            classes.append((shift, l))
        group = classes.index((shift, l))+1
        entries.append(dict(i=i, group=group, scale=l.pair(), offset=shift.pair()))
    assert len(classes) == 11
    for (x, h), (y, k) in combinations(classes, 2):
        assert x != y and h != k and (h/k).norm() != 1
    return dict(**result, full=len(pairs), safe=len(entries),
                distinct=len(classes), entries=entries)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit("run without -O")
    print(json.dumps(verify(), indent=2))
