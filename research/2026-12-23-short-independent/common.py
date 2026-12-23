from fractions import Fraction as F
from collections import deque
from functools import lru_cache
@lru_cache(None)
def box(w):
    a,b=F(1,4),F(4,5)
    for d in w[::-1]:a,b=1/(int(d)+b),1/(int(d)+a)
    return a,b
def guard(bans,t):
    stack=[("","")]
    n=0; mx=F(0);depth=0
    while stack:
        l,r=stack.pop();n+=1
        a,b=box(l);c,d=box(r)
        upper=3+b+d
        if upper<t:mx=max(mx,upper);continue
        if len(l)+len(r)>100:raise RuntimeError((l,r,upper))
        depth=max(depth,len(l)+len(r))
        left=b-a>=d-c
        for k in "123":
            s,v=(l+k,r) if left else (l,r+k)
            full=s[::-1]+"3"+v
            if not any(w in full for w in bans):stack.append((s,v))
    assert 2+2*F(4,5)<t
    return dict(nodes=n,largest_upper=str(mx),depth=depth)
def graph(bans):
    P=set(w[:k] for w in bans for k in range(len(w)))
    E={}
    for p in P:
        E[p]={}
        for a in "123":
            v=p+a
            if any(v.endswith(w) for w in bans):continue
            E[p][a]=max((w for w in P if v.endswith(w)),key=len)
    # two-sided live states: repeated removal of zero indegree/outdegree
    live=set(E)
    while True:
        targets={v for p in live for v in E[p].values() if v in live}
        after={p for p in live&targets if any(v in live for v in E[p].values())}
        if after==live:break
        live=after
    assert live
    def reach(seed,edge):
        q=deque([seed]);seen={seed}
        while q:
            for v in edge[q.popleft()]:
                if v not in seen:seen.add(v);q.append(v)
        return seen
    f={p:{v for v in E[p].values() if v in live} for p in live}
    b={p:{v for v in live if p in f[v]} for p in live}
    seed=next(iter(live));scc=reach(seed,f)==reach(seed,b)==live
    return E,live,scc
def admits(E,live,w):
    active=set(live)
    for a in w:active={E[p][a] for p in active if a in E[p] and E[p][a] in live}
    return bool(active)
