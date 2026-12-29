"""Maximum languages at the half-way point, for any of 2^127 trigger sets."""
from positions import FREE, LOW, HIGH, TARGET, Graph, triggers, bounds, eight
from positions import extremal, allowed, occurrences, endpoint, position, exact, HERE, json, sys

# Relative to the nine-edge path the exposed side is the one inspected.
# In past mode a prefix is read backwards while recording all predecessor states.


def classify(g,links,past,k):
    table,_ = triggers()
    dropped = {}
    safe = []
    cones = []
    forced = set()

    def one(i,w,j,x,y):
        # On the opposite side use a graft taken in the low component,
        # without *any* other trigger in that direction.
        pair = links[i,w]
        if past:
            b,u,a,v = w[4:],j,w[:3][::-1],~i
            other = {s for r,s in pair}
            initial = {~r for r,s in pair}
        else:
            b,u,a,v = w[:3][::-1],~i,w[4:],j
            other = {~r for r,s in pair}
            initial = {s for r,s in pair}
        full = FREE.tail(u,b)
        assert full==(y if past else x)
        graft = extremal(g,other,b,False)

        def visit(state,p,lifts):
            right = a+p
            m = FREE.tail(state,right)
            if allowed((full,m),LOW):
                safe.append((i,w,p,state))
                return
            # A test of unlimited extent still sees exactly the same
            # exposed ray after the graft.
            if allowed(HIGH,(graft,FREE.tail(state,right,True))):
                method = "graft"
            elif len(p)==k:
                # For a bounded test, also exhibit a continuation
                # making this the only occurrence on either side.
                assert k<4 and lifts
                ray = extremal(g,lifts,right,False)
                assert allowed(HIGH,(graft,ray))
                method = "single"
            else:
                for d,n in FREE.g[state]:
                    def source(s):
                        return ~g.nodes[~s][0] if past else g.nodes[s][0]
                    more = {s for r in lifts for c,s in g.g[r] if c==d and source(s)==n}
                    visit(n,p+d,more)
                return
            assert (i,w) in required
            key = (~state,p[::-1]+w) if past else (i,w+p)
            assert key not in dropped
            dropped[key] = method
            forced.add((i,w))
            cones.append((i,w,p,state))

        visit(v,"",initial)

    required = {key for key,(_,x,y) in table.items() if bounds(x,y)[0]>TARGET}
    assert len(required)==22
    for (i,w),(j,x,y) in table.items():
        one(i,w,j,x,y)
    assert forced==required
    return dropped,safe,cones


def describe(g,links,past,k):
    drops,safe,cones = classify(g,links,past,k)
    G = Graph(0,drops)
    assert G.core()==G.live and 16 in G.live
    cap,arms = G.ceiling()
    assert allowed(arms,LOW)
    if k==4:
        assert set(drops.values())=={"graft"}
        assert eight.same(arms,LOW)
    return dict(length=k,states=len(G.live),edges=len(G.edges),
                bans=[(*x,drops[x]) for x in sorted(drops)],safe=len(safe),
                peak=position(*arms)),G


def difference(x,y):
    """Decide whether x includes a word rejected by y and return a finite witness."""
    start = {(i,tuple(sorted(j for j in y.live if y.nodes[j][0]==x.nodes[i][0])))
             for i in x.live}
    seen = set(start)
    todo = [(i,a,x.nodes[i][0],"") for i,a in sorted(start)]
    for i,a,u,w in todo:
        if not a:
            return u,w
        for d,j in x.g[i]:
            b = tuple(sorted(y.states(a,d)))
            if (j,b) not in seen:
                seen.add((j,b))
                todo.append((j,b,u,w+d))


def analyze():
    assert bounds(*LOW)[1]<TARGET<bounds(*HIGH)[0]
    table,checks = triggers()
    G,links = occurrences()
    out = dict(checks=checks,positions=len(table),lifts=sum(map(len,links.values())),
               sites=[k for k,(_,x,y) in table.items() if bounds(x,y)[0]>TARGET])
    for title,point in (("low",LOW),("high",HIGH)):
        out[title] = position(*point)
        out[title].update(exact=exact(point),
                          witnesses=[endpoint(G,arms) for arms in (point,point[::-1])])
        a,b = out[title]["witnesses"]
        assert a["pair"]==(31,"211312112") and b["pair"]==(18,"121311233")
        assert eight.compare(table[a["pair"]][1],point[0])==0
        assert eight.compare(table[b["pair"]][2],point[0])==0
    graphs = []
    for side,past in (("future",False),("past",True)):
        rows = [describe(G,links,past,k) for k in range(5)]
        out[side] = [a for a,_ in rows]
        for (a,x),(b,y) in zip(rows,rows[1:]):
            assert difference(x,y) is None
            b["new"] = difference(y,x)
        graphs.append(rows[-1][1])
    x,y = graphs
    out["comparisons"] = [difference(x,y),difference(y,x)]
    assert all(out["comparisons"])
    return out


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    result = analyze()
    doc = json.dumps(result,indent=2)+"\n"
    if sys.argv[1:]==["--print"]:
        print(doc,end="")
    else:
        assert len(sys.argv)==1 and (HERE/"proof.json").read_text()==doc
        for key in ("future","past"):
            for row in result[key]:
                print(key,row["length"],len(row["bans"]),row["states"],
                      row["peak"]["value"][0][:23],row.get("new"))
        print(result["comparisons"])
