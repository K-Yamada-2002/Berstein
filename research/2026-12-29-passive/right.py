"""Check the lower bounds for high marks and construct the upper endpoints."""
from models import CASES, F, Graph, HERE, J, bounds, eight, extremal, json, nearest, segments

BRIDGES = {"passive43":("121331213","1133"), "pair43":("12131131213","113212")}


def relaxed(name,k,b,t):
    cuts = []
    if name not in ("pair43",):
        cuts = (HERE/(name+".txt")).read_text().splitlines()
    for w in cuts:
        assert set(w)<=set("123")
        assert any(3+J(w[:j][::-1])[0]+J(w[j+1:])[0]>t for j,d in enumerate(w) if d=="3")
    return Graph(k,b,cuts),cuts


def mass(v):
    return bounds(v,v)


def outer(G,w,head,right):
    # Read the full central block w (including both 3s).
    # On one fixed side require the first digits head.
    answer = []
    for i in sorted(G.live):
        a = ~i if right else i
        u = G.states({a},w)
        if not u:
            continue
        z = G.states({~a},head)
        if z:
            v = extremal(G,z,head,True)
            answer.append((*mass(v),v))
    l,h,v = min(answer)
    assert all(a>h or eight.same((v,v),(z,z)) for a,b,z in answer)
    return v


def barrier(name,k,b,q,t):
    H,bad = relaxed(name,k,b,t)
    result = dict(cuts=len(bad),states=len(H.live),edges=len(H.edges))
    if name not in BRIDGES:
        count,leaves = segments(H,q)
        a,c,arms = nearest(H,leaves,True)
        assert q<a<c<t
        return result|dict(nodes=count,leaves=len(leaves)),arms,[0]
    w,head = BRIDGES[name]
    assert w[-1]=="3" and w[:-1]==w[-2::-1] and len(w)%2==1
    symmetric = name=="pair43"

    def match(x,y):
        return ((x.startswith(head) and y.startswith(w)) or
                (y.startswith(head) and x.startswith(w if symmetric else w+head)))

    nodes,leaves = segments(H,q,(t,match))
    assert leaves and all(match(x,y) for i,x,y,s,ok in leaves)
    a = outer(H,"3"+w,head,False)
    if symmetric:
        c = outer(H,"3"+w,head,True)
        assert eight.same((a,a),(c,c))
    pair = a,(w+a[0],a[1])
    result.update(nodes=nodes,leaves=[[x,y] for i,x,y,s,ok in leaves],
                  bridge=w,head=head,both=symmetric)
    return result,pair,[0,len(w)]


def connect(G,pair,sites,words):
    # At the two ends the word is already inside the low component.
    # Test one loop on either end and every high-word completion
    # inside the connecting block, including completions near the joins.
    (x,p),(y,r) = pair
    m = max(map(len,words))
    copies = m+1
    a = (x+p*copies)[::-1]
    z = a+"3"+y+r*copies
    assert all(len(s)%2==1 and s[len(s)//2]=="3" for s in words)
    violations = sorted((j+len(s)-1,j+len(s)//2-len(a)) for j in range(len(z))
                        for s in words if z.startswith(s,j))
    assert sorted({i for j,i in violations})==sites
    assert len(violations)==len(sites)
    core = G.core()
    for i in sorted(core):
        if G.run(i,p[::-1])[0]!=i:
            continue
        j,errors = G.run(i,z,True)
        if j not in core or G.run(j,r)[0]!=j:
            continue
        assert errors==[e for e,v in violations]
        return dict(loops=[i,j],copies=copies,span=len(z),peaks=sites)
    raise AssertionError("no safe joins")


def data(case):
    name,k,b,q,t,words = case
    assert not any(w.endswith(z) for w in words for i,z in b)
    graph = Graph(k,b,words)
    (l,h),left = graph.ceiling()
    (_,u),secondary = graph.ceiling(graph.core())
    assert eight.same(left,secondary)
    proof,right,sites = barrier(name,k,b,q,t)
    a,c = bounds(*right)
    assert 4<l<h<q<a<c<t
    join = connect(graph,right,sites,words)
    return dict(name=name,active_limit=k,additional=b,cut=str(q),test=str(t),
                low_graph=[len(graph.live),len(graph.edges),len(graph.core())],
                left=left,below=eight.interval(l,h),right=right,above=eight.interval(a,c),
                proof=proof,join=join)


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    print(json.dumps([data(z) for z in CASES],indent=2))
