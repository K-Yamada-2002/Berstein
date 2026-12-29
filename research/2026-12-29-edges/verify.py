"""Exhaustive obstruction and attainment certificates for the ordinary chart."""
from collections import Counter, defaultdict
import json

from trimgraph import (F, EDGES, U, HERE, BINARY, core, short_cuts,
                       components, guard)
from pressure import bracket, upper

graphs = [frozenset(map(int,line.split())) for line in (HERE/"graphs.txt").read_text().splitlines()]
assert len(graphs)==20 and all(r<=U and BINARY<=r and r==core(r) for r in graphs)
A = graphs[8]
B,C,D,E = graphs[16:]


def cycle(u,w):
    for v in range(34):
        run = []
        r = v
        for d in w:
            opt = [x for x in u if EDGES[x][:2]==(r,int(d))]
            if not opt:
                break
            x, = opt
            run.append(x)
            r = EDGES[x][2]
        else:
            if r==v:
                return run
    raise AssertionError("missing period")


def classify(h,accepted,binary=False):
    fixed = BINARY if binary else frozenset()
    clauses = short_cuts(h,U,fixed)
    stats = Counter()
    skipped = []
    def visit(use,forced,remaining):
        assert forced<=use
        stats["nodes"] += 1
        if any(use<=s for s in accepted):
            stats["contained"] += 1
            return
        if any(use<=s for s in skipped):
            stats["below_previous"] += 1
            return
        rows = [r for r in remaining if r<=use]
        work = [r-forced for r in rows]
        if any(not r for r in work):
            stats["blocked"] += 1
            return
        if not binary:
            t = upper(use)
            if t:
                skipped.append(use)
                stats["small"] += 1
                stats["steps"] += t
                return
        assert work,("missing maximum",sorted(use))
        freq = Counter(x for r in work for x in r)
        cut = min(work,key=lambda r:(len(r),-sum(freq[x] for x in r),sorted(r)))
        choices = sorted(cut,key=lambda x:(-freq[x],x))
        for x in choices:
            if binary:
                parts = [core(use-{x})]
            else:
                parts = components(use-{x})
            for child in parts:
                if forced<=child:
                    visit(child,forced,rows)
            forced = forced|{x}
    visit(U,fixed,clauses)
    return dict(clauses=len(clauses),counts=dict(stats))


def restrictions(u):
    edges = [EDGES[x] for x in sorted(u)]
    live = {i for i,d,j in edges}
    # Only a minimal forbidden word can be an unresolved extension.
    todo = [("",live,live)]
    out = []
    for w,a,b in todo:
        assert len(w)<15
        for d in range(1,4):
            x = {j for i,c,j in edges if c==d and i in a}
            y = {j for i,c,j in edges if c==d and i in b} if w else live
            assert x<=y
            if x!=y:
                if x:
                    todo.append((w+str(d),x,y))
                else:
                    out.append(w+str(d))
    return out


def equal(x,y):
    a,b = x
    c,d = y
    size = max(len(a),len(c))+len(b)*len(d)
    return (a+b*size)[:size]==(c+d*size)[:size]


def peaks(u,period=None,square=None,catalog=None):
    adj = defaultdict(list)
    for x in sorted(u):
        i,d,j = EDGES[x]
        adj[i].append((d,j))
        adj[~j].append((d,~i))

    def best(i):
        seen,w = {},[]
        v = frozenset([i])
        while (v,len(w)%2) not in seen:
            seen[v,len(w)%2] = len(w)
            d = (min if len(w)%2==0 else max)(d for i in v for d,j in adj[i])
            v = frozenset(j for i in v for t,j in adj[i] if d==t)
            w.append(d)
        k = seen[v,len(w)%2]
        return w[:k],w[k:]

    table = []
    for x in sorted(u):
        i,d,j = EDGES[x]
        if d!=3:
            continue
        p,q = best(~i),best(j)
        a,b = guard.enclosure(p)
        c,e = guard.enclosure(q)
        table.append((3+a+c,3+b+e,p,q,x))
    low = max(a for a,*_ in table)
    high = max(b for a,b,*_ in table)
    assert 4<low<high and high-low<F(1,10**70)
    info = dict(vertices=len(adj)//2,edges=len(u),bans=restrictions(u),
                lower=guard.decimal_bound(low,29),upper=guard.decimal_bound(high,29,True))
    if catalog is not None:
        ref = None
        for l,h,p,q,x in table:
            if h<low:
                continue
            if ref is None:
                ref = catalog.setdefault(info["lower"],(p,q))
            assert any(equal(a,ref[0]) and equal(b,ref[1]) for a,b in ((p,q),(q,p)))
    if period is not None:
        assert period.startswith("3")
        w = list(map(int,period))
        a,b,c,d = guard.matrix(w)
        assert a*d-b*c==1 and F((a+d)**2-4,b*b)==square
        assert low**2<square<high**2
        def match(p,w):
            n = len(p[0])+len(p[1])*len(w)
            return (p[0]+p[1]*n)[:n]==(w*n)[:n]
        ties = []
        for l,h,p,q,x in table:
            if h>=low:
                assert any(match(r,w[::-1]) and match(s,w[1:]+w[:1])
                           for r,s in ((p,q),(q,p)))
                ties.append(x)
        info.update(period=period,cycle=cycle(u,period),ties=ties)
    return info


def dense():
    import pressure as p
    seen = set()
    skipped = []
    keep = []
    def visit(u):
        if u in seen or any(u<=w for w in skipped):
            return
        seen.add(u)
        if upper(u,12,27) or upper(u,48,55):
            skipped.append(u)
            return
        keep.append(u)
        for x in sorted(u):
            for v in components(u-{x}):
                visit(v)
    for u in (B,C,D,E):
        visit(u)
    order = sorted(keep,key=lambda u:(-len(u),sorted(u)))
    assert len(order)==59
    lower = []
    catalog = {}
    entries = []
    words = []
    for i,u in enumerate(order):
        if not any(t<u for t in order):
            # A lower certificate at 7/11 on each minimal survivor.
            adj = p.compact(u)
            vec = p.propose(adj,F(7,11),14,35)
            lower.append((i,p.verify(adj,vec,F(7,11),True)))
        h = peaks(u,catalog=catalog)
        words.append(" ".join(h["bans"]))
        if u==A:
            assert F(h["upper"])<F("4.1")
        else:
            assert F(h["upper"])**2>F(837,49)
        if F(h["lower"])**2<F(837,49) and u!=A:
            assert cycle(u,"3122")
        base = next(j for j,r in enumerate((B,C,D,E)) if u<=r)
        entries.append([base,sorted((B,C,D,E)[base]-u),h["lower"]])
    levels = sorted(catalog)
    assert len(levels)==6 and len(lower)==33
    assert all(F(a)+F(1,10**29)<F(b) for a,b in zip(levels,levels[1:]))
    assert all(F(h)<F("4.14")-F(1,10**29) for h in levels)
    assert all((u==A)==(row[2]==levels[0]) for u,row in zip(order,entries))
    for i,row in enumerate(entries):
        row[2] = levels.index(row[2])
    return dict(visited=len(seen),small=len(skipped),levels=levels,
                arms=[catalog[t] for t in levels],entries=entries,
                counts=[sum(t==i for _,_,t in entries) for i in range(len(levels))],
                minimal=lower,minimal_bans=words)


def check():
    assert len(U)==87 and list(components(U))==[U]
    assert all(x==y or not x<=y for x in graphs[:16] for y in graphs[:16])
    assert len(set(graphs))==20
    masks = [peaks(s) for s in graphs[:16]]
    assert all(F(m["upper"])<F("4.1") for m in masks)
    binary = classify(F("4.1"),graphs[:16],True)
    small = classify(F("4.14"),(B,C,D,E))
    split = dense()
    winners = []
    for u,w,q,r in ((A,"311132",F(416,25),".63653003211136"),
                    (B,"3122",F(837,49),".6368577840182"),
                    (C,"3122",F(837,49),".6406114870364")):
        p = peaks(u,w,q)
        p["dimension"] = bracket(u,F(r))
        winners.append(p)
    assert winners[0]["bans"]=="131 312 313 2132".split()
    assert winners[2]["bans"]=="131 313 323 3121 12132 211213 311213".split()
    assert winners[0]["lower"]==split["levels"][0]
    assert winners[1]["lower"]==winners[2]["lower"]==split["levels"][1]
    import pressure as p
    others = []
    for u in (D,E):
        adj = p.compact(u)
        vec = p.propose(adj,F(16,25),14,35)
        others.append(p.verify(adj,vec,F(16,25),False))
    return dict(full=binary,maximal=masks,all_components=small,
                dense=split,winners=winners,other_upper=others)


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    print(json.dumps(check(),indent=2))
