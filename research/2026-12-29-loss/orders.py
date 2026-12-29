"""The joint digit clock on the two marked charts."""
import sys
from pathlib import Path
from fractions import Fraction as F
from hashlib import sha256
from math import gcd
import json

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/"2026-12-28-double-430"))
from arms import chart, entrances, Q41, Q43, g

if not __debug__:
    raise SystemExit("enable assertions")

BOUNDS = {Q41:("0.65089408","0.65089529"), Q43:("0.68258142","0.68258398")}


def data(q):
    t = chart(q,marked=True)
    roots,removed = entrances(t,q)
    graph = t.fwd
    assert set(graph)==t.main and len(t.parts)==1
    assert (len(roots),len(graph),g.edges(graph)) == (
        (202,875,1023) if q==Q41 else (38,4794,6040))
    run = 2 if q==Q41 else 3
    assert g.runs(graph,0)==g.runs(graph,1)==run
    dist = {min(graph):0}
    queue = list(dist)
    p = 0
    for i in queue:
        row = graph[i]
        assert row and len({s for d,s,j in row})==1
        assert len(row)==len({d for d,s,j in row})
        for d,s,j in row:
            assert s in (0,1) and d in "123"
            if j not in dist:
                dist[j] = dist[i]+1
                queue.append(j)
            p = gcd(p,1+dist[i]-dist[j])
    assert len(dist)==len(graph) and p>0
    assert g.reach(g.reverse(graph),queue[0])==set(graph)
    assert any(len(row)>1 for row in graph.values())
    binary = g.trim({i:[e for e in row if e[0] in "12"] for i,row in graph.items()})
    assert binary
    v = {i:0 for i in queue}
    while True:
        table = {}
        w = {}
        for i in queue:
            r = tuple(sorted((int(d)*int(s),v[j]) for d,s,j in graph[i]))
            w[i] = table.setdefault(r,len(table))
        if w==v:
            break
        v = w
    rows = list(table)
    assert all(rows[v[i]]==tuple(sorted((int(d)*int(s),v[j]) for d,s,j in graph[i]))
               for i in queue)
    return rows,dict(accepted=len(roots),removed=removed,vertices=len(graph),edges=g.edges(graph),
                     max_run=run,binary=len(binary),period=p,reduced=len(rows),arcs=sum(map(len,rows)),
                     sha256=sha256(json.dumps(rows).encode()).hexdigest())
