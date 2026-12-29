"""Conditional height laws on the two eight-digit paths."""
from collections import defaultdict
from functools import lru_cache
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/"2026-12-29-passive"))
from models import ADJ, MASKS, Graph, bounds, eight, extremal, F, json
from reader import FIX, old

CORES = (((8,11,13,22,27,30,31,33),"211312112"),
         ((7,18,19,20),"121311231"))
START = {i:w for s,w in CORES for i in s}
ATOM = {(i,c):(i,w+c) for i,w in START.items() for c in "123"}
OLD = {(i,t+w+p) for s,t,w,p in old.SIMPLE for i in s}
ALL = set(ATOM.values())
PEAK = (("121123","1323"),("112323","1323"))
LOW,UP = bounds(*PEAK)


class Ordinary:
    def __init__(self,fixed):
        self.g = defaultdict(list)
        for i,row in enumerate(ADJ):
            for d,j in enumerate(row,1):
                if j>=0:
                    self.g[i].append((str(d),j))
                    self.g[~j].append((str(d),~i))
        if fixed:
            n = 34
            for i,w,j in FIX:
                a = ~i
                for k,d in enumerate(w):
                    b = j if k+1==len(w) else n
                    n += 1
                    self.g[a].append((d,b))
                    a = b
        assert all(self.g[x] for x in range(-34,34))

    @lru_cache(None)
    def tail(self,v,w,low=False):
        return extremal(self,[v],w,low)

    def paths(self,v,n,u=""):
        if n==0:
            yield v,u
        else:
            for d,j in self.g[v]:
                yield from self.paths(j,n-1,u+d)


@lru_cache(None)
def above(x,y):
    l,h = bounds(x,y)
    if h<LOW:
        return False
    if l>UP:
        return True
    assert eight.same((x,y),PEAK)
    return False


def find(A):
    """Every height strictly above the floor must come from a local exit."""
    checks = [0,0,0]
    found = {}
    for i,row in enumerate(ADJ):
        j = row[2]
        if j<0:
            continue
        checks[0] += 1
        if not above(A.tail(~i,""),A.tail(j,"")):
            continue
        for v,x in A.paths(~i,3):
            checks[1] += 1
            a = A.tail(v,x)
            if not above(a,A.tail(j,"")):
                continue
            for u,y in A.paths(j,6):
                checks[2] += 1
                b = A.tail(u,y)
                if not above(a,b):
                    continue
                key = ~v,y[-1]
                assert v<0 and ATOM[key]==(~v,x[::-1]+"3"+y)
                assert key not in found
                found[key] = (a,b)
    assert len(found)==24
    return found,checks


def old_mask():
    A = Graph(0,OLD)
    assert len(A.live)==len(A.core())==77
    assert all(i in A.live for i in (1,32))
    return {key for key,(u,w) in ATOM.items()
            if not A.states({i for i in A.live if A.nodes[i][0]==u},w)}


def join(G,arms,at=None,check_old=False):
    # Check long prefixes of both eventually periodic tails, and a safe
    # cycle in the 2-component on both sides.
    (x,p),(y,r) = arms
    a = (x+p*18)[::-1]
    z = a+"3"+y+r*18
    core = G.core()
    for i in sorted(core):
        if G.run(i,p[::-1])[0]!=i:
            continue
        j,errors = G.run(i,z,True)
        if j not in core or G.run(j,r)[0]!=j:
            continue
        if at is None:
            assert not errors
        else:
            k = len(a)-3
            v,_ = G.run(i,z[:k])
            if v is None or G.nodes[v][0]!=at[0]:
                continue
            assert z.startswith(ATOM[at][1],k)
            assert errors==[k+9]
            if check_old:
                # A simultaneous completion would have the very same index.
                for a0,w in OLD:
                    pos = k+10-len(w)
                    assert pos>=0
                    if z.startswith(w,pos):
                        u,_ = G.run(i,z[:pos])
                        assert u is not None and G.nodes[u][0]!=a0
        return [i,j]
    raise AssertionError(at)


def levels(A,old):
    peaks = {None:PEAK}|A
    order = sorted(peaks,key=lambda k:bounds(*peaks[k])[0])
    high = F(0)
    rows = []
    for key in order:
        arms = peaks[key]
        a,b = bounds(*arms)
        if a>high:
            rows.append(dict(height=eight.interval(a,b),arms=arms,exits=[]))
            high = b
        else:
            assert eight.same(arms,rows[-1]["arms"])
        if key is not None:
            rows[-1]["exits"].append(key)
    assert len(rows)==17 and rows[0]["exits"]==[]
    assert old=={x for row in rows[8:] for x in row["exits"]} and len(old)==14
    return rows


def witness(A):
    old = old_mask()
    order = levels(A,old)
    assert len(ALL)==36 and all(w[3]=="3" for i,w in ALL)
    G = Graph(0,ALL)
    H = Graph(0,ALL|OLD)
    assert 16 in G.core() and 16 in H.core()
    out = []
    for key,arms in ({None:PEAK}|A).items():
        loops = join(G,arms,key)
        if key not in old:
            loops2 = join(H,arms,key,True)
            if key is not None:
                # Also check the older rules without an exceptional edge.
                join(Graph(0,OLD|(ALL-{ATOM[key]})),arms)
        else:
            loops2 = None
        out.append(dict(exit=key,arms=arms,loops=loops,with_old=loops2))
    return order,out


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    found,n = find(Ordinary(True))
    print(n)
    rows,out = witness(found)
    for a in rows:
        print(a["height"][0][:22],a["exits"])
