"""For each source, cut by the actual outward continuation at threshold H2."""
from exits import ADJ, START, ALL, PEAK, ATOM, HERE, Ordinary, Graph
from exits import eight, above, bounds, find, witness, json, sys, MASKS, F, join

# In addition to the eight core digits, each entry specifies an
# activation by 1 or 2. The exit is included in the suffix.
POST = {
    7: ("3",),
    8: ("1121","1122","112311","11232","11233","113","2","3"),
    11: ("2","3"),
    13: ("21","3"),
    18: ("21","223","3"),
    19: ("",),
    20: ("",),
    22: ("21","22","3"),
    27: ("113","2","3"),
    30: (),
    31: (),
    33: ("1111","1112","112","113","2","3"),
}
WORDS = {(i,START[i]+p) for i,ps in POST.items() for p in ps}


def tree(A,i,peak):
    z = START[i]
    v = i
    for j,d in enumerate(z):
        if j:
            assert MASKS.get(v,0)&(1<<int(d))
        v = ADJ[v][int(d)-1]
        assert v>=0
    assert v==(15 if z[0]=="2" else 32)
    x = A.tail(~i,z[:3][::-1])
    good,bad = [],[]
    def walk(j,w):
        assert len(w)<=6
        y = A.tail(j,z[4:]+w)
        alt = A.tail(j,z[4:]+w,True)
        if not above(x,y):
            good.append((w,eight.interval(*bounds(x,y))))
        elif above(x,alt):
            bad.append((w,eight.interval(*bounds(x,alt))))
        else:
            for d,k in A.g[j]:
                walk(k,w+d)
    walk(v,"")
    assert tuple(w for w,_ in bad)==POST[i]
    if bad:
        assert all(eight.compare(x,a)==0 for (j,c),(a,b) in peak.items() if i==j)
        assert any(j==i for j,c in peak)
    return dict(i=i,path=z,arm=x,good=good,bad=bad)


def pads(bans):
    # Include all reachable states, not only those on bi-infinite paths.
    rules = tuple(((i,),"",u,"") for i,u in sorted(bans))
    g = eight.G
    nodes,edges = g.machine(ADJ,rules)
    live = [1,32]
    for v in live:
        for i,d,j in edges:
            if i==v and j not in live:
                live.append(j)
    keep = [(i,d,j) for i,d,j in edges if i in live]
    toward = {16}
    n = 0
    while toward!=set(live):
        n += 1
        more = {i for i,d,j in keep if j in toward}
        assert more-toward
        toward.update(more)
    assert (16,2,16) in keep
    cap,details = g.sharp(nodes,keep,lambda a,b:check(a,b))
    assert len(details["ties"])>=1
    return dict(nodes=len(nodes),edges=len(edges),live=len(live),used=len(keep),return_bound=n,
                ties=details["ties"],path=details["left"],opposite=details["right"])


def check(a,b):
    def strings(v):
        return tuple("".join(map(str,w)) for w in v)
    assert eight.same((strings(a),strings(b)),PEAK)
    return ()


def stronger(keys):
    # Show strict inclusion between successive sufficient sets of restrictions.
    cases = [Graph(0,ALL),Graph(0,{ATOM[k] for k in keys}),Graph(0,WORDS)]
    def rejected(X,i,u):
        return not X.states((v for v in X.core() if X.nodes[v][0]==i),u)
    info = []
    for left,right in zip(cases,cases[1:]):
        i,u = next((i,u) for i,u in sorted(ALL) if rejected(left,i,u) and not rejected(right,i,u))
        assert right.core()==right.live
        info.append([i,u])
    return info


def ambiguity(A):
    G = Graph(0,ALL)
    out = []
    for i,v in sorted(WORDS):
        j = i
        for d in v:
            j = ADJ[j][int(d)-1]
            assert j>=0
        a,b = A.tail(~i,v[:3][::-1],True),A.tail(j,v[4:],True)
        l,h = bounds(a,b)
        mixed = not above(a,b)
        rec = dict(state=i,suffix=v[9:],minimum=eight.interval(l,h),mixed=mixed)
        if mixed:
            assert h<bounds(*PEAK)[0]
            exit_digit = (b[0]+b[1]*6)[5]
            assert (b[0]+b[1]*15).startswith(v[4:])
            r = (i,exit_digit)
            rec.update(arms=(a,b),loops=join(G,(a,b),r))
        out.append(rec)
    assert sum(r["mixed"] for r in out)==12
    return out


def baseline():
    # The one fixed noncentral 3. Two inactive paths lead to the initial
    # states, and both states have inactive returns to 16.
    for u,v,w in ((16,1,"1111"),(16,32,"331"),(1,16,"22"),(32,16,"22")):
        for d in w:
            assert not MASKS.get(u,0)&(1<<int(d))
            u = ADJ[u][int(d)-1]
            assert u>=0
        assert u==v
    from ceilings import interval
    assert 3+interval("213111111")[1]+interval("1")[1]<F("4.2")
    from reader import G
    a,b = (G.q.exact10(tuple(tuple(map(int,w)) for w in arm)) for arm in PEAK)
    assert G.q.add((F(3),F(0)),G.q.add(a,b))==(F(16867,3834),-F(107,3834))


def pasts(A,peak):
    out = []
    for i,z in sorted(START.items()):
        j = i
        for d in z:
            j = ADJ[j][int(d)-1]
        b = A.tail(j,z[4:])
        good,bad = [],[]
        def split(v,u):
            assert len(u)<=2
            high = A.tail(v,z[:3][::-1]+u)
            low = A.tail(v,z[:3][::-1]+u,True)
            if not above(high,b):
                good.append((~v,u[::-1]))
            elif above(low,b):
                bad.append((~v,u[::-1]))
            else:
                for d,m in A.g[v]:
                    split(m,u+d)
        split(~i,"")
        if bad:
            assert any(j==i and eight.compare(b,y)==0 for (j,c),(x,y) in peak.items())
        want = [(i,"")]
        if i in (30,31):
            want = []
        if i==7:
            want = [(1,"21"),(2,"21")]
        assert sorted(bad)==want
        # The prescribed maximal ray has no further occurrence after
        # this trigger by the isolated join with that same right tail.
        out.append(dict(i=i,good=good,bad=bad,arm=b))
    return out


def calculate():
    baseline()
    A = Ordinary(True)
    peaks,tests = find(A)
    keys = frozenset(peaks)
    levels,joins = witness(peaks)
    free,other = find(Ordinary(False))
    assert free.keys()==peaks.keys()
    assert all(eight.same(free[k],peaks[k]) for k in peaks)
    first = {(i,w) for i,w in START.items() if all((i,c) in keys for c in "123")}
    first |= {ATOM[i,c] for i,c in keys if (i,START[i]) not in first}
    rows = [tree(A,i,peaks) for i in sorted(START)]
    return dict(past=pasts(Ordinary(False),free),ambiguity=ambiguity(Ordinary(False)),exits=levels,checks=tests,unmarked_checks=other,witnesses=joins,cuts=rows,
                graph=pads(WORDS),first=pads(first),strict=stronger(keys))


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    d = calculate()
    out = json.dumps(d,indent=2,sort_keys=True)+"\n"
    if sys.argv[1:]==["--print"]:
        print(out,end="")
    else:
        assert len(sys.argv)==1 and (HERE/"checked.json").read_text()==out
        print(len(d["exits"]),len(WORDS),d["graph"])
