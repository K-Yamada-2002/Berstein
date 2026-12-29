"""Sharp minimum for each intermediate budget of short active exclusions."""
from functools import lru_cache
import json

from shortest import ROWS as R, product, eight, evaluate, bare, bounds, special


def clauses(k):
    a = R[k]
    if k==1:
        return [((2,5,7,8,9,10,11,12,13,14),),a[:2],a]
    if k==2:
        return [((2,6,9,10,11,12,13,16),),a[:2],a[:2]+((3,20),),a]
    if k==3:
        b = ((11,12,13),(0,5,19))
        return [((3,8,11,12,13,14,19),),b,b+((4,19),(4,26)),a]
    if k==4:
        return [((4,9,12,13,14,22),),a[1:3],a[1:],a]
    if k==5:
        return [((5,12,15,16),),a[:2],a]
    if k==6:
        b = a[:6]+a[-1:]
        return [((3,6,13,17,30,32,35,38,42),),a[:2],
                a[:2]+((3,17,19,21,23,25,28,37,38,41,42,45),),a[:4],a[:5],
                a[:5]+((3,8,30,32,35,38),),b,b+((8,38),),a]
    assert k==7
    b = ((4,7,16,37,40,44,48),a[3],(1,12))
    u = (a[0],a[1],a[3],a[4],a[2],a[6],a[7],a[5])
    return [b[:i] for i in range(1,4)]+[u[:i] for i in range(4,9)]


def frontier(k):
    vocab = eight.possible(k)
    full = frozenset(range(len(vocab)))

    @lru_cache(None)
    def cap(xs):
        words = [vocab[i] for i in sorted(xs)]
        return evaluate(eight.build(words))[:2]

    out = []
    prev = cap(frozenset())[0][0]
    for budget,family in enumerate(clauses(k),1):
        assert all(set(row)<=full and row for row in family)
        terms = sorted(set(tuple(sorted(set(opt))) for opt in product(*family)
                           if len(set(opt))<=budget))
        assert terms and all(len(row)==budget for row in terms)
        data = [cap(frozenset(row)) for row in terms]
        (lo,hi),pair = min(data)
        assert hi<prev
        prev = lo
        margin = min(cap(full.difference(row))[0][0]-hi for row in family)
        assert margin>0
        options = []
        also_bare = []
        for row,((l,h),arms) in zip(terms,data):
            if l>hi:
                continue
            assert eight.same(pair,arms)
            options.append(row)
            _,v,*_ = evaluate(bare([vocab[i] for i in row]))
            if eight.same(pair,v):
                also_bare.append(row)
            else:
                assert bounds(*v)[0]>hi
        assert options and len(also_bare)==(0 if budget==1 else len(options))
        out.append(dict(budget=budget,clauses=family,choices=len(terms),
                        margin=eight.G.q.decimal_bound(margin,40),cap=eight.interval(lo,hi),
                        arms=pair,solutions=options,bare=len(also_bare)))
    goal = special(k)
    assert eight.same(pair,[goal["left"],goal["right"]])
    return dict(k=k,levels=out)


def check():
    return [frontier(k) for k in range(1,8)]


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    print(json.dumps(check(),indent=2))
