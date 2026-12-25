#!/usr/bin/env python3
"""Guaranteed-finite rational CF sum automaton using an exact boundary zero."""
from collections import deque
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
import json,sys
DIG='123';J=(F(5,19),F(19,24))
def canon(t):
    return t if next(x for x in t if x)>0 else tuple(-x for x in t)
def append(t,k,left):
    a,b,c,d=t
    return canon((c,d,a+k*c,b+k*d) if left else (b,a+k*b,d,c+k*d))
def evaluate(t,x,y):
    a,b,c,d=t
    return a*x*y+b*x+c*y+d
CORNERS=((J[0],J[0]),(J[0],J[1]),(J[1],J[1]),(J[1],J[0]))
@lru_cache(maxsize=None)
def zero_or_margin(t):
    v=tuple(evaluate(t,*p) for p in CORNERS)
    if min(v)>0 or max(v)<0:
        return None,min(map(abs,v))
    for p,a in zip(CORNERS,v):
        if not a:return p,None
    for i in range(4):
        j=(i+1)%4
        if v[i]*v[j]<0:
            h=v[i]/(v[i]-v[j])
            p=tuple((1-h)*a+h*b for a,b in zip(CORNERS[i],CORNERS[j]))
            assert evaluate(t,*p)==0
            return p,None
    raise AssertionError("corner signs force a boundary zero")
class DFA:
    def __init__(self,bans):
        B=set(bans);p=['']+sorted({w[:i] for w in B for i in range(1,len(w))})
        ids={w:i for i,w in enumerate(p)}
        self.edges={}
        for i,w in enumerate(p):
            for k in DIG:
                z=w+k
                if any(z[i:] in B for i in range(len(z))):continue
                self.edges[i,k]=next(ids[z[i:]] for i in range(len(z)+1) if z[i:] in ids)
def run(s,bans,limit=1000000):
    n=s.denominator;p=s.numerator
    D=DFA(bans);root=canon((0,n,n,-p))
    z,m=zero_or_margin(root)
    if z is None:return dict(s=str(s),empty=True,uniform_residual_lower=str(m/n))
    start=(root,0,0);todo=[start];ids={start:0};good=[];bad=[];K=F(0)
    coeff=[0]*4
    for P,l,r in todo:
        assert abs(P[0]*P[3]-P[1]*P[2])==n*n
        assert all(abs(x)<=n*k for x,k in zip(P,(32,48,48,64)))
        coeff=[max(a,abs(b)) for a,b in zip(coeff,P)]
        x,y=zero_or_margin(P)[0]
        left=abs(P[0]*x+P[2])<n
        s0=l if left else r
        row=[];reject=[]
        for k in DIG:
            j=D.edges.get((s0,k))
            if j is None:continue
            q=append(P,int(k),left);z,m=zero_or_margin(q)
            if z is None:
                reject.append((int(k)+1,m))
            else:
                v=(q,j,r) if left else(q,l,j)
                if v not in ids:ids[v]=len(todo);todo.append(v)
                row.append((ids[v],int(k)+1))
        good.append(row);bad.append(reject)
        if len(todo)>limit:raise RuntimeError("diagnostic resource limit")
    # Dead DAG and exact failure bound.
    pred=[[]for _ in todo];nxt=[len(v)for v in good]
    for i,row in enumerate(good):
        for j,k in row:pred[j].append((i,k))
    S=deque(i for i,d in enumerate(nxt)if d==0)
    live=[True]*len(todo);depth=[0]*len(todo)
    R=[max((F(k)/m for k,m in row),default=F(0)) for row in bad]
    while S:
        j=S.popleft();assert live[j];live[j]=False;depth[j]+=1
        for i,k in pred[j]:
            nxt[i]-=1;depth[i]=max(depth[i],depth[j]);R[i]=max(R[i],k*R[j])
            if not nxt[i]:S.append(i)
    ret=dict(s=str(s),bans=len(bans),reached=len(todo),live=sum(live),coefficient_max=coeff,max_dead_rank=max((depth[i]for i,a in enumerate(live)if not a),default=0),empty=not live[0])
    if not live[0]:
        ret['uniform_residual_lower']=str(1/(n*(1+J[1])**2*R[0])) if R[0]>0 else 'arm language empty'
    else:
        K=F(max([n]+[max(abs(P[0])+abs(P[1]),abs(P[0])+abs(P[2]))for (P,_,_),a in zip(todo,live)if a]),n)
        RR=max(R[i]for i,a in enumerate(live)if a)
        C=2*K*(J[1]-J[0])*n*(1+J[1])**2*RR
        ret.update(R=str(RR),gradient_K=str(K),proximity_C=str(C))
    return ret
if __name__=='__main__':
    s=F(sys.argv[1]);bans=Path(sys.argv[2]).read_text().split()
    print(json.dumps(run(s,bans),indent=2))
