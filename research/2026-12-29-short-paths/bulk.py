"""Maxima on bi-infinite paths, without the connectors through the old mark."""
import json
from shortest import F, graph, eight, evaluate, special
from series import Proof, integer, formulas, y, X, P, bridge, LIVE, two


def small(k):
    nodes,edges,live = graph(k)
    step = {(i,str(d)):j for i,d,j in edges}
    assert len(step)==len(edges)
    assert step[16,"2"]==16
    for w,j in (("1111",1),("331",32)):
        v = 16
        for d in w:
            v = step[v,d]
        assert v==j
    seen = {16}
    pads = 0
    while set(live)!=seen:
        more = {i for i,d,j in edges if j in seen}-seen
        assert more
        seen.update(more)
        pads += 1
    (low,high),a,n,m,wins = evaluate((nodes,edges,live),False)
    assert n==len(live) and m==len(edges)
    b = special(k)
    if k in (2,6,8,10):
        assert high<F(b["lower"])
    else:
        assert eight.same(a,[b["left"],b["right"]])
    if k>=9:
        assert eight.same(a,[X,y(k,False)])
    return dict(states=n,edges=m,pads=pads,wins=wins,arms=a,cap=eight.interval(low,high))


def general():
    # For N >= 11 remove both fixed connectors. Verify the same
    # reset costs on the remaining vertices of the doubled graph.
    a = Proof()
    core = set(LIVE) | {~i for i in LIVE}
    a.edges = {i:[(d,j,t) for d,j,t in a.edges[i] if j in core] for i in core}
    assert all(a.cost[i]==min(1+a.cost[j] if t else 0 for d,j,t in a.edges[i])
               for i in core)
    assert max(a.cost[i] for i in core)==10
    # Only 2 mod 4 requires a new upper bound. Check attainment
    # on the 46 -> 53 side for every residue.
    def prove(n,r,y0):
        a.run(53,n,y0)
        a.run(~46,n,("1123111","3111"))
        if r==2:
            a.run(~49,n,y0)
            a.run(56,n,X)

    for k in range(11,28):
        prove(integer(k),k%4,y(k,False))
    for r in range(4):
        prove((28+r,4,0),r,formulas(5,r,False,lambda m:P*2+"*"+P*(m-2)))
    return dict(induction=a.blocks,digits=a.tests)


def check():
    seq = [small(k) for k in range(1,11)]
    assert all(F(x["cap"][1])<F(y0["cap"][0]) for x,y0 in zip(seq,seq[1:]))
    assert F(seq[8]["cap"][0])>F("4.31135005544417")
    return dict(others=two(),reachable_at_11=bridge(),small=seq,checks=general())


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    print(json.dumps(check(),indent=2))
