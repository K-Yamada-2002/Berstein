"""Rational restrictions on the simultaneous active prefixes of one fiber."""
from functools import lru_cache
from math import gcd

from bounds import T
from cover import cut, forms, height, lc, orient, point

# H/N bounds the diagonal parameter. L/B and U/B bound Q/(P+Q).
H, N = 5_000_001, 10**7
L, U, B = 18_000, 500_001, 10**6
IDENTITY = ((1,0,0,0), (0,1,0,0), (0,0,1,0), (0,0,0,1))


def neg(x):
    return tuple(-t for t in x)


def multiply(a, b):
    rows = [[sum(t[i]*r[i] for i in range(4)) for r in zip(*b)] for t in a]
    d = gcd(*(x for row in rows for x in row))
    return tuple(tuple(x//d for x in row) for row in rows)


def clip(poly, *planes):
    for f in planes:
        poly = cut(poly,f)[0]
        if not poly:
            break
    return poly


def base(i,j):
    pieces = []
    s = T.unit
    for k,q in enumerate((L,U)):
        p = B-q
        r = p*T.rho[j]+q*T.rho[i]
        for l,g in enumerate((-r,r)):
            for h,z in enumerate((-H,H)):
                mask = (1 << k) | (4 << l) | (16 << h)
                ray = (p*s*N*N, q*s*N*N, g*N*N, B*s*z*N+g*z*z)
                pieces.append(point(ray,mask))
    return pieces


@lru_cache(None)
def holes(i,j,e,k):
    live = T.rows[T.address(i,j,e,k)]
    return list(zip([0]+[b for a,b in live], [a for a,b in live]+[T.grid]))


def dot(v,f):
    return sum(x*y for x,y in zip(v[:4],f))


def failing(poly, config):
    """Retain a cover of strictly admissible points outside the closed mask."""
    i,j,e,(a,b,g,z) = config
    den = lc(1,a,1,b)

    def angle(q):
        return lc(T.unit,b,-q,den)

    radius = lc(T.rho[j],a,T.rho[i],b)
    t = clip(poly, lc(B,b,-L,den), lc(U,den,-B,b),
             height(den,g,z,-H,N), neg(height(den,g,z,H,N)),
             lc(1,radius,T.unit,g), lc(1,radius,-T.unit,g))
    if not t:
        return

    # Evaluate the angle range exactly on the retained vertices.
    assert all(dot(m,den)>0 for m in t)
    bins = [(dot(m,b)*T.unit)//dot(m,den) for m in t]
    lo,hi = min(bins),max(bins)
    if hi < T.cuts[0]:
        yield t
        return
    if lo < T.cuts[0]:
        u = clip(t,neg(angle(T.cuts[0])))
        if u:
            yield u

    # Extend the last mask up to U/B. At a canonical point with Q<=P
    # and no entrance, the only use past 1/2 is a small generic perturbation.
    for k in range(T.width):
        if T.cuts[k]>hi or (k+1<T.width and T.cuts[k+1]<lo):
            continue
        u = clip(t,angle(T.cuts[k]))
        if k+1<T.width and u:
            u = clip(u,neg(angle(T.cuts[k+1])))
        if not u:
            continue
        for a0,b0 in holes(i,j,e,k):
            v = u
            if a0>0:
                v = clip(v,height(den,g,z,a0-18,36))
            if b0<36 and v:
                v = clip(v,neg(height(den,g,z,b0-18,36)))
            if v:
                yield v


@lru_cache(None)
def digit_transform(i,e,d):
    a = T.branch(i,str(d))[0]
    return forms(a,orient((1,0,0,1),(-1)**e,(-1)**(1-e)),-1)


@lru_cache(30000)
def branches(config):
    i,j,e,m = config
    children = []
    for d,k in enumerate(T.edges[i],1):
        if k<0:
            continue
        u = multiply(digit_transform(i,e,d),m)
        a,b,g,z = u
        v = (b,a,g if e else neg(g),z if e else neg(z))
        children.append((d,(k,j,1-e,u),(j,k,1-e,v)))
    return children


def possibilities(poly, config):
    """Enumerate each nonempty subset of digits, with a choice of order per digit."""
    children = branches(config)

    def augment(p, offset, chosen):
        for loc in range(offset,len(children)):
            d,left,right = children[loc]
            for x in (left,right):
                for u in failing(p,x):
                    more = chosen+[(d,x)]
                    yield u,more
                    yield from augment(u,loc+1,more)
    yield from augment(poly,0,[])
