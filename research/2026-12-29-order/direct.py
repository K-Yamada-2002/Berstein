"""Check the winning shifts on full word graphs, without suffix compression."""
from itertools import product
from models import (F, Q, BELOW, CUT, choice, poly, graph, HERE)
import residual

Z = 10**30


def words(n,bans):
    edges = {"".join(u) for u in product("123",repeat=n)}
    edges = {u for u in edges if not any(x in u for x in bans)}
    while True:
        live = {u[:-1] for u in edges}&{u[1:] for u in edges}
        nxt = {u for u in edges if u[:-1] in live and u[1:] in live}
        if edges==nxt:
            return edges
        edges = nxt


def bounds(graph):
    assert graph and all(graph)
    seen = {0}
    todo = [0]
    for i in todo:
        for d,j in graph[i]:
            if j not in seen:
                seen.add(j)
                todo.append(j)
    assert len(seen)==len(graph)
    # Upper enclosure for the maximum and lower enclosure for
    # the minimum. A second pair gives the opposite directions.
    ranges = [(0,Z,Z,0)]*len(graph)
    for k in range(69):
        ans = []
        for row in graph:
            a,b,c,d = Z,0,Z,0
            for z,j in row:
                l,u,r,s = ranges[j]
                a = min(a,Z*Z//(z+u))
                b = max(b,-(-(Z*Z)//(z+l)))
                c = min(c,-(-(Z*Z)//(z+s)))
                d = max(d,Z*Z//(z+r))
            assert a<=c and d<=b
            ans.append((a,b,c,d))
        ranges = ans
    return ranges


def check(k,info):
    n = 9 if k=="S" else k
    use = words(n,choice(k))
    assert use==words(n,info["bans"])
    if k==9:
        assert use!={w[::-1] for w in use}
    else:
        assert use=={w[::-1] for w in use}
    idx = {u:i for i,u in enumerate(sorted({w[:-1] for w in use}))}
    a,b = [[] for _ in idx],[[] for _ in idx]
    edges = [(idx[w[:-1]],Z*int(w[-1]),idx[w[1:]]) for w in sorted(use)]
    for i,t,j in edges:
        a[i].append((t,j))
        b[j].append((t,i))
    f,g = bounds(a),bounds(b)
    lo = max(t+f[j][3]+g[i][3] for i,t,j in edges)
    hi = max(t+f[j][1]+g[i][1] for i,t,j in edges)
    assert info["height_floor_18"]*10**12<lo<=hi<(info["height_floor_18"]+1)*10**12
    rows = graph(choice(k))
    margins = [residual.recompute(rows,info[d]) for d in ("lower","upper")]
    return dict(vertices=len(idx),edges=len(use),lo=str(lo),hi=str(hi),margins=margins)
