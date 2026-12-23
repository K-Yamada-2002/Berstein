"""Exact demand-driven repair of a fixed projective candidate mask.

Uncovered candidate boxes may be removed, invalidating precisely their
recorded parents. Never interprets such removals as spectral gaps.
"""
import json,sys,time
from collections import deque,defaultdict
from pathlib import Path
from certify import Graph,Table,prove

G=Graph(sys.argv[1]);T=Table(sys.argv[2],G)
root=tuple(map(int,sys.argv[3].split(':')))
out=Path(sys.argv[4]);seconds=int(sys.argv[5]);maxdepth=int(sys.argv[6])
depth0=T.depth
assert T.data[T.idx(*root)]
proof={};rev=defaultdict(set)
Q=deque([root]);queued={root};removed=[];tested=0;start=time.monotonic()
def enqueue(k):
    if k not in queued and k not in proof and T.data[T.idx(*k)]:
        Q.append(k);queued.add(k)
def forget(k):
    old=proof.pop(k,None)
    if old is not None:
        for c in old:rev[c].discard(k)
def checkpoint():
    out.with_suffix('.progress.json').write_text(json.dumps({'root':root,'tested':tested,
        'removed':removed,'active_proofs':len(proof),'queued':len(Q),'elapsed':round(time.monotonic()-start,3)},indent=2))
while Q:
    if time.monotonic()-start>=seconds:
        checkpoint();print('budget',tested,len(proof),len(Q),len(removed),flush=True);raise SystemExit(2)
    k=Q.popleft();queued.remove(k)
    if k in proof or not T.data[T.idx(*k)] or (k!=root and not rev[k]):continue
    ok=False;w={};dep=set()
    for d in range(depth0,maxdepth+1):
        T.depth=d;dep=set();w={}
        res=prove(G,T,k,limit=6000,collect=dep,witness=w)
        tested+=1
        if res[0]:ok=True;break
        if time.monotonic()-start>=seconds:break
    if ok:
        proof[k]=dep
        for c in dep:
            assert T.data[T.idx(*c)]
            rev[c].add(k);enqueue(c)
    else:
        T.data[T.idx(*k)]=0;removed.append({'key':k,'witness':w,'depth':T.depth})
        parents=tuple(rev[k])
        for p in parents:
            forget(p);enqueue(p)
        rev[k].clear()
        print('removed',k,'parents',len(parents),'active',len(proof),'queued',len(Q),'depth',T.depth,'witness',bool(w),flush=True)
        if k==root:
            checkpoint();print('root lost');raise SystemExit(2)
    if tested%50==0:
        checkpoint();print('examined',tested,'active',len(proof),'queued',len(Q),'removed',len(removed),flush=True)
# Keep only the exact reachable certified boxes.
reachable={root};front=[root]
for u in front:
    assert u in proof
    for v in proof[u]:
        if v not in reachable:reachable.add(v);front.append(v)
out.write_text(json.dumps({'root':root,'checked':len(reachable),'rows':sorted(reachable),'maxdepth':maxdepth},indent=2))
print('closed',len(reachable),'removed',len(removed))
