#!/usr/bin/env python3
"""Exact robustness of finite rational equality graph (4.3, outer language)."""
from collections import deque
from fractions import Fraction as F
from pathlib import Path
import sys,json
J=(F(5,19),F(19,24));q=F(43,10);n=q.denominator
bans=Path(sys.argv[1]).read_text().split()
B=sorted(set(bans));assert len(B)==len(bans)
prefix=['']+sorted({w[:i] for w in B for i in range(1,len(w))})
pid={w:i for i,w in enumerate(prefix)}
delta={}
for i,w in enumerate(prefix):
    for k in '123':
        v=w+k
        if any(v.endswith(b) for b in B):continue
        z=max((s for s in prefix if v.endswith(s)),key=len)
        delta[i,k]=pid[z]
def canon(t):
    return t if next(x for x in t if x)>0 else tuple(-x for x in t)
def append(t,k,l):
    a,b,c,e=t;k=int(k)
    return canon((b,a+k*b,e,c+k*e) if l else (c-k*a,e-k*b,a,b))
def interval(t):
    a,b,c,d=t
    z=[(c*x+d)*y-(a*x+b) for x in J for y in J]
    lo,hi=min(z),max(z)
    return (lo,hi) if lo<=0<=hi else (lo,hi)
start=(canon((n,3*n-q.numerator,0,-n)),0,0)
todo=[start];ids={start:0};good=[];failed=[]
for t,l,r in todo:
    a,b,c,d=t
    assert abs(a*d-b*c)==n*n
    x=abs(c+2*d)<2*n
    s=l if x else r
    row=[];bad=[]
    for k in '123':
        u=append(t,k,x)
        nxt=delta.get((s,k))
        if nxt is None:continue
        p,z=interval(u)
        if p>0 or z<0:
            # Absolute residual of this infeasible child's polynomial.
            margin=min(abs(p),abs(z))
            assert margin>0
            bad.append((int(k)+1,margin))
        else:
            v=(u,nxt,r) if x else (u,l,nxt)
            if v not in ids:
                ids[v]=len(todo);todo.append(v)
            row.append((ids[v],int(k)+1))
    good.append(row);failed.append(bad)
    assert len(todo)<100000
# Sink removal: R_i bounds the denominator-product growth before
# first equation failure, divided by its exact residual margin.
pred=[[] for _ in todo];out=[len(row) for row in good]
for i,row in enumerate(good):
    for j,k in row:pred[j].append((i,k))
Q=deque(i for i,m in enumerate(out) if m==0)
alive=[True]*len(todo);rank=[0]*len(todo)
R=[max((F(k)/m for k,m in bad),default=F(0)) for bad in failed]
while Q:
    j=Q.popleft();assert alive[j];alive[j]=False
    rank[j]+=1
    for i,k in pred[j]:
        out[i]-=1
        R[i]=max(R[i],k*R[j])
        rank[i]=max(rank[i],rank[j])
        if not out[i]:Q.append(i)
assert alive[0]
Rmax=max(R[i] for i,a in enumerate(alive) if a)
K=F(max([n]+[max(abs(t[0])+abs(t[2]),abs(t[2])+abs(t[3]))for (t,_,_),a in zip(todo,alive) if a]),n)
C=2*K*(J[1]-J[0])*n*(1+J[1])**2*Rmax
# Independently recover the exact lower guards, not the stored bounds.
def f(w):
    a,b=F(1,4),F(4,5)
    for k in w[::-1]:a,b=1/(int(k)+b),1/(int(k)+a)
    return a,b
guards=[]
for w in B:
    ex=[3+f(w[:i][::-1])[0]+f(w[i+1:])[0]-q for i,k in enumerate(w) if k=='3']
    g=max(ex);assert g>0
    guards.append(g)
rad=min(guards)
assert Rmax>0
print(json.dumps(dict(reached=len(todo),live=sum(alive),dead=len(todo)-sum(alive),max_dead_rank=max(rank[i]for i,a in enumerate(alive)if not a),equation_failed_children=sum(map(len,failed)),minimum_failed_residual=str(min(m for bad in failed for k,m in bad)),R=str(Rmax),gradient_K=str(K),proximity_C=str(C),guard_radius_strict=str(rad),proximity_C_decimal=float(C)),indent=2))
