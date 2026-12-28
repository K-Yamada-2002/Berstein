"""Exact strict cut bound. Run from this directory or by filename."""
from collections import Counter
import json

from bounds import T, S, one_step
from regions import IDENTITY, base, branches, failing, possibilities

A,B = 11,50
DEPTH_LIMIT = 104
SIZE_LIMIT = 85_000
FACTORS = one_step(A,B)


def potential(node):
    i,j,e,_ = node
    if e:
        return 100
    if i in (1,5,7,9) and j in (1,5,7,9):
        return 118
    if i in (0,8) and j in (0,8):
        return 102
    return 100


def update(cost, node, d, successor):
    num = FACTORS[node[0]][d-1]*potential(successor)*cost
    den = potential(node)*S
    return (num+den-1)//den


def verify():
    stats = Counter()
    count = 0

    def search(poly, live, depth):
        nonlocal count
        count += 1
        assert count <= SIZE_LIMIT and depth <= DEPTH_LIMIT
        stats['cases'] += 1
        stats['depth'] = max(stats['depth'],depth)
        stats['leaves'] = max(stats['leaves'],len(live))
        total = sum(cost for cost,_ in live)
        if total < S:
            stats['cuts'] += 1
            stats['bound'] = max(stats['bound'],total)
            return
        loc = max(range(len(live)), key=lambda k:live[k][0])
        amount,node = live[loc]
        other = live[:loc]+live[loc+1:]
        for part,new in possibilities(poly,node):
            children = [(update(amount,node,d,x),x) for d,x in new]
            search(part,other+children,depth+1)

    for i in range(T.n):
        for j in range(T.n):
            for e in (0,1):
                root = i,j,e,IDENTITY
                for d,x,y in branches(root):
                    for node in (x,y):
                        weight = update(S,root,d,node)
                        assert 0 < weight < S
                        stats['singleton'] = max(stats['singleton'],weight)
                for p in failing(base(i,j),root):
                    for v,group in possibilities(p,root):
                        if len(group)<2:
                            continue
                        stats['forks'] += 1
                        stats['digits'] = max(stats['digits'],len(group))
                        live = [(update(S,root,d,x),x) for d,x in group]
                        count = 0
                        search(v,live,1)
                        stats['max_cases'] = max(stats['max_cases'],count)
    assert stats['forks'] and 0 < stats['bound'] < S
    return dict(**T.digest, exponent=[A,B], units=S, **stats)


if __name__ == "__main__":
    print(json.dumps(verify(), sort_keys=True, indent=2))
