"""Standalone integer continued-fraction and graph-extremum arithmetic."""
from fractions import Fraction as F
from hashlib import sha256
from math import isqrt
import json,sys
from pathlib import Path
from functools import lru_cache
def matrix(w):
    # Compose from right to left.
    a,b,c,d=1,0,0,1
    for e in map(int,w[::-1]):
        a,b,c,d=c,d,a+e*c,b+e*d
    return a,b,c,d
def mapval(w,x):
    a,b,c,d=matrix(w)
    return (a*x+b)/(c*x+d)
def graph(B):
    S=sorted({''}|{w[:i] for w in B for i in range(1,len(w))})
    g={s:[] for s in S}; rev={s:[] for s in S}
    for s in S:
        for d in '123':
            w=s+d
            if any(w.endswith(b) for b in B): continue
            q=max((p for p in S if w.endswith(p)),key=len)
            g[s].append((d,q));rev[q].append((d,s))
    root=max((s for s in S if not set(s)-{'2'}),key=len)
    def reaches(E,start):
        R={start}; Q=[start]
        for s in Q:
            for d,n in E[s]:
                if n not in R:R.add(n);Q.append(n)
        return R
    C=reaches(g,root)&reaches(rev,root)
    R=set(S)-C
    while True:
        U={s for s in R if any(n in R for d,n in g[s])}
        if U==R:break
        R=U
    return [{s:[(d,n) for d,n in G[s] if n in C] for s in C} for G in (rev,g)],len(S),not R
def solve(E,start):
    # Set of all endpoints of maximal prefix; choose alternating digit order.
    T=frozenset([start]); seen={}; w=''
    while (T,len(w)%2) not in seen:
        seen[T,len(w)%2]=len(w)
        edges=[(d,n) for s in T for d,n in E[s]]
        d=(max if len(w)%2 else min)(d for d,n in edges)
        T=frozenset(n for e,n in edges if e==d)
        w+=d
    k=seen[T,len(w)%2]
    return w[:k],w[k:]
def expand(o,n):
    a,b=o
    return (a+b*((n+len(b)-1)//len(b)))[:n]
def bounds(o,bits=150):
    a,b,c,d=matrix(o[1]); D=(a+d)**2-4*(a*d-b*c)
    z=2*c*(1<<bits)
    x=(a-d)*(1<<bits)+isqrt(D<<(2*bits))
    return sorted(mapval(o[0],F(v,z)) for v in (x,x+1))
@lru_cache(None)
def lo(w):return min(mapval(w,F(1,4)),mapval(w,F(4,5)))
@lru_cache(None)
def den(w):return matrix(w)[3]
def strike(x,y,t):
    i=j=0
    while 3+lo(x[:i])+lo(y[:j])<=t:
        if den(x[:i])<=den(y[:j]):i+=1
        else:j+=1
        assert max(i,j)<len(x)
    while i and 3+lo(x[:i-1])+lo(y[:j])>t:i-=1
    while j and 3+lo(x[:i])+lo(y[:j-1])>t:j-=1
    return x[:i][::-1]+'3'+y[:j],3+lo(x[:i])+lo(y[:j])
