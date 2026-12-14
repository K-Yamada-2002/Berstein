"""Complete finite graph for an exact rational central sum in a fixed entry."""
from collections import deque
from fractions import Fraction as Q
from itertools import product
import json
import sys

DIGITS=(1,2,3)
J=((5,19),(19,24))
BANS={"F":("131","2132","2312","2313","3132"),"S":("131",)}
ROOTS=("11","12","133","21","22","23")

def canon(h):
    return h if next(c for c in h if c)>0 else tuple(-c for c in h)

def mult(h,k,side):
    a,b,c,d=h
    return (c,d,a+k*c,b+k*d) if side==0 else (b,a+k*b,d,c+k*d)

def denom(w):
    c,d=0,1
    for k in map(int,w): c,d=d,c+k*d
    return d

def meets(h):
    a,b,c,d=h
    v=[(a*x+c*u)*y+(b*x+d*u)*z for (x,u),(y,z) in product(J,repeat=2)]
    return min(v)<=0<=max(v)

def graph(t,kind,left,right):
    bans=BANS[kind]
    assert left and right and set(left+right)<=set("123") and not any(b in left or b in right for b in bans)
    pre={b[:i] for b in bans for i in range(len(b))}
    def suffix(w): return max((p for p in pre if w.endswith(p)),key=len)
    trans={(p,k):None if any((p+str(k)).endswith(b) for b in bans) else suffix(p+str(k))
           for p,k in product(pre,DIGITS)}
    n=t.denominator; h=(0,n,n,3*n-t.numerator)
    for side,w in enumerate((left,right)):
        for k in map(int,w): h=mult(h,k,side)
    dl,dr=denom(left),denom(right)
    R=max(Q(4),Q(dl,dr),Q(dr,dl))
    cap=(4*n*(R+1/R)).__ceil__()
    h=canon(h)
    if not meets(h): return dict(states=0,edges=0,cyclic=False,cap=cap)
    assert max(map(abs,h))<=cap
    states=[(h,suffix(left),suffix(right))]
    index={states[0]:0}; adj=[]; indeg=[0]
    for h,l,r in states:
        row=[]
        assert abs(h[0]*h[3]-h[1]*h[2])==n*n
        for side,k in product((0,1),DIGITS):
            sl,sr=l,r
            if side==0: sl=trans[l,k]
            else: sr=trans[r,k]
            if sl is None or sr is None: continue
            z=canon(mult(h,k,side))
            if max(map(abs,z))>cap or not meets(z): continue
            key=(z,sl,sr)
            v=index.get(key)
            if v is None:
                v=len(states); index[key]=v; states.append(key); indeg.append(0)
            row.append(v); indeg[v]+=1
        adj.append(row)
        if len(states)>300000: return dict(states=len(states),cyclic=None,cap=cap)
    queue=deque(i for i,d in enumerate(indeg) if not d)
    count=0
    while queue:
        u=queue.popleft(); count+=1
        for v in adj[u]:
            indeg[v]-=1
            if not indeg[v]: queue.append(v)
    return dict(states=len(states),edges=sum(map(len,adj)),cyclic=count<len(states),cap=cap)

def run():
    fixtures=[(Q(21,5),"F","112","1111"),(Q(17,4),"S","1","1"),(Q(43,10),"S","112132","121111111")]
    checks={f"{t} {k} {l}/{r}":graph(t,k,l,r) for t,k,l,r in fixtures}
    assert all(row["cyclic"] for row in checks.values())
    t=Q(43,10)
    negative={f"{l}/{r}":graph(t,"F",l,r) for l,r in product(ROOTS,repeat=2) if l<=r}
    assert not any(row["cyclic"] is not False for row in negative.values())
    return dict(positive=checks, restricted_negative=negative,
                negative_live_roots=sum(bool(row["states"]) for row in negative.values()))

if __name__=="__main__":
    if not __debug__: raise RuntimeError("assertions required")
    print(json.dumps(run(),indent=2))
