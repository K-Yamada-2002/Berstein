#!/usr/bin/env python3
"""Independent synchronous one-left-digit graph from reconstructed full fiber."""
from collections import defaultdict,deque
from contextlib import redirect_stdout
from functools import lru_cache
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import io,json,runpy,sys
input_path=sys.argv[1]
with redirect_stdout(io.StringIO()):
    data=runpy.run_path(str(Path(__file__).with_name('check-full-fiber.py')))
G=data['accepted'];graph=data['G'];V=data['V']
assert len(G)==875
prefixL='12'+'12221'*3;prefixR='21'+'22112'*3
def follow(G,i,u,v):
    l=r=0
    while l<len(u) or r<len(v):
        s=G[i][0][1]
        if s:
            assert l<len(u);k=u[l];l+=1
        else:
            assert r<len(v);k=v[r];r+=1
        i=next(j for d,z,j in G[i] if z==s and k==d)
    return i
base=follow(graph,0,prefixL,prefixR)
assert base in G
def topology(adj,base):
    def distances(a):
        out={base:0};queue=deque([base])
        while queue:
            i=queue.popleft()
            for j in a[i]:
                if j not in out:out[j]=out[i]+1;queue.append(j)
        assert set(out)==set(adj)
        return out
    inv={i:[] for i in adj}
    for i,row in adj.items():
        for j in row:inv[j].append(i)
    d=distances(adj);e=distances(inv)
    return len(adj),sum(map(len,adj.values())),gcd(*(abs(d[i]+1-d[j]) for i in adj for j in adj[i])),max(d.values()),max(e.values())
gstats=topology({i:[j for _,_,j in row] for i,row in G.items()},base)
assert gstats[:3]==(875,1023,2)
left={i for i,row in G.items() if row[0][1]}
@lru_cache(None)
def noleft(i):
    if i in left:return (('',i),)
    ans=tuple((k+w,j) for k,s,p in G[i] for w,j in noleft(p))
    assert all(len(w)<=2 for w,j in ans)
    return ans
L={i:tuple((k,w,j) for k,s,p in G[i] for w,j in noleft(p)) for i in sorted(left)}
lst=topology({i:[j for _,_,j in row] for i,row in L.items()},base)
assert lst[:3]==(433,585,1)
@lru_cache(None)
def words(i,n):
    if n==0:return frozenset([''])
    return frozenset(k+v for k,w,j in L[i] for v in words(j,n-1))
collisions=[]
for n in (1,2,3):
    table=defaultdict(set)
    for i,row in L.items():
        for k,w,j in row:
            for v in words(j,n-1):
                table[i,k+v].add((w,j))
    collisions.append(sum(len(x)-1 for x in table.values()))
assert collisions==[70,6,0]
transition={}
rules={key:next(iter(val)) for key,val in table.items()}
for (i,u),(w,j) in rules.items():
    row=[(j,u[1:]+d) for d in '123' if (j,u[1:]+d) in rules]
    assert row
    transition[i,u]=row
o=(base,'122')
sst=topology(transition,o)
assert sst[:3]==(956,1344,1)
# Check interval Markov property by exact CF nesting and separation.
hull=data['hull'];J=data['J']
for i in L:
    I=sorted((hull(u),u) for u in words(i,3))
    assert all(x[1]<y[0] for (x,_),(y,_) in zip(I,I[1:]))
    for (a,b),u in I:
        l,h=hull(u[:2])
        assert J[0]<a<b<J[1] and l<a<b<h
# A transition's image in its target state's coordinate is F_{bc}(J).
# Its only possible three-step intersections are words bcd, all contained.
E='1222112221';Er='2211222112';Fwd='122112212221';Fr='221221122112'
for u,v in ((E,Er),(Fwd,Fr)):
    assert follow(G,base,u,v)==base
    assert u.startswith('122') and len(u)%2==0
    # Verify actual lookahead loop and corresponding right word.
    i=o;right=''
    for k in (u+'122')[3:]:
        w,j=rules[i];right+=w
        i=(j,i[1][1:]+k)
        assert i in transition
    assert i==o and right==v
# Nonlocal-integrability via two periodic pasts with distinct reversal limits.
reverse_intervals=[hull(u[::-1]) for u in (E,Fwd)]
assert reverse_intervals[0][1]<reverse_intervals[1][0] or reverse_intervals[1][1]<reverse_intervals[0][0]
# For the deliberately different continuation pair in the marker construction.
A=data['matrix'];act=data['act']
tail_intervals=[tuple(sorted(act(A(u*3),z) for z in (F(0),F(1)))) for u in (E,Fwd)]
assert tail_intervals[0][1]<tail_intervals[1][0] or tail_intervals[1][1]<tail_intervals[0][0]
assert all(0<(9-4*y)/(8*y+7)<1 for y in J)
print(json.dumps(dict(original=gstats,left=lst,lookahead=sst,collisions=collisions,
    entry_state=base,entry_matrix=V[base][2],loops=[[E,Er],[Fwd,Fr]],
    reverse_intervals=[list(map(str,x)) for x in reverse_intervals],
    separated_tail_intervals=[list(map(str,x)) for x in tail_intervals]),indent=2))
