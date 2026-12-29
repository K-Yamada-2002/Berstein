"""Independent local audit of layer reuse history predicates."""
from collections import defaultdict
from pathlib import Path
import sys,json
chart=Path(sys.argv[1]).read_text().splitlines()
N,W,D,T,Q=map(int,chart[0].split())
A=[list(map(int,x.split()[:3])) for x in chart[1:N+1]]
partial=list(map(int,chart[N+2].split()))
heads=[({6},'13'),({5,6},'1213'),({4},'1213'),({18,19,20},'213'),({2,3},'213'),({1},'213'),({18,19,20},'3')]
tags=[];routes=[]
for starts,w in heads:
    full=w+'2'+'113121123'
    base=len(tags)
    states=[min(starts)]
    for d in full:states.append(A[states[-1]][int(d)-1]);assert states[-1]>=0
    assert len({A[i][int(full[0])-1] for i in starts})==1
    route=(starts,full,base,states)
    routes.append(route)
    tags.extend((route,k) for k in range(len(full)+1))
assert [x[2] for x in routes]==[0,13,28,43,57,71,85]
assert len(tags)==97
def common(n,m):
    if n<0 or m<0 or n==m:return True
    (a,ka),(b,kb)=tags[n],tags[m]
    if ka<kb:return common(m,n)
    if a[1][ka-kb:ka]!=b[1][:kb]:return False
    return (a[3][ka-kb] in b[0]) if ka>kb else bool(a[0]&b[0])
def step(i,w):
    for d in w:i=A[i][int(d)-1];assert i>=0
    return i
def coexist(n,m):
    if n<0 or m<0:return True
    (a,ka),(b,kb)=tags[n],tags[m]
    aa,bb=ka,kb
    while aa and bb:
        aa-=1;bb-=1
        if a[1][aa]!=b[1][bb]:return False
    return any(step(i,a[1][:aa])==step(j,b[1][:bb]) for i in a[0] for j in b[0])
both=0
for n in range(-1,len(tags)):
    for m in range(-1,len(tags)):
        x=common(n,m);y=coexist(n,m);assert x==y,(n,m)
        both+=x
def before(n,src,w):
    if n<0:return -1
    a,k=tags[n]
    off=max(0,len(w)-k);m=max(0,k-len(w))
    if w[off:]!=a[1][m:k]:return -2
    i=step(src,w[:off]);states=a[0] if not m else {a[3][m]}
    if not any(i==t or (not off and partial[t]==i) for t in states):return -2
    return -1 if off else a[2]+m
def reduce(n,src,w):
    if n<0:return -1
    a,k=tags[n]
    aa,bb=k,len(w)
    while aa and bb:
        aa-=1;bb-=1
        if a[1][aa]!=w[bb]:return -2
    t=step(src,w[:bb])
    for start in a[0]:
        j=step(start,a[1][:aa])
        if t==j or (not bb and t==partial[j]):
            return -1 if bb else a[2]+aa
    return -2
# Nonmatching suffixes must be rejected by both routines at the direct
# string comparison. Enumerate every matching suffix instead of the
# Cartesian product of all (hand,history) pairs.
sm=defaultdict(list);lg=defaultdict(list)
for n,(a,k) in enumerate(tags):
    for z in range(min(8,k)+1):
        sm[a[1][k-z:k]].append(n)
    if k<8:lg[a[1][:k]].append(n)
counts=defaultdict(int);hands=0;tests=0
def visit(src,i,w):
    global hands,tests
    hands+=1
    possible=list(sm.get(w,()))
    for k in range(len(w)):
        possible.extend(lg.get(w[len(w)-k:],()))
    assert len(possible)==len(set(possible))
    for n in possible:
        x=before(n,src,w);y=reduce(n,src,w)
        assert x==y,(src,w,n,x,y)
        counts['impossible' if x==-2 else ('inside_hand' if x==-1 else 'residual')]+=1;tests+=1
    if len(w)==8:return
    for d,j in enumerate(A[i],1):
        if j>=0:visit(src,j,w+str(d))
for i in range(N):visit(i,i,'')
print(json.dumps(dict(tags=len(tags),history_pairs=(len(tags)+1)**2,coexisting=both,
  hands=hands,matching_suffix_tests=tests,nonmatching_suffix_pairs=hands*len(tags)-tests,results=counts),indent=2))
