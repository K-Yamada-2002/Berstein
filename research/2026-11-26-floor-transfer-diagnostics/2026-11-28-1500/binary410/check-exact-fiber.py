"""Independent exact check of graph completeness for the binary 4.1 fiber."""
from collections import Counter
from fractions import Fraction as Q
from pathlib import Path
from math import gcd
import json
j=(Q(73,200),Q(733,1000))
ds=(1,2)
g=json.loads(Path("exact-fiber.json").read_text())
def times(m,n):
    return [sum(m[i+k]*n[2*k+j] for k in (0,1)) for i in (0,2) for j in (0,1)]
def normalized(m):
    a=next(z for z in m if z)
    d=gcd(*m)*(1 if a>0 else -1)
    return tuple(z//d for z in m)
def exists_target(m):
    a,b,c,d=m
    # Check all endpoints and one point per chamber cut by crossings and pole.
    cuts=set(j)
    for x,y in [(c,d)]+[(a-u*c,b-u*d) for u in j]:
        if x and j[0]<Q(-y,x)<j[1]:cuts.add(Q(-y,x))
    cut=sorted(cuts)
    for x in cut+[(l+r)/2 for l,r in zip(cut,cut[1:])]:
        if c*x+d and j[0]<=Q(a*x+b,c*x+d)<=j[1]:return True
    return False
loc={tuple(m):i for i,(m,_,_) in enumerate(g)}
assert len(loc)==len(g)==52
assert g[0][0]==[10,-11,0,-10]
for a in ds:
    assert j[0]<=1/(a+j[1])<=1/(a+j[0])<=j[1]
for i,(m,s,E) in enumerate(g):
    assert abs(m[0]*m[3]-m[1]*m[2])==100 and exists_target(m)
    assert s in ("L","R")
    expected=[]
    for d in ds:
        v=normalized(times(m,[0,1,1,d]) if s=="L" else times([-d,1,1,0],m))
        if exists_target(v):
            assert v in loc
            expected.append([d,loc[v]])
    assert expected==E
visited={0};todo=[0]
for i in todo:
    for _,n in g[i][2]:
        if n not in visited: visited.add(n);todo.append(n)
assert len(todo)==len(g)
live=set(range(len(g)))
while True:
    nxt={i for i in live if any(n in live for _,n in g[i][2])}
    if nxt==live:break
    live=nxt
assert len(live)==51
def reach(i):
    todo=[i];seen={i}
    for p in todo:
        for _,k in g[p][2]:
            if k in live and k not in seen:seen.add(k);todo.append(k)
    return seen
parts=[]
work=live.copy()
while work:
    i=min(work);remaining=reach(i)
    comp={j for j in remaining if i in reach(j)}
    parts.append(sorted(comp));work-=comp
def max_run(i,side,seen):
    if g[i][1]!=side:return 0
    assert i not in seen, ("unbalanced coding cycle",i)
    return 1+max((max_run(j,side,seen|{i}) for _,j in g[i][2] if j in live),default=0)
assert sum(len(e) for _,_,e in g)==59
print("reachable",len(g),"live",len(live),"SCC sizes", sorted(map(len,parts)),
      "max same-side run",{s:max(max_run(i,s,set()) for i in live) for s in ("L","R")})
print("terminal SCCs", [c for c in parts if all(j in c for i in c for _,j in g[i][2] if j in live)])
def mktapes(i,target,left="",right="",seen=frozenset()):
    if i==target and seen: 
        yield left,right
        return
    assert i not in seen
    for d,k in g[i][2]:
        if k not in live:continue
        a,b=(left+str(d),right) if g[i][1]=="L" else (left,right+str(d))
        yield from mktapes(k,target,a,b,seen|{i})
def route(d,h):
    i,root=next((n,('1','') if d==1 else ('2','')) for a,n in g[0][2] if a==d)
    x,y=root
    seen=set()
    while i!=h:
        assert i not in seen
        seen.add(i)
        ch=[(d,n) for d,n in g[i][2] if n in live]
        assert len(ch)==1
        a,n=ch[0]
        x,y=(x+str(a),y) if g[i][1]=="L" else (x,y+str(a))
        i=n
    return x,y
A=[('12221','22112'),('1221122','2212211'),('122111112','221211111'),('122111212','221212111')]
assert route(1,7)==('12','21') and route(2,8)==('21','12')
assert set(mktapes(7,7))==set(A)
assert set(mktapes(8,8))=={(b,a) for a,b in A}
print("complete return description",A)
