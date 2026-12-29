#!/usr/bin/env python3
"""Independent literal-prefix-set guard audit for ten-rule Hazel extension."""
from collections import deque, defaultdict
from fractions import Fraction as F
from pathlib import Path
from math import isqrt
import json, sys
base=Path(sys.argv[1])
old=json.loads((base/"research/2026-12-20-width/hazel.json").read_text())["bans"]
bans=tuple(old)+("3211213112313","3211312112313","23132113121123",
 "33132113121123","231321121311231","331321121311231",
 "113211213112312","213211213112312","23211213112312","33211213112312",
 "1112132113121123","2132113121123","23132113121122","33132113121122",
 "2211213112313","2131123132313231","231323132113122","331323132113122")
assert len(set(bans))==len(bans)
# Track *all* simultaneously matching proper prefixes, not a longest suffix.
def step(active,d):
    new=set()
    for i,w in enumerate(bans):
        if w[0]==d:
            if len(w)==1:return None
            new.add((i,1))
    for i,k in active:
        if bans[i][k]==d:
            if k+1==len(bans[i]): return None
            new.add((i,k+1))
    return frozenset(new)
def read(w):
    s=frozenset()
    for d in w:
        s=step(s,d)
        assert s is not None
    return s
stems=("111111","1231")
roots=tuple(map(read,stems))
q=deque(roots); ids={s:i for i,s in enumerate(roots)}; edges=[]
while q:
    s=q.popleft()
    for d in "123":
        t=step(s,d)
        if t is None:continue
        if t not in ids:
            ids[t]=len(ids);q.append(t)
        edges.append((ids[s],int(d),ids[t]))
assert len(ids)==176 and len(edges)==436
# Directed graph for either arm: reverse paths can traverse the fixed centre
# to the other forward arm. All finite root words represented explicitly.
G=defaultdict(list)
for a,d,b in edges:
    G[(0,a)].append((d,(0,b)));G[(1,b)].append((d,(1,a)))
for i,stem in enumerate(stems):
    s=(1,ids[roots[i]])
    w=stem[::-1]+"3"+stems[1-i]
    for j,d in enumerate(w):
        t=(0,ids[roots[1-i]]) if j==len(w)-1 else (2,i,j)
        G[s].append((int(d),t));s=t
live=set(G)
while True:
    new={s for s in live if any(t in live for _,t in G[s])}
    if new==live: break
    live=new
# Exact eventually periodic extremal word in numerical order of CFs.
def extreme(s, maximize=True):
    seen={}; digits=[]; state=frozenset([s])
    while (state,len(digits)%2) not in seen:
        key=(state,len(digits)%2);seen[key]=len(digits)
        d=(min if (len(digits)%2==0)==maximize else max)(d for a in state for d,t in G[a] if t in live)
        state=frozenset(t for a in state for e,t in G[a] if e==d and t in live)
        assert state;digits.append(d)
    j=seen[(state,len(digits)%2)]
    return digits[:j],digits[j:]
def eval_bounds(prefix,period,N=220):
    seq=(prefix+period*((N+len(period)-1)//len(period)))[:N]
    lo,hi=F(0),F(1)
    for d in seq[::-1]:
        lo,hi=1/(d+hi),1/(d+lo)
    return lo,hi
# independently calculate exact periodic values using sympy and CF Möbius.
def exact_cf(pre,period):
    a,b,c,d=1,0,0,1
    for x in period: a,b,c,d=b,a+b*x,d,c+d*x
    # matrix product M(x)=(0,1;1,x); fixed point.
    assert c>0
    D=(d-a)**2+4*b*c
    m=isqrt(D//10); assert D==10*m*m
    x,y=F(a-d,2*c),F(m,2*c)
    for k in pre[::-1]:
        den=(k+x)**2-10*y*y
        x,y=(k+x)/den,-y/den
    return x,y
den=10**100
E0=F(143262936208814566537,33227501695236687813);E1=F(-27172576672276,166137508476183439065)
Ehi=E0+E1*isqrt(10*den*den)/den;Elo=Ehi+E1/den
E=(E0,E1)
ties=[];other_max=F(0); count=0
for a,d,b in edges:
    if d!=3 or (1,a) not in live or (0,b) not in live:continue
    l=extreme((1,a)); r=extreme((0,b))
    l0,l1=eval_bounds(*l);r0,r1=eval_bounds(*r)
    lo,hi=3+l0+r0,3+l1+r1
    count+=1
    if hi<Elo:
        other_max=max(other_max,hi);continue
    assert lo<=Ehi
    u,v=exact_cf(*l); w,z=exact_cf(*r)
    assert (3+u+w,v+z)==E,(a,b,u,v,w,z,E)
    ties.append(dict(edge=[a,b],left=l,right=r))
assert ties
# Fixed noncentral 3 on right (1231) has left word 213111111 and right word 1.
def prepend(w,box):
    lo,hi=box
    for d in reversed(w): lo,hi=1/(int(d)+hi),1/(int(d)+lo)
    return lo,hi
l=prepend("213111111",eval_bounds(*extreme((0,ids[roots[0]]), False)))
r=prepend("1",eval_bounds(*extreme((0,ids[roots[1]]), False)))
fixed=3+l[1]+r[1]; assert fixed<Elo
# Existence of padding: find a finite path to a state supporting 2 forever.
by={ (a,d):b for a,d,b in edges }
stable=set(ids.values())
while True:
    new={s for s in stable if by.get((s,2)) in stable}
    if new==stable:break
    stable=new
reach=stable;depth=0
while reach!=set(ids.values()):
    new=reach|{a for a,d,b in edges if b in reach}
    assert new!=reach
    reach=new;depth+=1
assert depth<=4
def ceiling(x):
    n=10**18; k=(x.numerator*n+x.denominator-1)//x.denominator
    return f"{k//n}.{k%n:018d}"
assert Ehi<F("4.311576607154473969") and Elo>F("4.311576607154473968")
result=dict(bans=len(bans),states=len(ids),edges=len(edges),centers=count,ties=ties,other_upper=ceiling(other_max),fixed_upper=ceiling(fixed),padding_depth=depth,exact_E=[str(e) for e in E],inward="4.311576607154473969")
# The independent automaton is compared to both published rule machines.
# A finite-state product proves equality of finite rooted languages.
sys.path.insert(0,str(base/'research/2026-12-28-period-cap'))
import period as proposal
from guard import machine, q
A={(a,d):b for a,d,b in edges}
def compare(rs):
    nodes, es=machine(q.chart_data(),rs)
    B={(a,d):b for a,d,b in es}
    queue=deque([(ids[roots[0]],1),(ids[roots[1]],32)])
    seen=set(queue); steps=0
    while queue:
        a,b=queue.popleft()
        for d in (1,2,3):
            x=A.get((a,d)); y=B.get((b,d))
            assert (x is None)==(y is None),(a,b,d,x,y)
            if x is not None:
                steps+=1
                if (x,y) not in seen:
                    queue.append((x,y)); seen.add((x,y))
    return len(seen),steps
result["rule_language_products"]=[compare(proposal.STRONG),compare(proposal.SIMPLE)]
print(json.dumps(result,indent=2))
