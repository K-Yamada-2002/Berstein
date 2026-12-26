#!/usr/bin/env python3
"""Independent exact reconstruction of the full 4.1 marked equality fiber.

Only input: list of 39 local forbidden words from the old independent study.
No imported graph, checker, projected adjacency, or serialized certificate.
"""
from collections import deque, defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import gcd
from pathlib import Path
import json,sys

J=(F(2637,10000),F(3957,5000)); cap=F(41,10); safe=F(4099131,10**6)
R=set(json.loads(Path(sys.argv[1]).read_text()))
assert len(R)==39 and R=={w[::-1] for w in R}
digits='123'
def digit(k):return (0,1,1,int(k))
def mult(a,b):
    return tuple(a[2*i]*b[j]+a[2*i+1]*b[2+j] for i in range(2) for j in range(2))
def inv(a):return (a[3],-a[1],-a[2],a[0])
def det(a):return a[0]*a[3]-a[1]*a[2]
def act(a,x):return (a[0]*x+a[1])/(a[2]*x+a[3])
def normal(a):
    g=gcd(*a)*(1 if next(x for x in a if x)!=-abs(next(x for x in a if x)) else -1)
    return tuple(x//g for x in a)
@lru_cache(None)
def matrix(w):
    if not w:return (1,0,0,1)
    return mult(matrix(w[:-1]),digit(w[-1]))
@lru_cache(None)
def hull(w):
    a=matrix(w);return tuple(sorted(act(a,x) for x in J))
for k in digits:
    lo,hi=hull(k)
    assert J[0]<=lo<hi<=J[1]
def window_height(w,j):
    assert w[j]=='3'
    lo,hi=hull(w[:j][::-1]);L,H=hull(w[j+1:])
    return 3+lo+L,3+hi+H
ban_slack=min(max(window_height(w,j)[0] for j,c in enumerate(w) if c=='3')-cap for w in R)
assert ban_slack>F(1,10**5)
# Actual proper-prefix automaton: all prefixes sorted by length,
# longest suffix after a digit, and an explicit legal-factor test.
P=sorted({''}|{w[:i] for w in R for i in range(1,len(w))})
@lru_cache(None)
def advance(p,k):
    w=p+k
    if any(r in w for r in R):return None
    return max((z for z in P if w.endswith(z)),key=len)
live=set(P)
while True:
    keep={p for p in live if any(advance(p,k) in live for k in digits)}
    if keep==live:break
    live=keep
D={p:{k:advance(p,k) for k in digits if advance(p,k) in live} for p in live}
@lru_cache(None)
def outer(p,lower):
    w=''
    for i in range(48):
        choices=D[p]
        k=(max if (i%2==0)==lower else min)(choices)
        w+=k;p=choices[k]
    return hull(w)[0 if lower else 1]
H={p:(outer(p,True),outer(p,False)) for p in live}

# Feasible x interval as a sign-crossing set of two affine expressions
# (not evaluation / inverse-image of the fractional map).
@lru_cache(None)
def feasible(p,q,m):
    a,b,c,d=m
    xlo,xhi=H[p]; ylo,yhi=H[q]
    A=c*ylo-a;B=d*ylo-b
    C=c*yhi-a;E=d*yhi-b
    cuts={xlo,xhi}
    for u,v in ((A,B),(C,E)):
        if u and xlo<-v/u<xhi:cuts.add(-v/u)
    X=sorted(cuts)
    def has(x):return (A*x+B)*(C*x+E)<=0
    pieces=[(x,x) for x in X if has(x)]
    pieces += [(x,y) for x,y in zip(X,X[1:]) if has((x+y)/2)]
    if not pieces:return None
    pieces.sort()
    left,right=pieces[0]
    for l,r in pieces:
        assert l<=right
        right=max(right,r)
    x=(left+right)/2
    assert c*x+d!=0 and has(x)
    return abs(det(m))>=(c*x+d)**2 # True means read left

start=('', '', normal((-10,11,0,10)))
V=[start];ids={start:0};edges=[]
for p,q,m in V:
    side=feasible(p,q,m);assert side is not None
    row=[]
    for k in D[p if side else q]:
        z=(D[p][k],q,normal(mult(m,digit(k)))) if side else (p,D[q][k],normal(mult(inv(digit(k)),m)))
        if feasible(*z) is None:continue
        if z not in ids:
            ids[z]=len(V);V.append(z)
            assert len(V)<=3000
        row.append((k,side,ids[z]))
    edges.append(row)
assert len(V)==1210 and sum(map(len,edges))==1392
assert all(abs(det(m))==100 for _,_,m in V)
maxcoeff=max(abs(a) for _,_,m in V for a in m)
assert maxcoeff==30
active=set(range(len(V)))
while True:
    nxt={i for i in active if any(j in active for _,_,j in edges[i])}
    if nxt==active:break
    active=nxt
G={i:tuple((k,s,j) for k,s,j in edges[i] if j in active) for i in active}
assert 0 in G and len(G)==936
runs=[]
for side in (False,True):
    nodes=set(G);run=0
    while nodes:
        nodes={i for i in nodes if any(s==side and j in nodes for _,s,j in G[i])}
        if nodes:run+=1
        assert run<=2
    runs.append(run)
assert runs==[2,2]

# Missing-edge residual independently checked by subdivision, using
# more conservative complete-factor transition (not restricting future
# states to the original projection's live hulls).
@lru_cache(None)
def residual(m,xw,yw):
    a,b,c,d=m
    four=[(c*x+d)*y-(a*x+b) for x in hull(xw) for y in hull(yw)]
    return max(min(four),-max(four))
n_missing=n_boxes=depth=0;min_residual=F(10**9)
for i,row in G.items():
    p,q,m=V[i]
    side=feasible(p,q,m)
    recorded={k for k,_,_ in row}
    for k in digits:
        nxt=advance(p if side else q,k)
        if nxt is None or k in recorded:continue
        n_missing+=1
        stack=[(nxt,q,k,'') if side else (p,nxt,'',k)]
        while stack:
            a,b,xw,yw=stack.pop();n_boxes+=1
            depth=max(depth,len(xw)+len(yw))
            assert depth<=42 and n_boxes<=500000
            r=residual(m,xw,yw)
            if r>0:
                min_residual=min(min_residual,r);continue
            # Split larger physical CF diameter. Order is independent.
            X=hull(xw);Y=hull(yw)
            if X[1]-X[0]>Y[1]-Y[0]:
                stack.extend((advance(a,k),b,xw+k,yw) for k in digits if advance(a,k) is not None)
            else:
                stack.extend((a,advance(b,k),xw,yw+k) for k in digits if advance(b,k) is not None)
assert n_missing==1544 and min_residual>F(1,10**6)

# Enumerate all bulk radius-7 windows on either outward stream from
# the complete live graph, with epsilon-closure on the other stream.
def closure(G,side,S):
    out=set(S);pending=list(S)
    while pending:
        for _,s,j in G[pending.pop()]:
            if s!=side and j not in out:
                out.add(j);pending.append(j)
    return frozenset(out)
def nextword(G,side,S,k):
    return closure(G,side,{j for i in S for d,s,j in G[i] if s==side and d==k})
bulk=[]
for side in (False,True):
    states={'':frozenset(G)}
    for n in range(15):
        expanded={}
        for w,S in states.items():
            for k in ('3' if n==7 else digits):
                target=nextword(G,side,S,k)
                if target:expanded[w+k]=target
        states=expanded
    assert len(states)==1605
    peak=max(window_height(w,7)[1] for w in states)
    assert peak<safe
    bulk.append(str(peak))

# First entrance with >=14 digits on each arm. Recheck all near-center
# windows, including all independent mixes of accepted initial stems.
seeds=[];stack=[(0,'','')]
while stack:
    i,u,v=stack.pop()
    if min(len(u),len(v))>=14:seeds.append((i,u,v));continue
    stack.extend((j,u+k if s else u,v if s else v+k) for k,s,j in G[i])
    assert len(seeds)+len(stack)<10000
assert len(seeds)==206
def seam(u,v):
    w=u[:14][::-1]+'3'+v[:14]
    bounds=[window_height(w[j-7:j+8],7) for j in range(7,22) if j!=14 and w[j]=='3']
    return max([F(18,5)]+[l for l,h in bounds]),max([F(18,5)]+[h for l,h in bounds])
ok=[];rejected=[]
for i,u,v in seeds:
    lo,hi=seam(u,v)
    if lo>cap:rejected.append(lo-cap)
    else:
        assert hi<safe
        ok.append((i,u,v))
assert len(ok)==202 and len(rejected)==4 and min(rejected)>F(1,10**5)
peak=max(seam(u,v)[1] for _,u,_ in ok for _,_,v in ok)
assert peak<safe
roots={i for i,_,_ in ok}; assert len(roots)==127
reach=set(roots);pending=list(reach)
while pending:
    for _,_,j in G[pending.pop()]:
        if j not in reach:reach.add(j);pending.append(j)
assert len(reach)==875
accepted={i:G[i] for i in reach}

# Independent subset construction for projection; then minimize by
# equivalence of all allowed finite label words.
projected=[];lookup={}
def add(S):
    if not S:return -1
    if S not in lookup:lookup[S]=len(projected);projected.append(S)
    return lookup[S]
for i in sorted(accepted):
    add(closure(accepted,True,{i}))
T=[]
for S in projected:
    T.append(tuple(add(nextword(accepted,True,S,k)) for k in digits))
assert len(T)==878 and max(map(len,projected))==4
classes=[0]*len(T)
while True:
    sig=[tuple(-1 if j<0 else classes[j] for j in row) for row in T]
    table={};new=[]
    for z in sig:
        if z not in table:table[z]=len(table)
        new.append(table[z])
    if new==classes:break
    classes=new
T=list(table)
assert len(T)==179
# Reachability-based SCC computation, independent of old projection order.
def reachable(i):
    found={i};stack=[i]
    while stack:
        for j in T[stack.pop()]:
            if j>=0 and j not in found:found.add(j);stack.append(j)
    return found
C=[reachable(i) for i in range(len(T))];nodes=set(range(len(T)));scc=[]
while nodes:
    i=min(nodes);B={j for j in C[i] if i in C[j]};nodes-=B;scc.append(B)
main=max(scc,key=len)
assert len(main)==144 and sum(len(B)!=1 for B in scc)==1
assert all(i in main or i not in T[i] for i in range(len(T)))
assert all(j<0 or j in main for i in main for j in T[i])
assert sum(j>=0 for i in main for j in T[i])==199
ready=set(range(len(T)))
for _ in range(14):ready={i for i,row in enumerate(T) if any(j in ready for j in row[:2])}
assert len(ready)==113
distance=0
while len(ready)<len(T):
    ready|={i for i,row in enumerate(T) if any(j in ready for j in row)}
    distance+=1
    assert distance<=10
assert distance==10

renumber={i:n for n,i in enumerate(sorted(main))}
core_rows=[[renumber[j] if j>=0 else -1 for j in T[i]] for i in sorted(main)]
print(json.dumps(dict(core_adjacency=core_rows,necessary_bans=len(R),ban_slack=str(ban_slack),
    chart=len(V),edges=sum(map(len,edges)),live=len(G),max_coeff=maxcoeff,
    max_single_arm_run=runs,missing_legal=n_missing,residual_boxes=n_boxes,
    maximum_residual_depth=depth,minimum_residual=str(min_residual),bulk_max_per_side=bulk,
    accepted_seeds=len(ok),rejected_seeds=len(rejected),rejected_slack=str(min(rejected)),
    mixed_seams=len(ok)**2,mixed_max=str(peak),accepted_chart=len(accepted),
    subset_states=len(projected),max_subset=max(map(len,projected)),
    minimized_states=len(T),core_states=len(main),core_edges=199,
    projection_binary14=113,max_to_binary=distance),indent=2))
