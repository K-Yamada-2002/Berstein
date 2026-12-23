"""Audit the independently indexed excerpts and literal root of g517."""
import hashlib
import json
from fractions import Fraction as Q
from pathlib import Path

graph=Path("g.dat").read_bytes()
mask=Path("rows").read_bytes()
assert hashlib.sha256(graph).hexdigest()=="243a02308e74538a67191b8651050a888fc704b940f2587ba935b92c255b5a32"
assert hashlib.sha256(mask).hexdigest()=="5e338a54e0e8fb5a148b8cb323462ed0937227a20dc3397fbb5150da1b38182a"
meta=json.loads(Path("g.json").read_text())
L,R="111111121112131","111113221213111"
bans=meta["forbidden"]
contexts={b[:i] for b in bans for i in range(len(b))}
def state(w):
    assert not any(b in w for b in bans)
    key=[max((p for p in contexts if w.endswith(p)),key=len),len(w)%2,w[-2:]]
    return meta["geometry"].index(key)
assert (state(L),state(R),state(L+"1"),state(R+"1"))==(9,13,10,0)
assert meta["ext"][1]=="1"
def M(w):
    a,b,c,d=1,0,0,1
    for j in map(int,w):
        a,b,c,d=b,a+j*b,d,c+j*d
    return a,b,c,d
W=("1312131111"*8)[:75]
a,b,c,d=M(W)
lo,hi=sorted((a*x+b)/(c*x+d) for x in [Q(1,4),Q(4,5)])
_,_,C,D=M(L)
_,_,E,F=M(R)
rat=sorted(((C*x+D)/(E*x+F))**2 for x in (lo,hi))
assert (C*F-D*E)!=0
assert Q(509,500)**-120 < rat[0] <= rat[1] < Q(509,500)**-119
for key in [(9,13,-120),(10,0,-120)]:
    l,r,k=key
    offset=8*((l*56+r)*155+155+k)
    octets=list(mask[offset:offset+8])
    value=sum(b<<(8*i) for i,b in enumerate(octets))
    assert octets==[252,127,255,255,15,160,255,127] and value>>45&1==1
    print(offset,octets,value)
assert meta["ext"][20]=="132" and meta["ext"][14]=="112"

def interval(w, period):
    a,b,c,d=M(w+(period*8)[:75])
    return sorted((a*x+b)/(c*x+d) for x in (Q(1,4),Q(4,5)))
for w,hi_period in ((L,"1111312131"),(R,"1131213111")):
    assert interval(w,"1312131111")[1]<interval(w,hi_period)[0]
# Check all present/absent labelled transitions independently from the
# literal proper-prefix and remembered suffix rule.
def next_state(i, digit):
    ctx,odd,last=meta["geometry"][i]
    w=ctx+digit
    if any(w.endswith(b) for b in bans): return None
    c=max((s for s in contexts if w.endswith(s)),key=len)
    return meta["geometry"].index([c,1-odd,(last+digit)[-2:]])
lines=graph.decode().splitlines()
header=lines[0].split()
n,m,first,last,n_bands,n_pairs=map(int,header[1:7])
assert n==56
index=1+n_bands+n_pairs+(last-first+2)
edges=0
for i in range(n):
    n_tails=int(lines[index+1].split()[-1])
    ts=index+2+n_tails
    for j,d in enumerate("123",start=1):
        t=int(lines[ts+j].split()[0])
        assert (None if t<0 else t)==next_state(i,d)
        edges+=t>=0
    index=ts+m
assert edges==144 and index==len(lines)
print("labelled ordinary digit edges",edges)
