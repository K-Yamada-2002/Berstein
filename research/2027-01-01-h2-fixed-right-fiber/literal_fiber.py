"""Self-contained literal 33-ban H2 fixed-right fiber exclusion.
No old rank table, chart, normalized coordinate, or floating computation.
The interval is a genuine gap of a two-cylinder fiber only."""
from fractions import Fraction as F
from functools import lru_cache
from collections import deque
from pathlib import Path
from hashlib import sha256
import json
root=Path(__file__).resolve().parent
data=json.load(open(root/'language.json'))
bans=sorted(set(data['bans']+data['extra']))
assert len(bans)==33
prefix=sorted({w[:k]for w in bans for k in range(len(w))},key=lambda s:(-len(s),s))
@lru_cache(None)
def step(s,d):
    t=s+str(d)
    if any(t.endswith(w)for w in bans):return None
    return next(w for w in prefix if t.endswith(w))
def read(w):
    s=''
    for d in w:
        s=step(s,int(d))
        assert s is not None
    return s
left_root='1231'
left_parent='123122113331321'
right='111111231222312113'
seeds=[read(left_root),read(left_parent),read(right)]
# Enumerate complete reachable literal suffix graph; repeatedly remove
# dead states. Every infinite legal tail stays in the remaining live graph.
V=set(seeds);todo=deque(V)
while todo:
    s=todo.popleft()
    for d in (1,2,3):
        u=step(s,d)
        if u is not None and u not in V:
            V.add(u);todo.append(u)
live=V.copy()
while True:
    nxt={s for s in live if any(step(s,d) in live for d in (1,2,3))}
    if nxt==live:break
    live=nxt
assert set(seeds)<=live
edges={s:tuple((d,u)for d in (1,2,3)if (u:=step(s,d)) in live)for s in live}
# Exact outward interval recurrence on a 10^80 grid. For every legal
# infinite continuation x at state s, x = 1/(d+y), with y in child hull.
Q=10**80
lo={s:0 for s in live};hi={s:Q for s in live}
for k in range(100):
    lo,hi=({s:min(Q*Q//(d*Q+hi[u])for d,u in es)for s,es in edges.items()},
           {s:max((Q*Q+d*Q+lo[u]-1)//(d*Q+lo[u])for d,u in es)for s,es in edges.items()})
assert all(0<=lo[s]<=hi[s]<=Q for s in live)
# Track exact continued-fraction matrices. If f=(a x+b)/(c x+d),
# appending digit k replaces (a,b,c,d) by (b,a+kb,d,c+kd).
def append(M,k):
    a,b,c,d=M
    return b,a+k*b,d,c+k*d
def matrix(w):
    M=1,0,0,1
    for d in map(int,w):M=append(M,d)
    return M
@lru_cache(None)
def hull(s,M):
    a,b,c,d=M
    x,y=sorted(F(a*t+b*Q,c*t+d*Q)for t in (lo[s],hi[s]))
    return x,y
I=(F('4.31161631615486877496')-3,F('4.31161631615486877504')-3)
def exclude(left):
    X=(read(left),matrix(left));Y=(read(right),matrix(right))
    stack=[(X,Y,0)];nodes=pruned=max_depth=0;gap=None
    trace=sha256()
    while stack:
        X,Y,k=stack.pop();nodes+=1;max_depth=max(max_depth,k)
        assert nodes<=200000 and k<=100
        a,b=hull(*X);c,d=hull(*Y)
        L,H=a+c,b+d
        trace.update(repr((X,Y,k,L,H)).encode())
        if H<I[0] or I[1]<L:
            pruned+=1
            m=max(I[0]-H,L-I[1]);gap=m if gap is None else min(gap,m)
            continue
        # Every legal infinite continuation belongs to a child on this
        # axis. Structural prune is valid without rank or width balance.
        swap=(b-a)<(d-c)
        U=Y if swap else X
        for z,s in edges[U[0]]:
            T=(s,append(U[1],z));stack.append((X,T,k+1)if swap else(T,Y,k+1))
    assert gap is not None and gap>0
    return dict(left=left,right=right,nodes=nodes,pruned=pruned,max_depth=max_depth,absolute_margin=str(gap),trace_sha256=trace.hexdigest())
print(json.dumps(dict(literal_bans=len(bans),reachable_vertices=len(V),live_vertices=len(live),edges=sum(map(len,edges.values())),
    target_interval=['4.31161631615486877496','4.31161631615486877504'],
    fixed_parent=exclude(left_parent),free_left_root=exclude(left_root)),
    indent=2))
