"""Exact interval-union alternative to binary-search projected-height alarm scan.
Shared pinned chart/rank data and independently enumerated terminal width allowances.
"""
import sys,json,time
from pathlib import Path
from collections import defaultdict,Counter
from functools import lru_cache
from hashlib import sha256
root=Path('../reserved/research').resolve();sys.path.insert(0,str(root/'2026-12-28-escape'))
import audit_landings as a
F=a.F;Q,U,D,N,W=a.Q,a.U,a.D,a.N,a.W
folder=Path('../rescache/state'); C=a.Chart(folder)
conf=json.load(open('short-comparison.json'))
allow={(n,s,t,b):v for n,s,t,b,v in conf['allowed'] if n<2}
# Direct recurrence to terminal-state hull then independently rational normalization.
def area(i,w):
    j=i
    for d in w:j=C.adj[j][d-1]
    a0,b0=C.box[j][2],C.box[j][5]
    def cf(t):
        p,q=t,Q
        for d in reversed(w):p,q=q,p+d*q
        return F(p,q)
    x,y=sorted((cf(a0),cf(b0)))
    r0,r1,p0,p1,q0,q1=map(lambda z:F(z,Q),C.box[i])
    def normalized(t,r,p,q):
        t=max(p,min(q,t))
        return U*(t-p)*(1+r*q)/((q-p)*(1+r*t))
    lo=normalized(x,r0,p1,q1).__floor__();hi=normalized(y,r1,p0,q0).__ceil__()
    assert 0<=lo<=hi<=U
    return lo,hi
@lru_cache(None)
def partner(i,flip):
    out=[]
    def search(j,p):
        if len(p)==4:
            lo,hi=area(i,p);out.append((U-hi,U-lo) if flip else (lo,hi));return
        for d,k in enumerate(C.adj[j],1):
            if k>=0:search(k,p+(d,))
    search(i,());return out
@lru_cache(maxsize=100000)
def cells(b,side,sign,tail,other):
    r=C.ratio[b:b+2]
    a0,b0=tail
    if side and sign:a0,b0=U-b0,U-a0
    result=0
    for l,h in partner(other,0 if side else sign):
        x,y,z,w=(l,a0,h,b0) if side else (a0,l,b0,h)
        # Min and max over each endpoint of ratio; no floating arithmetic.
        lo=min(-(-(D*(Q*x+v*y))//((Q+v)*U)) for v in r)-1
        hi=max((D*(Q*z+v*w))//((Q+v)*U) for v in r)
        lo=max(0,lo);hi=min(D-1,hi)
        if lo<=hi:result|=((1<<(hi-lo+1))-1)<<lo
    return result
T=defaultdict(list)
for n,r in enumerate(conf['records'][:2]):
    _,src,word=r['case'];w=tuple(map(int,word));j=src
    for s,d in enumerate(w[:6]):
        for t in C.ends(j):
            if C.adj[t][d-1]<0 or s>=3 and not any((n,s,t,b) in allow for b in range(N)):continue
            T[len(w)-s,t].append((n,s,area(t,w[s:])))
        j=C.adj[j][d-1]
start=time.monotonic();sha=sha256();counts=Counter();fout=Path('new-flags.txt').open('rb')
for file in ('bres','lowres'):
    with (folder/file).open('rb') as f:
        for line in f:
            if file=='lowres' and not line.startswith((b'3 ',b'4 ')):continue
            p,idx,*band=map(int,line.split());g,b=divmod(idx,W);i,j=divmod(g//2,N);r=C.ratio[b:b+2]
            for side,(t,other) in enumerate(((i,j),(j,i))):
                for n,s,tail in T.get((p,t),()):
                    if s>=3:
                        v=allow.get((n,s,t,other),0)
                        if (v*Q<r[0]*U if side else v*r[1]<Q*U):continue
                    mask=cells(b,side,g%2,tail,other)
                    for l,h in zip(band[::2],band[1::2]):
                        active=mask & (((1<<(h-l))-1)<<l)
                        while active:
                            bit=active&-active;z=bit.bit_length()-1;active-=bit
                            data=f'{idx} {z} {side} {s} {n}\n'.encode();assert fout.readline()==data,(file,data)
                            counts[n,s]+=1;sha.update(data)
assert not fout.read(1)
print(json.dumps(dict(flags=sum(counts.values()),sha256=sha.hexdigest(),counts={str(k):v for k,v in sorted(counts.items())},cache=str(cells.cache_info()),wall=time.monotonic()-start),indent=2))
