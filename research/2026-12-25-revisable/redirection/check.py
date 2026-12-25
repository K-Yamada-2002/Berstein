"""Exact checks for the one-digit substitution near 41/10."""
from fractions import Fraction as F
from itertools import product
from math import isqrt
from functools import lru_cache
from dataclasses import dataclass

def I(x):
    return x if isinstance(x, Range) else Range(F(x), F(x))


@dataclass(frozen=True)
class Range:
    lo: F
    hi: F

    def __post_init__(self):
        assert self.lo <= self.hi

    def __neg__(self):
        return Range(-self.hi, -self.lo)

    def __add__(self, z):
        z = I(z)
        return Range(self.lo + z.lo, self.hi + z.hi)

    __radd__ = __add__

    def __sub__(self, z):
        return self + (-I(z))

    def __rsub__(self, z):
        return I(z) - self

    def __mul__(self, z):
        z = I(z)
        a = [x*y for x in (self.lo, self.hi) for y in (z.lo, z.hi)]
        return Range(min(a), max(a))

    __rmul__ = __mul__

    def inv(self):
        assert self.lo > 0
        return Range(F(1)/self.hi, F(1)/self.lo)

    def __truediv__(self, z):
        return self * I(z).inv()

    def __rtruediv__(self, z):
        return self.inv() * z

    def sq(self):
        assert self.lo > 0
        return self * self

    def inside(self, a, b):
        return F(a) < self.lo and self.hi < F(b)


def sqrt(n):
    q = 10**18
    k = isqrt(n*q*q)
    return Range(F(k,q), F(k+1,q))


def matrix(w):
    a,b,c,d = 1,0,0,1
    for e in map(int,w):
        a,b,c,d = b,a+e*b,d,c+e*d
    return (a,b,c,d)


def cf(w,z):
    a,b,c,d = matrix(w)
    def at(x):
        return (a*x+b)/(c*x+d)
    u,v = at(z.lo), at(z.hi)
    return Range(min(u,v), max(u,v))


s = sqrt(5)
alpha = (s-1)/2
rho = (3-s)/2
J = Range(F(5,19), F(19,24))


def T(z):
    def at(r,x):
        return r*(r-1-2*x)/(r+1+2*x)
    return Range(at(s.lo,z.hi),at(s.hi,z.lo))


@lru_cache(None)
def box(w):
    return T(cf(w,J))


def valid(w):
    # necessary conditions on a prefix with an infinite string of 1s to its left
    for i,u in enumerate(w):
        if u != '3':
            continue
        j = i
        while j>0 and w[j-1]=='1':
            j -= 1
        k = i+1
        while k<len(w) and w[k]=='1':
            k += 1
        l = i-j if j else len(w)+1
        r = k-i-1
        if k==len(w) and r<l:
            continue
        if min(l,r)%2:
            return False
    return True


lam = Range(F('.576'),F('.5763'))
slope = F('.3973')


def empty(cond):
    n,depth = 0,0
    def visit(x,y):
        nonlocal n,depth
        n += 1
        depth = max(depth,len(x),len(y))
        a,b = box(x),box(y)
        z = a+lam*(b-slope)+F('.576')*slope
        if z.hi < F('.082883') or z.lo > F('.082923'):
            return
        assert max(len(x),len(y))<7, (x,y)
        left = (a.hi-a.lo)>lam.hi*(b.hi-b.lo)
        for d in '123':
            if left and cond(x+d):
                visit(x+d,y)
            if not left and cond(y+d):
                visit(x,y+d)
    visit('','')
    return n,depth


X,Y = '12221','22112'
p,q = '1222221212','121112212112'
w,v = '132322','232121223'


def period(u):
    a,b,c,d = matrix(u)
    assert b*c-a*d==1 and a+d==36
    assert (d-a)**2+4*b*c==100*13
    return (10*sqrt(13)+a-d)/(2*c)


def matrices(prefix,u,word):
    # joint positive scale suppressed
    h = 3
    a = matrix(prefix+u*(2*h)+word)
    b = matrix(prefix+u*(2*h-2)+word)
    t = Range(0, F(1,1297))
    return [I(i)-t*j for i,j in zip(a,b)]


def data(prefix,u,word):
    _,_,c,d = matrices(prefix,u,word)
    e = c*alpha+d
    _,_,c0,d0 = matrices(prefix,u,'')
    x = cf(word,alpha)
    z = period(u)
    return e, (x-z)/((c0*x+d0)*(c0*z+d0))


def verify():
    assert __debug__, 'run without -O'
    assert cf('3',J).lo>=J.lo and cf('1',J).hi<=J.hi
    assert T(J).inside('-.17','.43')
    assert T(cf('2',J)).lo>F('.18')
    assert F('.43')*rho.hi < F('.18')
    assert rho.hi**19 < F(1,10**7)
    assert 3+2*cf('1',J).lo>F('4.11')
    assert empty(valid)==(92,7)
    assert empty(lambda z:'131' not in z)==(68,5)
    print('outer exclusion 92/7, 68/5')
    assert matrix(X)==(12,17,17,24)
    assert matrix(Y)==(5,13,12,31)
    assert len(p)%2==len(q)%2==0
    l,dx = data('12',X,p)
    m,dy = data('21',Y,q)
    ratio = (l/m).sq()
    offset = l.sq()*(dx+dy)
    assert l.lo>10**6
    assert ratio.inside('.576125','.576128')
    assert offset.inside('780092','780095')
    print('ratios and signed displacements OK')
    f = T(cf(w+'1'*24,J))
    g = T(cf(v+'1'*24,J))
    z = -(f+ratio*g)/rho-slope*(ratio-F('.576'))
    assert z.inside('.082901','.082903')
    for u in (w,v):
        a='1'*18+u+'1'*18
        for i,d in enumerate(a):
            if d=='3':
                h = 3+cf(a[:i][::-1],J)+cf(a[i+1:],J)
                assert h.hi < F('4.055')
    print('all redirected heights OK')
    mass = sum(F(1,sum(matrix(u)[2:])) for u in product('12',repeat=5))
    assert mass>F('1.026')
    print('binary mass bound OK')


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('run without -O')
    verify()
