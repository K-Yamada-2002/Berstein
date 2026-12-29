"""Exact tests for active runs of lengths one to seven on the marked Hazel arms."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json
import sys

sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"2026-12-29-paths"))
import eight
from reader import ADJ, G, FIX, best, bounds, special
from reader import product as graph


ROWS = {
    1: ((7,8,9,10,11),(0,4,13,14,15),(17,)),
    2: ((9,10,11,12),(0,4,16,17),(20,),(21,)),
    3: ((4,),(11,),(19,),(26,)),
    4: ((5,),(0,6),(12,13),(30,)),
    5: ((0,),(15,),(35,)),
    6: ((1,),(6,13),(14,),(17,),(18,20,22,24,26),(30,),(38,),(42,),(41,45)),
    7: ((1,),(7,),(10,),(18,),(23,25,27,29,33),(37,),(51,),(53,)),
}


def bare(words):
    """Omit even the old eleven restrictions for a sufficient upper test."""
    rules = tuple(((i,),"",w,"") for i,w in words)
    nodes,edges = G.machine(ADJ,rules)
    seen = [1,32]
    for i in seen:
        for u,d,j in edges:
            if u==i and j not in seen:
                seen.append(j)
    live = set(seen)
    while True:
        new = {i for i,d,j in edges if j in live and i in live}
        if new==live:
            break
        live = new
    assert {1,32}<=live
    return nodes,[(i,d,j) for i,d,j in edges if i in live and j in live],live


def reduced(edges):
    """Keep just edges on bi-infinite paths."""
    while True:
        left = {j for i,d,j in edges}
        right = {i for i,d,j in edges}
        sub = [(i,d,j) for i,d,j in edges if i in left and j in right]
        if len(sub)==len(edges):
            return edges
        edges = sub


def evaluate(data,fixed=True):
    nodes,edges,live = data
    g = defaultdict(list)
    if not fixed:
        edges = reduced(edges)
        live = {i for i,d,j in edges}
    for i,d,j in edges:
        g[i].append((str(d),j))
        g[~j].append((str(d),~i))
    if fixed:
        fresh = len(nodes)
        for i,w,j in FIX:
            v = ~i
            for k,d in enumerate(w):
                u = j if k+1==len(w) else fresh
                g[v].append((d,u))
                v = u
                fresh += 1
    assert all(j in g for i in g for d,j in g[i])
    table = []
    for i,d,j in edges:
        if d==3:
            a,b = best(g,[~i]),best(g,[j])
            table.append((*bounds(a,b),i,j,a,b))
    lo,hi,_,_,p,q = max(table)
    assert lo>F("4.2")
    ties = []
    for a,b,i,j,x,y in table:
        if b>=lo:
            assert eight.same([p,q],[x,y])
            ties.append((i,j))
    return (lo,hi),(p,q),len(live),len(edges),ties


def level(k):
    vocab = eight.possible(k)
    target = special(k)
    arms = target["left"],target["right"]
    lo,hi = bounds(*arms)
    rows = ROWS[k]
    assert sum(map(len,rows))==len(set().union(*rows))
    tests = []
    for row in rows:
        words = [w for i,w in enumerate(vocab) if i not in row]
        (l,h),v,n,m,t = evaluate(eight.build(words))
        assert hi<l
        tests.append(dict(one_of=row,cap=eight.interval(l,h),arms=v))
    sufficient = []
    for indices in product(*rows):
        words = [vocab[i] for i in sorted(indices)]
        (l,h),v,n,m,t = evaluate(bare(words))
        assert eight.same(arms,v),(k,words,v)
        sufficient.append(dict(indices=sorted(indices),states=n,edges=m,peaks=len(t)))
    return dict(k=k,vocab=vocab,best=eight.interval(lo,hi),arms=arms,
                necessary=tests,solutions=sufficient)


def check():
    def cf(w,x):
        for c in reversed(w):
            x = 1/(int(c)+x)
        return x
    assert F(3)+F(4,11)+F(4,5)<F("4.2")
    assert F(3)+cf("111111",F(1,4))+cf("1231",F(1,4))>F("4.3102")
    return [level(k) for k in range(1,8)]


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    print(json.dumps(check(),indent=2))
