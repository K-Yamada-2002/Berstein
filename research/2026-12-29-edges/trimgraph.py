"""Finite high paths in subgraphs of the ordinary Hazel chart."""
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
from importlib.util import module_from_spec, spec_from_file_location

HERE = Path(__file__).resolve().parent
spec = spec_from_file_location("hazel_check",HERE.parent/"2026-12-25-unranked-four-guard/check.py")
guard = module_from_spec(spec)
spec.loader.exec_module(guard)
ADJ = guard.chart_data()

EDGES = [(i,d,j) for i,row in enumerate(ADJ) for d,j in enumerate(row,1) if j>=0]
U = frozenset(range(len(EDGES)))
B = [16]
for i in B:
    for j in ADJ[i][:2]:
        assert j>=0
        if j not in B:
            B.append(j)
BINARY = frozenset(x for x,(i,d,j) in enumerate(EDGES) if i in B and d<=2)
assert len(BINARY)==20
assert all(ADJ[j][1] in (-1,16) for i,d,j in EDGES if d==2)


def core(use):
    def reach(reverse):
        adj = defaultdict(list)
        for x in use:
            i,d,j = EDGES[x]
            adj[j if reverse else i].append(i if reverse else j)
        seen = [16]
        for v in seen:
            for w in adj[v]:
                if w not in seen:
                    seen.append(w)
        return set(seen)
    live = reach(False) & reach(True)
    return frozenset(x for x in use if EDGES[x][0] in live and EDGES[x][2] in live)


@lru_cache(None)
def values(word):
    a,b,c,d = 1,0,0,1
    for digit in word:
        a,b,c,d = b,a+b*digit,d,c+d*digit
    u = F(a+4*b,c+4*d)
    v = F(4*a+5*b,4*c+5*d)
    return min(u,v),max(u,v)


def components(use):
    """Internal edges of each nontrivial strong component, including loops."""
    vs={i for i,d,j in (EDGES[x] for x in use)}
    reach={i:{i} for i in range(34)}
    for x in use:
        i,d,j=EDGES[x]
        reach[i].add(j)
    for k in vs:
        for i in vs:
            if k in reach[i]:
                reach[i].update(reach[k])
    while vs:
        v=min(vs)
        s={i for i in reach[v] if v in reach[i]}
        vs-=s
        chunk=frozenset(x for x in use if EDGES[x][0] in s and EDGES[x][2] in s)
        if chunk:
            yield chunk


def short_cuts(h,start,protected,limit=10):
    adj = [defaultdict(list),defaultdict(list)]
    for x in sorted(start):
        i,d,j=EDGES[x]
        adj[0][i].append((d,j,x))
        adj[1][j].append((d,i,x))
    rows=set()
    def rec(edge,words,cut,k):
        low,hi=zip(*map(values,words))
        if sum(low)+3>h:
            rows.add(cut-protected)
            return
        if k==limit or sum(hi)+3<h:
            return
        u = int(hi[1]-low[1]>hi[0]-low[0])
        for d,j,x in adj[u][edge[u]]:
            newwords=list(words)
            newwords[u]+=(d,)
            newedge=list(edge)
            newedge[u]=j
            rec(newedge,newwords,cut|{x},k+1)
    for x in sorted(start):
        i,d,j=EDGES[x]
        if d==3:
            rec((j,i),[(),()],frozenset([x]),1)
    essential=[]
    for c in sorted(rows,key=lambda x:(len(x),sorted(x))):
        if not any(c>=r for r in essential):
            essential.append(c)
    return essential
