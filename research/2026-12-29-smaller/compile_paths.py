"""Two ways of simplifying outward charts. No interval or rank tests."""
import json

from limits import language, prepare, paths, G
from families import H, R13, ROOTS, A1, A2, P2, P3, P21, P31, C, C1
from reader import ADJ
from reduction import S, T, U

SHORT = H+("3211312","12131123")
P, Q = A1[0], A2[0]
s, t, u = ( ((i,),"",w,"") for i,w in (S,T,U) )
s1 = ((8,11,13,22,27,33),"2",S[1],"")
t1 = ((18,19,20),"1",T[1],"")
t2 = ((4,),"11",T[1],"")
t3 = ((4,5),"11",T[1],"")
EARLY = {
    "P2":  (P2, (s,t)),
    "P3":  (P3, (s,t,u)),
    "P21": (P21,(s1,t1,t2)),
    "P31": (P31,(s,t1,t3,u)),
    "C":   (C,  (s1,((17,),"",S[1],"3"),u,t1,t3)),
    "C1":  (C1, (s1,((30,),"2",S[1],"3"),u,t1,t3)),
}


def absent(graphs,limit=None):
    """Minimal missing factors of the union. Stop descending once the leading
    digit has no effect on possible end states."""
    all_states = {(k,i) for k,g in enumerate(graphs) for i in g}
    def step(src,d):
        return {(k,graphs[k][i][d]) for k,i in src if d in graphs[k][i]}
    queue = [(d,step(all_states,d),all_states) for d in "123"]
    bans = []
    for w,a,b in queue:
        if a==b:
            continue
        assert a<b
        if not a:
            bans.append(w)
            continue
        if limit is None or len(w)<limit:
            for d in "123":
                x,y = step(a,d),step(b,d)
                if x!=y:
                    queue.append((w+d,x,y))
        assert len(queue)<10000
    return bans,len(queue)


def join(g,h,seed):
    todo = [seed]
    edges = 0
    for i,j in todo:
        assert g[i].keys()==h[j].keys(), (i,j,g[i],h[j])
        for d,p in g[i].items():
            edges += 1
            pair = p,h[j][d]
            if pair not in todo:
                todo.append(pair)
    return todo,edges


def recipe(words,conditions):
    g = language(H+tuple(filter(bool,words)))
    read,_,_ = prepare(g,paths(g))
    nodes,edges = G.machine(ADJ,conditions)
    h = {i:{} for i in range(len(nodes))}
    for i,d,j in edges:
        assert str(d) not in h[i]
        h[i][str(d)] = j
    pairs,total = join(g,h,(read(""),16))
    assert set(g)=={i for i,_ in pairs}
    live = {j for i,j in pairs}
    reaches = {16}
    while reaches!=live:
        more = {v for v in live if reaches.intersection(h[v].values())}-reaches
        assert more
        reaches.update(more)
    def arm(w):
        j = 16
        for d in w:
            j = h[j][d]
        assert (read(w),j) in pairs
        return j
    assert arm("2")==16 and tuple(map(arm,ROOTS[0]))==(1,32)
    ids = [arm(v) for root in ROOTS for v in root]
    bans,tests = absent([g])
    assert set(bans)==set(H)|set(filter(bool,words))
    return dict(rules=conditions,nodes=len(nodes),edges=len(edges),live=len(live),
                reachable_edges=sum(len(h[j]) for j in live),pairs=len(pairs),
                matched_edges=total,nonempty_histories=sum(bool(nodes[i][1]) for i in ids),
                prefixes=tests)


def collapse():
    counts = {}
    models = []
    for name,which in (("Y",()),("A1",(P,)),("A2",(Q,))):
        g = language(R13+A1[2:]+which)
        h = language(SHORT+which)
        r,_,_ = prepare(g,paths(g))
        s,_,_ = prepare(h,paths(h))
        pairs,total = join(g,h,(r(""),s("")))
        assert {i for i,j in pairs}==g.keys() and {j for i,j in pairs}==h.keys()
        bans,n = absent([g])
        assert set(bans)==set(SHORT+which)
        counts[name] = dict(before=len(g),after=len(h),pairs=len(pairs),
                            matched_edges=total,prefixes=n)
        if which:
            models.append(h)
    bans,n = absent(models,9)
    assert set(bans)==set(SHORT)
    return counts,n


def check():
    counts,n = collapse()
    return dict(shorter=counts,common_prefixes=n,
                ordinary={k:recipe(*v) for k,v in EARLY.items()})


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    print(json.dumps(check(),indent=2))
