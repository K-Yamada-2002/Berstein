"""Determinize the left projection of the classified 4.1 paths."""
from contextlib import redirect_stdout
from fractions import Fraction as F
import importlib.util
from io import StringIO
from math import isqrt
import json
import os
from pathlib import Path
import runpy

from escape import margins, seams

SOURCE = Path(__file__).resolve().parents[1] / "2026-11-24-near-4p1"


def chart_data():
    # The older checker opens its helper module relative to its current directory.
    cwd = os.getcwd()
    try:
        os.chdir(SOURCE)
        spec = importlib.util.spec_from_file_location("complete",SOURCE/"verify-complete.py")
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        rules = json.loads((SOURCE/"necessary-complete.json").read_text())
        assert len(rules)==39 and set(rules)=={w[::-1] for w in rules}
        with redirect_stdout(StringIO()) as log:
            chart = mod.fiber.chart(rules)
            graph = mod.local_check(chart)
        chart_stats, local = map(json.loads,log.getvalue().splitlines())
        del local["bulk_upper"]  # approximate display only, asserted exactly by local_check
    finally:
        os.chdir(cwd)
    assert len(chart)==936 and len(graph)==875
    return mod.fiber, rules, chart, graph, dict(chart=chart_stats, local=local)


def classification():
    f, rules, chart, graph, stats = chart_data()
    stats["escape"] = margins(f,rules,chart)
    stats["splice"], seeds = seams(f,chart)
    entries = {i for i,u,v in seeds}
    assert len(entries)==127 and entries<=graph.keys()
    assert F(stats["escape"]["ban_margin"])>F(1,10**5)
    assert F(stats["splice"]["rejected_margin"])>F(1,10**5)
    assert F(stats["escape"]["residual"])>F(1,10**6)
    assert stats["splice"]["risky"]==0
    assert 480*10**6*4**26 < 10**25
    for side in (False,True):
        # Even before selecting the initial seeds, neither side can stall.
        live = set(chart)
        for steps in range(1,20):
            live = {i for i in live if any(j in live and left==side for j,d,left in chart[i])}
            if not live:
                break
        assert not live
        stats.setdefault("max_run",[]).append(steps-1)
    return graph, stats


def determinize(graph, with_roots=False):
    def closure(vertices):
        seen = set(vertices)
        stack = list(seen)
        while stack:
            for j,d,left in graph[stack.pop()]:
                if not left and j not in seen:
                    seen.add(j)
                    stack.append(j)
        return frozenset(seen)

    lookup = {}
    states = []

    def index(vertices):
        key = closure(vertices)
        if not key:
            return -1
        if key not in lookup:
            lookup[key] = len(states)
            states.append(key)
        return lookup[key]

    roots = {i:index([i]) for i in sorted(graph)}
    rows = []
    for x in states:
        row = tuple(index(j for i in x for j,d,left in graph[i] if left and d==k)
                    for k in "123")
        assert max(row)>=0
        rows.append(row)
        assert len(rows)<=10000

    labels = [0]*len(rows)
    while True:
        index_by_row = {}
        mapped = [tuple(labels[k] if k>=0 else -1 for k in row) for row in rows]
        new = [index_by_row.setdefault(row,len(index_by_row)) for row in mapped]
        if labels==new:
            break
        labels = new
    edges = list(index_by_row)
    for r,label in zip(rows,labels):
        assert tuple(labels[k] if k>=0 else -1 for k in r)==edges[label]
    if with_roots:
        return edges, {i:labels[k] for i,k in roots.items()}
    return edges, dict(subsets=len(states), max_size=max(map(len,states)), classes=len(edges))


def components(edges):
    remaining = set(range(len(edges)))
    reverse = [[] for _ in edges]
    for i,row in enumerate(edges):
        for t in row:
            if t>=0:
                reverse[t].append(i)

    def reachable(i,g):
        seen = {i}
        stack = [i]
        while stack:
            for t in g[stack.pop()]:
                if t>=0 and t not in seen:
                    seen.add(t)
                    stack.append(t)
        return seen

    groups = []
    while remaining:
        i = min(remaining)
        c = reachable(i,edges) & reachable(i,reverse)
        remaining -= c
        groups.append(sorted(c))
    return sorted(groups,key=len,reverse=True)


def loop_discriminants(edges):
    """Two even loops at the first recurrent vertex, in different quadratic fields."""
    out = {}
    for w in ("211221222112", "212331222112"):
        a,b,c,d = 1,0,0,1
        i = 0
        for e in map(int,w):
            i = edges[i][e-1]
            assert i >= 0
            a,b,c,d = b,a+b*e,d,c+d*e
        assert i==0 and a*d-b*c==1 and a+d>2
        out[w] = (a+d)**2-4
    x,y = out.values()
    assert all(isqrt(z)**2 != z for z in (x,y,x*y))
    return out


def core():
    graph, stats = classification()
    edges, info = determinize(graph)
    main,*outside = components(edges)
    assert len(main)==144 and len(outside)==35
    for (i,) in outside:
        assert i not in edges[i]
    # No outgoing edge of the recurrent component leaves it.
    inside = [[main.index(t) if t>=0 else -1 for t in edges[i]] for i in main]
    ready = set(range(len(edges)))
    for k in range(14):
        ready = {i for i,row in enumerate(edges) if any(t in ready for t in row[:2])}
    info["binary14"] = len(ready)
    for distance in range(len(edges)+1):
        if len(ready)==len(edges):
            break
        ready |= {i for i,row in enumerate(edges) if any(t in ready for t in row)}
    assert len(ready)==len(edges) and distance<=10
    info.update(max_to_binary=distance, core=len(main), outside=len(outside),
                core_edges=sum(t>=0 for row in inside for t in row))
    stats["projection"] = info
    stats["loops"] = loop_discriminants(inside)
    return inside, stats


def binary():
    with redirect_stdout(StringIO()):
        audit = runpy.run_path(str(SOURCE/"binary-exact-fiber-audit.py"))
    words = [u for u,v in audit["C"]]
    vertices = sorted({w[:k] for w in words for k in range(len(w))})
    assert vertices[0]==""
    def target(w):
        if w in words:
            return 0
        return vertices.index(w) if w in vertices else -1
    edges = [[target(w+d) for d in "12"]+[-1] for w in vertices]
    assert len(components(edges))==1
    return edges, dict(words=words, states=len(edges))
