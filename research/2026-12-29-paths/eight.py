"""Minimize the relaxed 11-rule cap with a budget of active eight-digit exclusions."""
from collections import defaultdict
from functools import lru_cache
from itertools import product
import json

from reader import old, F, G, NEXT, LIVE, NODES, ADJ, compare, bounds, special


def possible(m):
    found = set()

    def visit(i,v,s):
        if len(s)==m:
            found.add((i,s))
            return
        for d,j,active in NEXT[v]:
            if active:
                visit(i,j,s+d)
    for v in LIVE:
        visit(NODES[v][0],v,"")
    return tuple(sorted(found))


VOCAB = possible(8)
U = frozenset(range(len(VOCAB)))
assert len(U)==73
# Two necessary alternatives for budget one. The second list gives
# the tests used cumulatively from budget two on.
SINGLE = ((12,13,23,59,60,65,66,71,72),(5,9,47,51,56,61,66,72))
OTHER = ((23,),(9,),(6,17),(13,),(59,),(66,))


def build(words):
    paths = tuple(((i,),"",s,"") for i,s in words)
    states,edges = G.machine(ADJ,old.SIMPLE+paths)
    out = defaultdict(list)
    for i,d,j in edges:
        out[i].append((str(d),j))
    live = {1,32}
    q = sorted(live)
    for i in q:
        for d,j in out[i]:
            if j not in live:
                live.add(j)
                q.append(j)
    while True:
        updated = {i for i in live if any(j in live for d,j in out[i])}
        if updated==live:
            break
        live = updated
    assert {1,32}<=live
    # Use the same graph for the upper and lower evaluations. Every
    # inward prefix not using a connector can be joined to a root.
    use = [(i,d,j) for i,d,j in edges if i in live and j in live]
    return states,use,live


def cap(words):
    states,use,live = build(words)
    def identify(x,y):
        def letters(w):
            return tuple("".join(map(str,z)) for z in w)
        arms = [letters(x),letters(y)]
        if not reference:
            reference.extend(arms)
        assert same(reference,arms)
        return ()
    reference = []
    interval, details = G.sharp(states,use,identify)
    assert bounds(*reference)==interval
    return interval,reference,len(live),len(use),len(details["ties"])


@lru_cache(None)
def value(bans):
    return cap([VOCAB[k] for k in sorted(bans)])


def same(a,b):
    return any(all(not compare(u,v) for u,v in zip(a,w)) for w in (b,b[::-1]))


def interval(lo,hi):
    assert hi-lo<F(1,10**65)
    return G.q.decimal_bound(lo,48),G.q.decimal_bound(hi,48,True)


def alternatives(family,k):
    # A successful set contains a representative from every row.
    choices = {tuple(sorted(set(x))) for x in product(*family) if len(set(x))<=k}
    assert choices and all(len(x)==k for x in choices)
    return sorted(choices)


def check():
    levels = []
    prev = F(5)
    for k in range(7):
        clauses = SINGLE if k==1 else OTHER[:k]
        options = alternatives(clauses,k)
        (l,h),arms,*_ = value(frozenset(options[0]))
        assert F("4.135")<l<=h<prev
        prev = l
        record = []
        for opt in options:
            (_,_,n,m,t) = value(frozenset(opt))
            assert same(value(frozenset(opt))[1],arms)
            record.append(dict(indices=opt,states=n,edges=m,peaks=t))
        need = []
        for row in clauses:
            (a,b),pair,n,m,_ = value(U.difference(row))
            assert h<a
            need.append(dict(one_of=row,states=n,edges=m,cap=interval(a,b),arms=pair))
        levels.append(dict(count=k,cap=interval(l,h),arms=arms,attain=record,necessary=need))
    cap8 = special(8)
    assert same(arms,[cap8["left"],cap8["right"]])
    assert same(arms,value(U)[1])
    return dict(paths=VOCAB,levels=levels)


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    print(json.dumps(check(),indent=2))
