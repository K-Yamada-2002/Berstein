"""Input audit. Direct suffixes, interval iteration and quadratic inequalities.

The geometric dynamic program and the physical covers have separate checks
in C++. This script does not claim a second implementation of those checks.
"""
from fractions import Fraction as F
from itertools import product
from functools import lru_cache
import json
from geometry import (BANS, Chart, U, Z, description, entries, paths, state)


def words(n):
    return map("".join,product("123",repeat=n))


def extrema(g):
    # Propagate two rational boxes per vertex, independently of the
    # alternating greedy expansion and its period.
    q = 1<<192
    lo = hi = [(0,q)]*g.n
    for _ in range(100):
        l,h = [],[]
        for row in g.edges:
            data = [(i,j) for i,j in enumerate(row,1) if j>=0]
            def component(tails,op):
                return (op(q*q//(i*q+tails[j][1]) for i,j in data),
                        op(-(-q*q//(i*q+tails[j][0])) for i,j in data))
            l.append(component(hi,min))
            h.append(component(lo,max))
        lo,hi = l,h
    for (x,y),(p,z),(m,n,r,s) in zip(lo,hi,g.ends):
        assert m*q<=x*U<=y*U<=n*q<r*q<=p*U<=z*U<=s*q
    return [(tuple(F(t,q) for t in a),tuple(F(t,q) for t in b))
            for a,b in zip(lo,hi)]


def check_quadratic(f,a,b):
    # f is a polynomial of degree <=2.  Check both endpoints and
    # its stationary point when the latter might be the minimum.
    p = f(F(0))
    c = (f(F(1))+f(F(-1)))/2-p
    d = f(F(1))-c-p
    assert f(a)>=0 and f(b)>=0
    if c>0 and a < -d/(2*c) < b:
        assert 4*c*p >= d*d


def transform(g,ext,i,w,j,len0):
    _,_,w0,w1,al,ah,bl,bh,t0,t1 = description(g,i,w,j,len0)
    p,q,r,s = 1,0,0,1
    for k in reversed(w):
        v = int(k)
        p,q,r,s = r,s,p+v*r,q+v*s
    assert abs(p*s-q*r)==1
    l,h = (F(v,U) for v in g.shapes[i])
    o = (l+h)/2
    target = F(sum(g.shapes[j]),2*U)
    if not w:
        assert i==j and (w0,w1,al,ah,bl,bh,t0,t1)==(Z,Z,0,0,Z,Z,0,0)
        return
    # For a shape u the length of the image is
    # (Y-X)/((r X+s+u(p X+q))(r Y+s+u(p Y+q))).
    # Enlarge the numerator hull and shrink the denominator hull or vice versa.
    for z in (0,1):
        a,b = ext[i][0][z],ext[i][1][1-z]
        x,y = ext[j][0][1-z],ext[j][1][z]
        def score(u):
            def v(t):
                return r*t+s+u*(p*t+q)
            left = (y-x)*(1+u*a)*(1+u*b)*Z
            right = (b-a)*v(x)*v(y)
            return w1*right-left if z else left-w0*right
        check_quadratic(score,l,h)
    # Independent positions using anchored differences of fractions.
    for a,b in product(*ext[i]):
        def P(x,u=o):
            return x/(1+u*x)
        for e,(small,big) in enumerate(((al,ah),(bl,bh))):
            for t in ext[j][e]:
                x = F(p*t+q,r*t+s)
                z = Z*(P(x)-P(a))/(P(b)-P(a))
                # Interval uncertainties can cross a shared exact endpoint.
                assert small<=max(0,min(Z,z))<=big
    newshape = (r+p*o)/(s+q*o)
    for x,y in product(*ext[j]):
        v = (1+newshape*y)*(1+target*x)/((1+newshape*x)*(1+target*y))
        assert t0<=Z*(v-1)<=t1


@lru_cache(None)
def range_cf(w):
    l,h = F(5,19),F(19,24)
    for k in reversed(w):
        d=int(k)
        l,h=1/(d+h),1/(d+l)
    return l,h


def audit(name, menu=None):
    if menu is None:
        menu = entries(name)
    bans = BANS[name]
    assert set(bans)=={b[::-1] for b in bans}
    assert all(3<=len(b)<=4 and "3" in b for b in bans)
    g = Chart(bans,48,160,'2.5',2)
    ext = extrema(g)
    count = 0
    for i,row in enumerate(g.edges):
        l,h = g.shapes[i]
        for d,j in enumerate(row,1):
            if j>=0:
                a,b = g.shapes[j]
                assert a*(d*U+h)<=U*U<=b*(d*U+l)
        if row.count(-1)!=2:
            for w,j,ln in paths(g,i,2):
                transform(g,ext,i,w,j,ln)
                count+=1
    R = 2 if name=="five" else 3
    threshold = F("4.1" if name=="five" else "4.217")
    l,h = range_cf("")
    assert all(l<=1/(d+h)<=1/(d+l)<=h for d in (1,2,3))
    def legal(w):
        return not any(f in w for f in bans)
    bound = max(3+range_cf(x)[1]+range_cf(y)[1] for x in words(R)
                for y in words(R) if legal(x[::-1]+"3"+y))
    assert 2+2*h<bound<threshold-F(1,10**10)
    # Product with literal newly completed forbidden words.
    depth = max(map(len,bans))-1
    queue,margins = [],[]
    for pair in menu:
        a,b = pair.split("/")
        assert min(len(a),len(b))>=2
        for x,y in ((a,b),(b,a)):
            i=state(g,y)
            z=("3"+y)[-R:]
            assert len(z)==R and legal(z)
            queue.append((i,y[-depth:]))
            # Every inside-stem 3 is checked, including windows which
            # could straddle the mark. Append R allowed digits exactly.
            futures=[(i,"")]
            for _ in range(R):
                futures=[(k,w+str(d)) for j,w in futures
                         for d,k in enumerate(g.edges[j],1) if k>=0]
            assert futures
            for j,d in enumerate(y):
                if d!="3":
                    continue
                inn = y[:j][::-1]+"3"+x
                outward = y[j+1:]
                found = False
                for _,v in futures:
                    tail = outward+v
                    if legal(inn[:R][::-1]+"3"+tail[:R]):
                        continue
                    if 3+range_cf(inn)[1]+range_cf(tail)[1] <= bound:
                        continue
                    # Compare the rival with the same tails. After clearing
                    # the shared denominator the sign is b-c+d*(s-t).
                    p,q,r,s=1,0,0,1
                    for k in reversed(y[:j]):
                        v0=int(k)
                        p,q,r,s=r,s,p+r*v0,q+s*v0
                    gap = F(q-r,s)+range_cf(x)[0]-range_cf(tail)[1]
                    assert gap>0,(name,pair,j,v,gap)
                    found=True
                    margins.append(gap)
                if found:
                    assert inn.endswith(x)
    queue=list(dict.fromkeys(queue))
    edges=0
    for i,w in queue:
        for d,j in enumerate(g.edges[i],1):
            if j<0:
                continue
            v=w+str(d)
            assert not any(v.endswith(f) for f in bans)
            edges+=1
            step=j,v[-depth:]
            if step not in queue:
                queue.append(step)
    # Cuts are made far beyond the stems. A legal suffix no longer
    # has any internal exceptional occurrence.
    sep="2"*(depth+1)
    pads={}
    for _,w in queue:
        if not legal(w) or len(w)<depth:
            continue
        pads[w]=next(t for n in range(5) for t in words(n) if legal(w+t+sep))
    assert all(legal(x+v+sep+(y+w)[::-1]) for x,v in pads.items() for y,w in pads.items())
    for i in range(g.n):
        assert any(j==i for j,_ in queue)
    return dict(states=g.n, maps=count, suffix_states=len(queue), edges=edges,
                entries=len(menu), ceiling=str(bound), pads=pads,
                joins=len(pads)**2, exceptional_comparisons=len(margins),
                margin=str(min(margins)) if margins else None)


if __name__=="__main__":
    assert __debug__
    print(json.dumps({n:audit(n) for n in BANS},indent=2,sort_keys=True))
