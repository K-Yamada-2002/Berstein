"""Build the marked arm graphs from the two earlier entrance lists.

Only the predecessor replays need to establish the equality and height tests.
"""
from collections import deque
from hashlib import sha256
from math import gcd
from pathlib import Path
import json
import sys

if not __debug__:
    raise SystemExit("Assertions required")
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent/"2026-12-28-double-430"))
from arms import Q41, Q43, both, chart, entrances, g


def deterministic(fwd):
    # Follow arbitrarily many empty emissions before the next visible digit.
    subsets = [frozenset([-1])]
    ids = {subsets[0]:0}
    transition = []
    for state in subsets:
        parts = [set(),set(),set()]
        for a,j in g.expand(fwd,state,1):
            parts[int(a)-1].add(j)
        row = []
        for part in map(frozenset,parts):
            if not part:
                row.append(-1)
                continue
            if part not in ids:
                ids[part] = len(subsets)
                subsets.append(part)
            row.append(ids[part])
        assert max(row)>=0
        transition.append(row)

    classes = [0]*len(transition)
    depth = 0
    while True:
        index = {}
        new = []
        for row in transition:
            label = tuple(-1 if j<0 else classes[j] for j in row)
            new.append(index.setdefault(label,len(index)))
        if new==classes:
            break
        classes = new
        depth += 1
    assert classes[0]==0
    return list(index), len(subsets), depth


def topology(rows):
    graph = {i: {j for j in row if j>=0} for i,row in enumerate(rows)}
    live = set(graph)
    stages = 0
    while True:
        new = {j for i in live for j in graph[i]}
        assert new <= live
        if new == live:
            break
        stages += 1
        live = new
    assert live and all(graph[i] <= live for i in live)
    root = min(live)

    def distances(adj):
        depth = {root:0}
        queue = deque([root])
        while queue:
            i = queue.popleft()
            for j in adj[i]:
                if j not in depth:
                    depth[j] = 1+depth[i]
                    queue.append(j)
        assert depth.keys()==live
        return depth
    rev = {i:set() for i in live}
    for i in live:
        for j in graph[i]:
            rev[j].add(i)
    inward = distances(rev)
    outward = distances(graph)
    period = gcd(*(1+outward[i]-outward[j] for i in live for j in graph[i]))
    assert period==1 and any(len(graph[i])>=2 for i in live)
    edges = sum(j>=0 for i in live for j in rows[i])
    return dict(first_core=root, core_size=len(live), core_edges=edges,
                in_radius=max(inward.values()), out_radius=max(outward.values()),
                period=period, depth_to_core=stages)


def derive(q):
    t = chart(q,marked=True)
    assert len(t.parts)==1
    entries,_ = entrances(t,q)
    fwd,_ = both(t,entries)
    assert g.runs(fwd,0)<12
    rows,size,n = deterministic(fwd)
    proof = topology(rows)
    return dict(entries=len(entries), original=len(fwd), subsets=size,
                states=len(rows), edges=sum(j>=0 for row in rows for j in row),
                refinement_depth=n, digest=sha256(json.dumps(rows).encode()).hexdigest(),
                **proof)


if __name__=="__main__":
    print(json.dumps({str(q):derive(q) for q in (Q41,Q43)},sort_keys=True,indent=2))
