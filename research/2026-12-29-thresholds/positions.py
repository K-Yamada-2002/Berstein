"""Potentially high nine-edge paths and occurrence-free one-sided extensions."""
from collections import defaultdict
from functools import lru_cache
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/"2026-12-29-conditional-heights"))
from exits import ADJ, Graph, Ordinary, MASKS, eight, bounds, extremal, F, json

FREE = Ordinary(False)
TARGET = F("4.31")
BASE = F("4.30")
LOW = (("11233313","2313"),("12112113331","3231"))
HIGH = (LOW[0],("121121132131123","1323"))


def allowed(p,q):
    """p <= q, with literal checks of infinite arms for all ties."""
    a,b = bounds(*p)
    c,d = bounds(*q)
    if b<c:
        return True
    if d<a:
        return False
    assert eight.same(p,q)
    return True


def exact(arms):
    a = F(3),F(0)
    for v in arms:
        a = eight.G.q.add(a,eight.G.q.exact10(tuple(tuple(map(int,w)) for w in v)))
    return list(map(str,a))


def position(a,b):
    h = bounds(a,b)
    return dict(arms=(a,b),value=eight.interval(*h))


@lru_cache(None)
def triggers():
    # Inward and outward choices are independent once the middle edge
    # has been fixed. Start from every 3, first pruning the inward side.
    table = {}
    tests = [0,0,0]
    for v,row in enumerate(ADJ):
        j = row[2]
        if j<0:
            continue
        tests[0] += 1
        if bounds(FREE.tail(~v,""),FREE.tail(j,""))[1]<BASE:
            continue
        for u,x in FREE.paths(~v,3):
            tests[1] += 1
            a = FREE.tail(u,x)
            if bounds(a,FREE.tail(j,""))[1]<BASE:
                continue
            for m,y in FREE.paths(j,5):
                tests[2] += 1
                b = FREE.tail(m,y)
                if bounds(a,b)[1]<BASE:
                    continue
                assert bounds(a,b)[0]>BASE
                key = ~u,x[::-1]+"3"+y
                assert key not in table
                table[key] = m,a,b
    assert len(table)==149
    return dict(sorted(table.items())),tests


def step(i,w):
    for d in w:
        i = ADJ[i][int(d)-1]
        assert i>=0
    return i


def occurrences():
    table,tests = triggers()
    large = Graph(0,set(table))
    assert large.live==large.core() and len(large.live)==78
    pool = defaultdict(list)
    for i in sorted(large.live):
        pool[large.nodes[i][0]].append(i)
    out = {}
    for (i,w),(j,x,y) in table.items():
        assert len(w)==9 and w[3]=="3" and step(i,w)==j
        # Only use actual bi-infinite pasts, then check the join.
        # One verified way to lift a path suffices for each witness.
        relation = set()
        for u in pool[i]:
            v,events = large.run(u,w,True)
            if events==[8] and v in large.live:
                assert large.nodes[v][0]==j
                relation.add((u,v))
        assert relation and len({b for a,b in relation})==1
        out[i,w] = sorted(relation)
    return large,out


def endpoint(g,arms):
    # Long bridge with loops in the live component, in both directions.
    # Its sole occurrence is the specified centered 3, even for T_4.30.
    (x,p),(y,r) = arms
    left = (x+p*10)[::-1]
    w = left+"3"+y+r*10
    for s in sorted(g.live):
        if g.run(s,p[::-1])[0]!=s:
            continue
        t,hits = g.run(s,w,True)
        if t not in g.live or g.run(t,r)[0]!=t or hits!=[len(left)+5]:
            continue
        c = len(left)-3
        i = g.nodes[g.run(s,w[:c])[0]][0]
        return dict(pair=(i,w[c:c+9]),loops=(s,t),word=w,mark=len(left))
    raise AssertionError(arms)


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    table,checks = triggers()
    g,links = occurrences()
    print(len(table),checks,sum(map(len,links.values())))
    for point in (LOW,HIGH):
        print(exact(point),eight.interval(*bounds(*point))[0][:24])
        for arms in (point,point[::-1]):
            print(endpoint(g,arms)["pair"])
