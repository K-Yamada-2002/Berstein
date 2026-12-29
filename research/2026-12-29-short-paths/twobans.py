"""Classify the optimal pairs with arbitrary context and realize the three optima."""
import json

from shortest import ADJ, F, G, product, bare, eight, evaluate, bounds
from reader import old
from contexts import run
from frontier import clauses

LONG = {
    1: ((21,"31211"),(15,"13112")),
    6: ((15,"131123"),(17,"1131211")),
    7: ((17,"1131211"),(21,"2131123")),
}


def indices(w,vocab):
    path = run(w)
    return [i for i,(v,u) in enumerate(vocab) if any(
        s==v and w[1].startswith(u,j) for j,s in enumerate(path))]


def alternatives(w,core):
    """Go just one digit outside the proposed longest word, on either side."""
    s,t = w
    v,u = core
    path = run(w)
    a, = [j for j,z in enumerate(path) if z==v and t.startswith(u,j)]
    b = a+len(u)
    fails = set()
    for q in range(a,-1,-1):
        for j,adj in enumerate(ADJ):
            for d,z in enumerate(adj,1):
                if z==path[q] and (q==0 or (j,str(d))!=(path[q-1],t[q-1])):
                    fails.add((j,str(d)+t[q:b]))
    for q in range(b,len(path)):
        for d,z in enumerate(ADJ[path[q]],1):
            if z>=0 and (q==len(t) or str(d)!=t[q]):
                fails.add((v,t[a:q]+str(d)))
    success = {(path[i],t[i:j]) for i in range(a+1) for j in range(b,len(path))}
    return fails,success


def realize(top):
    data = bare(top)
    nodes,edges,live = data
    step = {(i,str(d)):j for i,d,j in edges}
    assert len(step)==len(edges) and step[16,"2"]==16
    for w,j in (("1111",1),("331",32)):
        v = 16
        for d in w:
            v = step[v,d]
        assert v==j
    seen = {16}
    rounds = 0
    while seen!=live:
        more = {i for i,d,j in edges if j in seen}-seen
        assert more
        seen.update(more)
        rounds += 1
    (l,h),pair,n,m,_ = evaluate(data)
    assert eight.same(pair,evaluate(data,False)[1])
    x,y = F(3),F(0)
    for a,b in pair:
        z,t = old.d.g.arm((list(map(int,a)),list(map(int,b))),10)
        x,y = x+z,y+t
    assert y<0 and x>h and (x-h)**2<10*y*y<(x-l)**2
    return dict(states=n,edges=m,pads=rounds,rational=str(x),sqrt10=str(y),
                cap=eight.interval(l,h),arms=pair)


def classify(k,top):
    v = eight.possible(k)
    rows = clauses(k)[1]
    ref = realize(top)
    pair = ref["arms"]
    h = bounds(*pair)[1]
    options = [indices(w,v) for w in top]
    assert {tuple(sorted(opt)) for opt in product(*options)}=={
        tuple(sorted(opt)) for opt in product(*rows)
        if eight.same(pair,evaluate(eight.build([v[i] for i in opt]))[1])}
    ok = [set(),set()]
    margin = F(1)
    tests = 0
    for s in (0,1):
        for i in options[s]:
            bad,good = alternatives(top[s],v[i])
            ok[s].update(good)
            for j in options[1-s]:
                for w in sorted(bad):
                    l = evaluate(eight.build([w,v[j]]))[0][0]
                    assert l>h
                    margin = min(margin,l-h)
                    tests += 1
    counts = []
    for t in range(k,6 if k==1 else k+1):
        groups = [[w for w in family if len(w[1])>=t] for family in ok]
        assert all(indices(w,eight.possible(t)) for family in groups for w in family)
        counts.append([t,len(groups[0]),len(groups[1])])
    return dict(k=k,longest=top,counts=counts,tests=tests,
                margin=G.q.decimal_bound(margin,42),realization=ref)


def check():
    return [classify(k,u) for k,u in LONG.items()]


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    print(json.dumps(check(),indent=2))
