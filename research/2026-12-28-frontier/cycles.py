"""Exact parameter bounds for simultaneous insertions of 2113."""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from math import isqrt


if not __debug__:
    raise SystemExit("enable assertions")


class Bound:
    def __init__(self, low, high=None):
        self.a = F(low)
        self.b = self.a if high is None else F(high)
        assert self.a <= self.b

    def __add__(self, z):
        z = box(z)
        return Bound(self.a+z.a,self.b+z.b)

    __radd__ = __add__

    def __neg__(self):
        return Bound(-self.b,-self.a)

    def __sub__(self, z):
        return self+(-box(z))

    def __rsub__(self, z):
        return box(z)+(-self)

    def __mul__(self, z):
        z = box(z)
        v = self.a*z.a, self.b*z.b, self.a*z.b, self.b*z.a
        return Bound(min(v),max(v))

    __rmul__ = __mul__

    def __truediv__(self, z):
        z = box(z)
        assert z.a*z.b > 0
        return self*Bound(1/z.b,1/z.a)

    def __pow__(self, n):
        assert self.a > 0 and n >= 0
        return Bound(self.a**n,self.b**n)


def box(z):
    return z if isinstance(z,Bound) else Bound(z)


P = "2113"
J = F(1,4),F(4,5)
E = 10**65
r = isqrt(99*E*E)
root = Bound(F(r,E),F(r+1,E))
zeta = (root-8)/5
other = (-root-8)/5
rho = (10-root)**2


@cache
def matrix(word):
    a,b,c,d = 1,0,0,1
    for k in map(int,word):
        a,b,c,d = b,a+k*b,d,c+k*d
    return a,b,c,d


assert matrix(P)==(2,7,5,18)
assert F(0)<rho.a<rho.b<F(1,300)


def val(head):
    a,b,c,d = matrix(head)
    return (a*zeta+b)/(c*zeta+d)


def normalized(head,u,x):
    """(F_head F_P^n(u) - F_head(zeta))/rho^n, x enclosing rho^n."""
    a,b,c,d = matrix(head)
    w = (u-zeta)/(u-other)
    v = c*zeta+d
    return (a*d-b*c)*(zeta-other)*w/(v*(v-x*w*(c*other+d)))


def check_cycle(left,right,heads,shells,ceiling,c,rows,omitted,active,reach,
                past,future,adj,interval,extend,N,W,D,Q):
    assert all(h and set(h)<=set("123") for h in heads)
    center = 3+val(heads[0])+val(heads[1])
    assert left < center.a <= center.b < right
    maximum = F(4)
    trace = Counter()
    start = min(n for n,L in shells)
    assert start >= 2
    # A 3 in any copy except the last has a following 2.
    assert 3+J[1]+interval("2",J)[1] < ceiling
    for head,opposite in (heads,heads[::-1]):
        for k,t in enumerate(head):
            if t != "3":
                continue
            x = interval(head[:k][::-1]+"3"+opposite+P*start,J)
            y = interval(head[k+1:]+P*start,J)
            h = 3+x[1]+y[1]
            assert h < ceiling
            maximum = max(maximum,h)
            trace["head_sites"] += 1

    def shell(n,L,sign,target):
        nonlocal maximum
        assert L and n >= start
        unit = rho**n
        t = Bound(0,unit.b)
        anchor = sign*(target-center)/unit
        assert anchor.a > 0

        @cache
        def arm(word,i):
            nonlocal maximum
            h, = [h for h in heads if word.startswith(h+P*n)]
            w = word[len(h)+len(P)*n:]
            p,q = interval(w[::-1]+P[::-1]*n,(F(0),F(1)))
            lo,hi,a,A,b,B = [F(e,Q) for e in c.box[i]]
            assert lo < p < q < hi, (word,i,n)
            assert any(all(reach[tag][0]<p and q<reach[tag][1] for tag in group)
                       for group in active[i])
            v = P+w
            before = interval(P[::-1]*(n-1),J)
            for k,d in enumerate(v):
                if d != "3":
                    continue
                x = interval(v[:k][::-1],before)
                y = interval(v[k+1:],(a,B))
                bound = 3+x[1]+y[1]
                assert bound < ceiling, (word,k,float(bound))
                maximum = max(maximum,bound)
                trace["tail_sites"] += 1
            x = interval(v[::-1],before)
            if i not in past or not (past[i][0]<x[0] and x[1]<past[i][1]):
                trace["exceptions"] += 1
                extend(i,x,past,future,adj,trace,ceiling)
            # Evaluate the two extremal future enclosures separately.
            l = normalized(h,Bound(*interval(w,(a,A))),t)
            u = normalized(h,Bound(*interval(w,(b,B))),t)
            if len(word)%2:
                l,u = u,l
            assert l.b < u.a
            return l,u,u-l,h

        # The rows start on the outer side and approach the center.
        at = anchor
        margin = F(1)
        for k0,line in enumerate(L):
            x,i,y,j,row,u,v = line.split()
            i,j,row,u,v = map(int,(i,j,row,u,v))
            assert 0<=i<34 and 0<=j<34 and set(x+y)<=set("123")
            assert row not in omitted
            assert row//W == 2*(N*i+j)+(len(x)+len(y))%2
            d = list(map(int,rows[row].split()))
            assert (u,v) in zip(d[::2],d[1::2])
            l,g,z,h = arm(x,i)
            r,b,w,k = arm(y,j)
            assert {h,k} == set(heads) and h != k
            assert c.ratio[row%W]*z.b < Q*w.a and Q*w.b < c.ratio[row%W+1]*z.a
            u,v = (D-v,D-u) if len(x)%2 else (u,v)
            low = ((D-u)*(l+r)+u*(g+b))/D
            high = ((D-v)*(l+r)+v*(g+b))/D
            if sign < 0:
                low,high = -high,-low
            assert low.b < at.a <= at.b < high.a, (k0,sign,float(low.b),float(at.a),float(high.a))
            margin = min(margin,at.a-low.b,high.a-at.b)
            at = Bound(low.b)
        margin = min(margin,(rho*anchor).a-at.b)
        assert margin > 0, (sign,float(margin))
        return dict(n=n,templates=len(L),slack_floor=int(margin*10**40))

    sides = [shell(n,L,s,t) for (n,L),s,t in zip(shells,(-1,1),(left,right))]
    trace["maximum"] = str(trace["maximum"])
    return dict(heads=heads,center_floor=int(center.a*10**44),
                center_ceil=-int(-center.b*10**44//1),
                bounds=str(maximum),sites=dict(trace),sides=sides)
