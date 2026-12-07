"""Recover the R7/W13 raw eventually periodic GCF labels from frozen data.
This Python is a proposer; the Lean consumer must check enclosures, stream
identities, nonempty periods, and state transport independently.
"""
from pathlib import Path
from itertools import product
from fractions import Fraction as Q
from functools import lru_cache
from collections import Counter
from math import floor,ceil
import sys,json
from direct_cert import source,enclose,D,base_overlay_meta
root=Path(sys.argv[1])
n,off,pairs,ext,sides,_,_,_=source(root)
M=base_overlay_meta(json.loads((root/'candidate.json').read_text()))
old=M['forbidden']
live=set(M['live_contexts'])
extra=M['additional_bans']
F=sorted({b[:i] for b in old for i in range(len(b))},key=lambda p:(-len(p),p))
X=sorted({b[:i] for b in old+extra for i in range(len(b))},key=lambda p:(-len(p),p))
def context(s,opts=F):return next(c for c in opts if s.endswith(c))
def avoids(w,bans):return not any(b in w for b in bans)
def legal(w):return avoids(w,old) and context(w) in live
def canonical(p,c):
    assert c
    for k in range(1,len(c)+1):
        if len(c)%k==0 and c[:k]*(len(c)//k)==c:
            c=c[:k];break
    while p and p[-1]==c[-1]:
        p=p[:-1];c=c[-1]+c[:-1]
    return p,c
@lru_cache(None)
def cyc(p,low):
    seen={};w=''
    while (p,low) not in seen:
        seen[p,low]=len(w)
        a=next(d for d in ('321' if low else '123') if legal(p+d))
        w+=a;p=context(p+a);low=not low
    k=seen[p,low]
    return canonical(w[:k],w[k:])
def pair(p,par,u=''):
    s=context(p+u)
    a,b=cyc(s,True),cyc(s,False)
    if (par+len(u))%2:a,b=b,a
    return canonical(u+a[0],a[1]),canonical(u+b[0],b[1])
J=Q(2637,10000),Q(7914,10000)
@lru_cache(None)
def tail(p,c,steps=90):return enclose((p+c*(steps+1))[:steps],J)
def min_depth(t,iv):
    x,y=iv
    for k in range(10,91):
        a,b=tail(*t,k)
        if x<=a<=b<=y:return k
    raise ValueError(t)
@lru_cache(None)
def labels(s,par):
    return list(dict.fromkeys(t for u in ext if legal(s+u) for t in pair(s,par,u)))
pool={}
row=[]
test=Counter()
for i,(par,shape,boxes,tr) in enumerate(sides):
    baseIdx,ss=M['copied_base_states'][i]
    base,parity,last=M['base_geometry'][baseIdx]
    assert par==parity
    common=max((base,ss),key=len)
    assert common.endswith(base) and common.endswith(ss)
    raw=labels(base,par)
    assert len(raw)==len(boxes)
    wordids=[]
    for j,z in enumerate(raw):
        lo,hi=tail(*z)
        b=boxes[j]
        assert (Q(floor(lo*D),D),Q(ceil(hi*D),D))==b
        k=min_depth(z,b)
        test['labels']+=1;test[f'depth_{k}']+=1
        pool.setdefault(z,len(pool));wordids.append([pool[z],k])
    for e,T in enumerate(tr):
        if not T:continue
        j,sp,tag,drv,al,ar=T
        childBase,cp,_=M['geometry'][j]
        cs=M['copied_base_states'][j][1]
        assert avoids(common+ext[e],old+extra)
        assert context(common+ext[e],X)==max((childBase,cs),key=len)
        assert (par+len(ext[e]))%2==cp
        A,B=pair(childBase,cp)
        assert raw[al]==canonical(ext[e]+A[0],A[1])
        assert raw[ar]==canonical(ext[e]+B[0],B[1])
        test['transitions']+=1;test['tagged']+=bool(tag)
    row.append(dict(summary=common,labels=wordids))
print(json.dumps(dict(labelPool=list(pool),states=row,tests=test),sort_keys=True,indent=2))
