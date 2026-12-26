#!/usr/bin/env python3
"""Independent suffix graph, simultaneous edge trimming, Moore refinement.

Check exact language equality; no use of product queue or Hopcroft inverse splitting.
"""
import json,sys,itertools

def prune(g):
    E={(s,d,v) for s,row in enumerate(g) for d,v in enumerate(row) if v>=0}
    while True:
        past={v for s,d,v in E}; future={s for s,d,v in E}
        N={e for e in E if e[0] in past and e[2] in future}
        if E==N:break
        E=N
    active=sorted(past&future);i={s:k for k,s in enumerate(active)}
    h=[[-1]*3 for _ in active]
    for s,d,v in E:h[i[s]][d]=i[v]
    return h

def recurrent(g):
    # Independent reachability criterion: u->v belongs to a cycle iff
    # v can reach u. Exact finite BFS from every vertex (small fixtures).
    reach=[]
    for s in range(len(g)):
        z={s};todo=[s]
        for u in todo:
            for v in g[u]:
                if v>=0 and v not in z:z.add(v);todo.append(v)
        reach.append(z)
    return prune([[v if v>=0 and s in reach[v] else -1 for v in row] for s,row in enumerate(g)])

def suffix(B):
    S=sorted({''}|{w[:r] for w in B for r in range(1,len(w))})
    idx={s:k for k,s in enumerate(S)};g=[[-1]*3 for _ in S]
    for i,s in enumerate(S):
        for d,a in enumerate('123'):
            v=s+a
            if not any(v.endswith(w) for w in B):
                g[i][d]=idx[max((p for p in S if v.endswith(p)),key=len)]
    return prune(g)

def classes(g):
    n=len(g)
    # Add a rejecting sink to complete partial automaton.
    g=[[n if x<0 else x for x in row] for row in g]+[[n]*3]
    c=[0]*n+[1]
    while True:
        sig=[(int(s==n),*(c[v] for v in row)) for s,row in enumerate(g)]
        vals={x:k for k,x in enumerate(sorted(set(sig)))}
        nc=[vals[x] for x in sig]
        # successive Moore partitions refine; equality of cardinality is enough
        if len(set(c))==len(vals):return nc
        c=nc

def equal(g,h):
    k=len(g)
    c=classes(g+[[x+k if x>=0 else -1 for x in row] for row in h])
    return set(c[:k])==set(c[k:-1])

cnt=0;wide=0;empty=0;random=0;maxliteral=0;maxq=0
for line in open(sys.argv[1]):
    r=json.loads(line);q=r['quotient'];kind=r['kind']
    if kind=='partial':
        g=prune(r['g']);assert g==r['pruned'];random+=1
    else:
        g=suffix(r['bans']);assert equal(g,r['literal']);cnt+=1
    assert equal(g,q)
    if "recurrent" in r:assert equal(recurrent(g),r["recurrent"])
    assert len(set(classes(q)[:-1]))==len(q)
    maxliteral=max(maxliteral,len(g));maxq=max(maxq,len(q))
    wide+=int(len(q)<len(g));empty+=int(not q)
print(json.dumps(dict(random_partial=random,ban_batches=cnt,compression_cases=wide,empty=empty,max_literal=maxliteral,max_quotient=maxq)))
