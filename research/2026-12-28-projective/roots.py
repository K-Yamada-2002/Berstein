"""Map the central height into the recurrent family and bound competitors."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from hashlib import sha256
import json

from cover import HERE, Table, adj, forms, height, lc, multiply, orient, raw

BASE = F("4.377195833022159575")
TOP = F("4.52")
PERIOD = ("11131213", "12131113")
assert 4 < BASE and BASE**2 < F(36*1495,53**2)


def value(a,x):
    p,q,c,d = a
    return (p*x+q)/(c*x+d)


@lru_cache(None)
def upper(word):
    return value(raw(word), F(1,4) if len(word)%2 else F(4,5))


def connection(t, a,b):
    i,j = t.state(a),t.state(b)
    assert min(i,j)>=0
    u,v = (-1)**len(a),(-1)**len(b)
    x = multiply(raw(a),adj(t.charts[i]))
    y = orient(multiply(raw(b),adj(t.charts[j])),1,u*v)
    assert 2*x[3]>abs(x[2]) and 2*y[3]>abs(y[2])
    # Source coefficients are (1,1,0,H-3). Each output is a+bH.
    return i,j,int(u!=v),forms(x,y,u)


def intervals(t, a,b):
    s = t.unit
    d = t.grid
    i,j,sg,(p,q,g,z) = connection(t,a,b)
    total = lc(1,p,1,q)
    rad = lc(t.rho[j],p,t.rho[i],q)

    def bound(low,high,*fs):
        for r,v,_,u in fs:
            c = r+v-3*u
            if u < 0:
                high = min(high,F(-c,u))
            elif u > 0:
                low = max(low,F(-c,u))
            elif c < 0:
                return 1,0
            if low >= high:
                break
        return low,high

    lo,hi = bound(F(4),F(5),lc(1,rad,s,g),lc(1,rad,-s,g),
                  lc(s,q,-t.cuts[0],total),lc(s,p,-t.cuts[0],total))
    if lo>=hi:
        return
    for k in range(t.width):
        l,h = bound(lo,hi,lc(s,q,-t.cuts[k],total),lc(t.cuts[k+1],total,-s,q))
        if l>=h:
            continue
        row = t.address(i,j,sg,k)
        for a0,b0 in t.rows[row]:
            lower = height(total,g,z,2*a0-d,2*d)
            higher = height(total,g,z,2*b0-d,2*d)
            low,high = bound(l,h,lower,tuple(-e for e in higher))
            if low<high:
                yield low,high,row,a0,b0


def greedy(graph, start, prefix=""):
    """Largest [0;w] on a finite graph with no dead end."""
    p = frozenset([start])
    w,seen = prefix,{}
    while (p,len(w)%2) not in seen:
        seen[p,len(w)%2] = len(w)
        choices = [edge for i in p for edge in graph[i]]
        d = (max if len(w)%2 else min)(j for j,k in choices)
        p = frozenset(k for j,k in choices if j == d)
        w += str(d)
    k = seen[p,len(w)%2]
    return w[:k],w[k:]


def expand(entry, n=56):
    prefix,loop = entry
    return (prefix+loop*n)[:n]


def period_match(entry,word):
    # The first complete eventual cycle and its length-word translates.
    p,v = entry
    return all(e == word[j%len(word)] for j,e in enumerate(p+v*len(word)))


def cap(first, second):
    # Return zero for the algebraic cap. Other values are rational upper bounds.
    if any(period_match(first,a) and period_match(second,b)
           for a,b in (PERIOD,PERIOD[::-1])):
        return F(0)
    return 3+upper(expand(first))+upper(expand(second))


def inward(graph, start, word, stop):
    new = -1-len(graph)
    assert new not in graph
    for i,d in enumerate(word):
        end = new if i+1<len(word) else stop
        graph.setdefault(start,[]).append((int(d),end))
        new -= 1
        start = end


def competitors(t,a,b):
    # graph[i] follows future edges. graph[~i] follows the past.
    graph = {i:[] for i in range(-t.n,t.n)}
    for i,r in enumerate(t.edges):
        for d,j in enumerate(r,1):
            if j>=0:
                graph[i].append((d,j))
                graph[~j].append((d,~i))
    ends = [t.state(a), t.state(b)]
    assert min(ends) >= 0
    for i,x,y in ((0,a,b),(1,b,a)):
        inward(graph,~ends[i],x[::-1]+"3"+y,ends[1-i])
    assert all(graph.values())
    costs = []
    for i,r in enumerate(t.edges):
        if r[2]>=0:
            costs.append(cap(greedy(graph,~i),greedy(graph,r[2])))
    for i,x,y in ((0,a,b),(1,b,a)):
        for k,c in enumerate(x):
            if c != "3":
                continue
            f = x[k+1:]
            g = x[:k][::-1]+"3"+y
            costs.append(cap(greedy(graph,ends[i],f),greedy(graph,ends[1-i],g)))
    return max([F(4)]+costs),costs


def background():
    c0 = c1 = 0
    for p in PERIOD:
        a,b,c,d = raw(p)
        assert c == 53 and b>0 and (d-a)**2+4*b*c == 36*1495
        c0 += a-d
        c1 += 6
    assert c0 == -318 and c1 == 12
    return "6 sqrt(1495)/53"


def chain(t):
    assert t.labels[3] == "2" and t.edges[3][1] == 3
    # A second 1 in 21311 removes the only obstruction to appending 2.
    pads = []
    for i,e in enumerate(t.edges):
        pad = "2" if e[1] == 3 else "12"
        assert t.branch(i,pad)[1] == 3
        pads.append(pad)
    data = (HERE/"roots.txt").read_bytes()
    front = BASE
    margin = F(1)
    checks = Counter()
    for line in data.decode("ascii").splitlines():
        x,y,r,p,q = line.split()
        pieces = [(l,h) for l,h,k,a,b in intervals(t,x,y)
                  if (k,a,b)==(int(r),int(p),int(q))]
        (l,h), = pieces
        guard,costs = competitors(t,x,y)
        assert max(l,guard) < front < h
        margin = min(margin,front-max(l,guard),h-front)
        checks["entries"] += 1
        checks["competitors"] += len(costs)
        checks["periodic"] += costs.count(0)
        checks["equal_words"] += int(x==y)
        if front < TOP <= h:
            checks["to_target"] = checks["entries"]
        front = h
    assert front > F("4.5201182")
    return dict(entries_sha256=sha256(data).hexdigest(), background=background(),
                pads=pads, minimum=str(margin), reach=str(front), **checks)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O")
    print(json.dumps(chain(Table()),indent=2,sort_keys=True))
