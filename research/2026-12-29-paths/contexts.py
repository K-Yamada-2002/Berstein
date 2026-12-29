"""All minimizers allowing arbitrary context around the active eight digits."""
from collections import defaultdict
from functools import lru_cache
from itertools import product
import json

from reader import ADJ, FIX, F, G, MASKS, best, bounds
from eight import SINGLE, OTHER, VOCAB, alternatives, build, value, cap, same

CORE = {
    9: (17,"11312112"),
    23: (21,"21311231"),
    6: (17,"1121311232"),
    13: (17,"31323132"),
    59: (30,"132113122112131123231323133"),
    66: (32,"32313231"),
}


def largest(k):
    if k==1:
        return {66:(32,"323132313")}
    out = {rows[0]:CORE[rows[0]] for rows in OTHER[:k]}
    if k==6:
        out[13] = 30,"231323132"
        out[66] = 30,"2313231333132313231"
    return out


def run(pair):
    v,w = pair
    states = [v]
    for d in w:
        v = ADJ[v][int(d)-1]
        assert v>=0
        states.append(v)
    return states


def active(pair):
    return all(MASKS.get(i,0)&(1<<int(d)) for i,d in zip(run(pair),pair[1]))


def parts(pair,a,b):
    path = run(pair)
    return {(path[x],pair[1][x:y]) for x in range(a+1) for y in range(b,len(path))}


def outside(pair,i):
    """Given that VOCAB[i] was chosen, bound extensions on each side."""
    s,w = pair
    v,u = VOCAB[i]
    path = run(pair)
    a, = [j for j,z in enumerate(path) if z==v and w.startswith(u,j)]
    b = a+8
    rejects = set()
    for q in range(a,-1,-1):
        for j,adj in enumerate(ADJ):
            for d,dest in enumerate(adj,1):
                if dest!=path[q]:
                    continue
                if q==0 or (j,str(d))!=(path[q-1],w[q-1]):
                    rejects.add((j,str(d)+w[q:b]))
    for q in range(b,len(path)):
        for d,dest in enumerate(ADJ[path[q]],1):
            if dest>=0 and (q==len(w) or str(d)!=w[q]):
                rejects.add((v,w[a:q]+str(d)))
    return rejects,parts(pair,a,b)


@lru_cache(None)
def witness(words,bound):
    """Find an edge and two extreme continuations strictly above bound."""
    states,edges,_ = build(words)
    out = defaultdict(list)
    for i,d,j in edges:
        out[i].append((str(d),j))
        out[~j].append((str(d),~i))
    fresh = len(states)
    for i,w,j in FIX:
        v = ~i
        for m,d in enumerate(w):
            u = j if m+1==len(w) else fresh
            fresh += 1
            out[v].append((d,u))
            v = u
    assert all(j in out for i in out for d,j in out[i])
    moves = [(i,j) for i,d,j in edges if d==3]
    moves.sort(key=lambda x:states[x[0]][0] not in (18,21))
    for i,j in moves:
        x,y = best(out,[~i]),best(out,[j])
        l,_ = bounds(x,y)
        if l>bound:
            return l-bound
    raise AssertionError(words)


def verify(k):
    base = alternatives(SINGLE if k==1 else OTHER[:k],k)
    (_,h),ref,*_ = value(frozenset(base[0]))
    big = largest(k)
    _,arms,n,m,_ = cap(list(big.values()))
    assert same(arms,ref)
    sets = {i:set() for i in big}
    smallest_gap = F(1)
    checks = 0
    for row in base:
        assert same(value(frozenset(row))[1],ref)
        for index in row:
            root = {17:6,72:66}.get(index,index)
            rest = [VOCAB[q] for q in row if q!=index]
            fails,success = outside(big[root],index)
            sets[root].update(success)
            for bad in sorted(fails):
                smallest_gap = min(smallest_gap,witness(tuple(sorted(rest+[bad])),h))
                checks += 1
    assert all(sets.values())
    groups = list(sets.values())
    assert len(set().union(*groups))==sum(map(len,groups))
    full = {frozenset(x) for x in product(*groups)}
    all_active = sum(all(active(p) for p in x) for x in full)
    assert len(full)==[0,3,1,5,5,100,2400][k]
    assert all_active==[0,3,1,3,3,3,3][k]
    return dict(k=k,sets=len(full),all_active=all_active,states=n,edges=m,
                checks=checks,min_gap_lower=G.q.decimal_bound(smallest_gap,40),
                factors=[dict(word=big[i],options=len(sets[i])) for i in big])


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    print(json.dumps([verify(k) for k in range(1,7)],indent=2))
