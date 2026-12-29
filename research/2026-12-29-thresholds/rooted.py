"""Apply the stationary bounds to the 49 earlier entrances."""
from collections import defaultdict
from plateau import describe
from positions import allowed, occurrences, HERE, bounds, TARGET, F, json, sys, step, position
from reader import best
from ceilings import fixed, interval

REL = HERE.parent/"2026-12-29-entrances"


def roots():
    old = json.loads((REL/"entrances.json").read_bytes())
    side = old["sides"]
    inward = {int(i):p for i,p in old["inward"].items()}
    pairs = []
    for line in (REL/"roots.txt").read_text().splitlines():
        x,y,r = line.split()
        i,j = side[x][0],side[y][0]
        pairs.append((x,i,y,j))
        for v,t in ((i,x[::-1]+"3"+y),(j,y[::-1]+"3"+x)):
            a,b = inward[v]
            assert step(16,a[::-1])==step(16,b[::-1])==v
            l,h = interval(t)
            assert interval(a)[1]<l<h<interval(b)[0]
    assert len(pairs)==49 and max(fixed(pairs))==F(28983,6776)
    return pairs,inward


def bracket(G,inward):
    # Preserve the duties on both artificial pasts. Also check a way
    # back to the clean 2-loop common to both states.
    def enter(index):
        return {G.run(16,w[::-1])[0] for w in inward[index]}
    out = {}
    for i in sorted(inward):
        start = enter(i)
        assert None not in start and start<=G.live
        assert all(G.run(x,"22")[0]==16 for x in start|{i})
        assert G.run(16,"2")[0]==16
        duties = sorted({w for j in start for w in G.nodes[j][2]})
        if duties:
            out[str(i)] = duties
    return out


def actual(G,pairs):
    # Include paths from an empty memory, even at transient vertices.
    seed = {u for x,i,y,j in pairs for u in (i,j)}
    todo = sorted(seed)
    edges = []
    for a in todo:
        for d in "123":
            if (a,d) not in G.step:
                continue
            b,h = G.step[a,d]
            if h:
                continue
            edges.append((a,d,b))
            if b not in todo:
                todo.append(b)
    total = len(todo)
    while True:
        live = {i for i,d,j in edges}
        if len(live)==len(todo):
            break
        todo = sorted(live)
        edges = [r for r in edges if r[-1] in live]
    assert seed<=live and 16 in live
    g = defaultdict(list)
    for a,d,b in edges:
        g[a].append((d,b))
        g[~b].append((d,~a))
    n = len(G.nodes)
    for x,i,y,j in pairs:
        for a,z,b in ((i,x[::-1]+"3"+y,j),(j,y[::-1]+"3"+x,i)):
            v = ~a
            for k,d in enumerate(z):
                u = b if k==len(z)-1 else n
                n += 1
                g[v].append((d,u))
                v = u
    assert all(i in g and ~i in g for i in todo)
    seen = {16}
    k = 0
    while len(seen)<len(todo):
        k += 1
        new = seen|{i for i,d,j in edges if j in seen}
        assert len(new)>len(seen)
        seen = new
    records = []
    for i,d,j in edges:
        if d=="3":
            a,b = best(g,[~i]),best(g,[j])
            records.append((*bounds(a,b),i,j,a,b))
    _,_,i,j,a,b = max(records)
    assert all(allowed((x,y),(a,b)) for l,h,u,v,x,y in records)
    return (a,b),dict(total=total,live=len(todo),edges=len(edges),marks=len(records),
                      pad=k,maximum=(i,j))


def compute():
    pairs,inward = roots()
    g,links = occurrences()
    result = {}
    for past in (False,True):
        out = []
        for k in range(5):
            row,G = describe(g,links,past,k)
            duties = bracket(G,inward)
            peak,info = actual(G,pairs)
            cap = row["peak"]["arms"]
            within = allowed(peak,cap)
            assert within==(not past or k<=1)
            assert allowed(cap,peak)
            if not within:
                assert bounds(*peak)[0]>TARGET
                info["excess"] = position(*peak)
            assert info["pad"]<=4
            if past and k==4:
                witness,details = actual(G,[pairs[3]])
                assert bounds(*witness)[0]>F("4.31001885")
                info["fourth"] = dict(example=position(*witness),checks=details)
            out.append(dict(k=k,additional=duties,empty=info))
        result["past" if past else "future"] = out
    return result


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    data = compute()
    out = json.dumps(data,indent=2)+"\n"
    if sys.argv[1:]==["--print"]:
        print(out,end="")
    else:
        assert len(sys.argv)==1 and (HERE/"rooted.json").read_text()==out
        for key,rows in data.items():
            print(key,[list(r["additional"]) for r in rows])
