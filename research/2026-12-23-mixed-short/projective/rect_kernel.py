"""Exact closed subtable from one certified rectangle donor per cell.

Delete all cells depending on a non-certified cell. If anything survives,
every surviving cell is covered by its certified rectangle, wholly in the
surviving table. No numerical exploration or polyhedral checker needed.
"""
from fast_records import dec,deps,check
from certify import Graph,Table
from collections import defaultdict,deque
from pathlib import Path
import json,sys,time
G=Graph(sys.argv[1]);T=Table(sys.argv[2],G)
# The record file may be partial: missing entries are simply unavailable.
records={};bad=set()
for line in Path(sys.argv[3]).read_text().splitlines():
    a=list(map(int,line.split()))
    if len(a)<2:continue
    u,k=a[:2]
    if k<0:assert len(a)==2;bad.add(u);continue
    if len(a)!=11:continue  # incomplete final line in a live checkpoint, ignore
    i,j,s,al,ah,ql,qh,zl,zh=a[2:]
    assert T.data[u] and 0<=al<=ah<T.K and 0<=ql<=qh<T.Q and 0<=zl<=zh<T.Z
    records[u]=(i,j,s,al,ah,ql,qh,zl,zh)
alive=set(records);rev=defaultdict(list);dead=[]
for u,rec in records.items():
    ds=[T.idx(*v) for v in deps(rec)]
    if any(v not in alive for v in ds):dead.append(u)
    else:
        for v in ds:rev[v].append(u)
Q=deque(dead);alive.difference_update(dead);initial=len(alive)
while Q:
    u=Q.popleft()
    for p in rev[u]:
        if p in alive:alive.remove(p);Q.append(p)
print('rectangles',len(records),'immediately surviving',initial,'closed kernel',len(alive),flush=True)
# Audit a sample of kept certificates using independent Fraction code.
for u in sorted(alive)[::max(1,len(alive)//40)]:
    assert check(G,T,dec(T,u),records[u])
T.data=bytearray(len(T.data))
for u in alive:T.data[u]=1
path=Path(sys.argv[4])
with path.open('wb') as f:
    # Preserve input header character-for-character.
    with open(sys.argv[2],'rb') as raw:f.write(raw.readline())
    f.write(T.data)
print('hub kernel',sum(1 for u in alive if dec(T,u)[:2]==(G.hi,G.hj)),flush=True)
