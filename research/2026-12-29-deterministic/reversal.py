"""Reversal and two parities for the recurrent one-arm languages."""
from collections import defaultdict
from functools import lru_cache
from hashlib import sha256
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/"2026-12-29-loss"))
import orders


def invert(graph):
    result = [[] for _ in graph]
    for i,row in enumerate(graph):
        for a,j in row:
            assert 0<=a<=3
            result[j].append((a,i))
    return result


def project(graph):
    # Zero-labelled edges emit on the other arm.
    @lru_cache(None)
    def expand(i):
        out = [set() for _ in range(3)]
        for d,j in graph[i]:
            if d:
                out[d-1].add(j)
            else:
                for a,u in zip(out,expand(j)):
                    a.update(u)
        return tuple(frozenset(a) for a in out)
    return [expand(i) for i in range(len(graph))]


def step(graph,states,d):
    return frozenset().union(*(graph[t][d] for t in states))


def compare(graph):
    normal,inverse = project(graph),project(invert(graph))
    start = frozenset(range(len(normal)))
    walk = [(start,start,0)]
    idx = {(start,start):0}
    rows = []
    for a,b,length in walk:
        row = []
        for d in range(3):
            x,y = step(normal,a,d),step(inverse,b,d)
            assert bool(x)==bool(y)
            if not x:
                row.append(-1)
                continue
            if (x,y) not in idx:
                idx[x,y] = len(walk)
                walk.append((x,y,length+1))
            row.append(idx[x,y])
        rows.append(row)
        assert len(walk)<=16384
    return dict(states=len(rows),max_distance=walk[-1][2],
                digest=sha256(json.dumps(rows).encode()).hexdigest())


def access(graph,root):
    # Every word emitted at this state after a fixed accepted entrance
    # can be completed, and the parity of access to any vertex is free.
    dist = {(root,0):0}
    walk = [(root,0)]
    for i,b in walk:
        for d,j in graph[i]:
            nxt = j,b^int(d!=0)
            if nxt not in dist:
                dist[nxt] = dist[i,b]+1
                walk.append(nxt)
    assert len(dist)==2*len(graph)

    def loops():
        # Find three distinct words of equal length on loops at root,
        # then check those same words in the reversed graph.
        rows = project(graph)
        state = {root:[""]}
        for k in range(1,101):
            nxt = defaultdict(list)
            for v,words in state.items():
                for a,targets in enumerate(rows[v],1):
                    for j in targets:
                        if len(nxt[j])==3:
                            continue
                        for t in words:
                            w = t+str(a)
                            if w not in nxt[j]:
                                nxt[j].append(w)
                                if len(nxt[j])==3:
                                    break
            if len(nxt[root])>=3:
                return list(nxt[root])
            state = nxt
        raise AssertionError("loops")

    z = loops()
    normal = project(graph)
    reverse = project(invert(graph))
    for w in z:
        for rows,word in [(normal,w),(reverse,w[::-1])]:
            state = {root}
            for d in word:
                state = step(rows,state,int(d)-1)
            # A reversed return may finish with silent digits.
            close = set(state)
            todo = list(close)
            edges = graph if rows is normal else invert(graph)
            for i in todo:
                for a,j in edges[i]:
                    if not a and j not in close:
                        close.add(j)
                        todo.append(j)
            assert root in close
    return dict(max_access=max(dist.values()),loops=z)


def verify(q):
    model = orders.chart(q,marked=True)
    entries,_ = orders.entrances(model,q)
    f = model.fwd
    anchor = 246 if q==orders.Q41 else 313
    start = next(x for i,(_,x) in entries if i==anchor)
    assert len(f)==(875 if q==orders.Q41 else 4794)
    assert set(f)==model.main and len(model.parts)==1
    assert orders.g.runs(f,0)<=3
    vertices = sorted(f)
    ix = {v:i for i,v in enumerate(vertices)}
    graph = [[(s*int(d),ix[j]) for d,s,j in f[i]] for i in vertices]
    full = compare(graph)
    reduced,info = orders.data(q)
    alt = compare(reduced)
    assert alt["states"]==(610 if q==orders.Q41 else 3294)
    return dict(anchor=anchor,entrance=start,source=info["sha256"],full=full,
                reduced=alt,paths=access(graph,ix[anchor]))


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    print(json.dumps({str(q):verify(q) for q in orders.BOUNDS},indent=2))
