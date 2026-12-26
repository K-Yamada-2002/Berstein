#!/usr/bin/env python3
"""Exact positive sub-eigenvector, d(4.09999)>5/8, with audited inner.bans."""
from collections import deque
from fractions import Fraction as F
from pathlib import Path
import json, sys

path=Path(sys.argv[1])
bans=set(path.read_text().split())
assert len(bans)==415
prefixes=sorted({''}|{w[:n] for w in bans for n in range(1,len(w))})
number={p:i for i,p in enumerate(prefixes)}
N=len(prefixes)
G=[[] for _ in range(N)]
R=[[] for _ in range(N)]
for i,p in enumerate(prefixes):
    for digit in '123':
        z=p+digit
        if any(z.endswith(w) for w in bans):
            continue
        target=next(number[z[k:]] for k in range(len(z)+1) if z[k:] in number)
        G[i].append((int(digit),target))
        R[target].append(i)
# prune sources, sinks and their iterated debris; retain paths between cycles
live=set(range(N))
di=list(map(len,R)); do=list(map(len,G))
queue=deque(i for i in live if not di[i] or not do[i])
while queue:
    i=queue.popleft()
    if i not in live:continue
    live.remove(i)
    for _,j in G[i]:
        if j in live:
            di[j]-=1
            if not di[j]:queue.append(j)
    for j in R[i]:
        if j in live:
            do[j]-=1
            if not do[j]:queue.append(j)
# Actual safe entry: all-2 past reaches a recurrent live state.
entry=number[''];seen=set()
while entry not in seen:
    seen.add(entry)
    entry=next(j for k,j in G[entry] if k==2)
assert entry in live

S=2**40
weights=[]
for i,p in enumerate(prefixes):
    lower,upper=F(0),F(1)
    for c in p:
        lower,upper=1/(int(c)+upper),1/(int(c)+lower)
    row=[]
    if i in live:
        for k,j in G[i]:
            if j not in live:continue
            factor=(1/(k+upper))**5
            # floor(S*(k+upper)^(-5/4))
            a,b=0,S+1
            while b-a>1:
                m=(a+b)//2
                if m**4*factor.denominator<=S**4*factor.numerator:a=m
                else:b=m
            assert a**4*factor.denominator<=S**4*factor.numerator<(a+1)**4*factor.denominator
            row.append((j,a))
    weights.append(row)

# Positive power iteration using exact integer arithmetic, normalized after each step.
V=[S if i in live else 0 for i in range(N)]
for step in range(200):
    W=[sum(w*V[j] for j,w in weights[i]) for i in range(N)]
    gap=min(W[i]-S*V[i] for i in live)
    if gap>0:break
    V=[(3*S*V[i]+W[i])//(4*S) if i in live else 0 for i in range(N)]
else: raise RuntimeError("No strict positive vector found.")
assert min(V[i] for i in live)>0
print(json.dumps(dict(states=N,live=len(live),edges=sum(len(weights[i]) for i in live),
    entry=prefixes[entry],scale=S,iteration=step,min_slack=str(gap),
    min_v=min(V[i] for i in live),max_v=max(V[i] for i in live)),indent=2))
