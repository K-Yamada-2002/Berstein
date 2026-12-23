"""Propose a semantic atlas for the pinned original length-four graph."""
from pathlib import Path
from fractions import Fraction as F
from math import gcd
from functools import cache
import json,hashlib,sys
d=Path(sys.argv[1])
pin={'candidate.dat':'e04ef560bc3146c423ab55188ce318bf8167b3840eda1526fe8a8c6dcfa0006c',
'candidate.meta.json':'a95fb166338bf5e16679f1baeaf968ca199dad21a83e5441139b8f9b3c0ea102'}
for f,h in pin.items():assert hashlib.sha256((d/f).read_bytes()).hexdigest()==h
meta=json.loads((d/'candidate.meta.json').read_text())
word=lambda ds:''.join(map(str,ds))
B=list(map(word,meta['forbidden']))
S=sorted({w[:n] for w in B for n in range(len(w))},key=lambda w:(-len(w),w))
def ctx(w):return next(x for x in S if w.endswith(x))
def legal(w):return not any(x in w for x in B)
def canon(p,c):
    for m in range(1,len(c)+1):
        if len(c)%m==0 and c[:m]*(len(c)//m)==c:
            c=c[:m];break
    while p and p[-1]==c[-1]:p=p[:-1];c=c[-1]+c[:-1]
    return p,c
@cache
def cyc(s,m):
    seen={}
    w=''
    while (s,m) not in seen:
        seen[s,m]=len(w)
        x=next(a for a in ('321' if m else '123') if legal(s+a))
        w+=x;s=ctx(s+x);m=not m
    k=seen[s,m]
    return canon(w[:k],w[k:])
@cache
def matrix(w):
    a,b,c,d=1,0,0,1
    for x in map(int,w):a,b,c,d=b,a+b*x,d,c+d*x
    return a,b,c,d
def bounds(w,lo,hi):
    a,b,c,d=matrix(w)
    return tuple(sorted((a*x+b)/(c*x+d) for x in (lo,hi)))
@cache
def labelBox(p,c):
    return bounds((p+c*33)[:32],F(2637,10000),F(7914,10000))
def endpoint_labels(p,u):
    a,b=(cyc(ctx(p+u),m) for m in (True,False))
    if (len(p)+len(u))%2:a,b=b,a
    return canon(u+a[0],a[1]),canon(u+b[0],b[1])
P=list(map(word,meta['prototypes']))
E=list(map(word,meta['extensions']))
it=iter((d/'candidate.dat').read_text().split())
assert next(it)=='FREIMAN_DYADIC_GRAPH_V1'
it=iter(map(int,it))
states,e,lo,hi,t,p,_=(next(it) for _ in range(7))
for _ in range(t*2+p*3+(hi-lo+2)*2):next(it)
roles={}; glob={}; descs=[]; records=[]; inputSides=[]
J=2**48
def pack_box(tup):return (F(tup[0],J),F(tup[1],J))
for i,p in enumerate(P):
    _=[next(it),next(it)]
    parity,rl,rh,anchor,n=(next(it) for _ in range(5))
    decomp=p[-max(2,len(ctx(p))):]
    shape=bounds(decomp[::-1],F(1,4),F(4,5))
    assert F(rl,J)<=shape[0]<=shape[1]<=F(rh,J)
    assert len(p)%2==parity
    raw=[pack_box((next(it),next(it))) for _ in range(n)]
    assigned=[None]*n
    row=[]
    for e,u in enumerate(E):
        j=next(it)
        if j<0:
            row.append(None);continue
        assert legal(p+u)
        spine,tag,dl,dh,_,_,_,_,x,y=(next(it) for _ in range(10))
        for h,label in zip((x,y),endpoint_labels(p,u)):
            A,Z=labelBox(*label); l,r=raw[h]
            assert l<=A<=Z<=r,(i,e,h,label,l,A,Z,r)
            assert assigned[h] is None or assigned[h]==label,(i,e,h,assigned[h],label)
            assigned[h]=label
        row.append((j,tag,u,x,y))
    assert all(assigned)
    descs.append((decomp,shape,[glob.setdefault(q,len(glob)) for q in assigned]))
    records.append((assigned,anchor,row))
    inputSides.append((parity,shape,raw,row))
assert next(it,None) is None
tags={}
for i,(_,_,row) in enumerate(records):
    for item in row:
        if not item:continue
        j,tag,u,l,r=item
        if not tag:continue
        dst,idx,_=records[j]
        _,_,c,dn=matrix(u)
        if c==0:rep=('rat',dn)
        else:
            p,k=dst[idx]
            a,b,e,f=matrix(p)
            aa,bb,cc,dd=matrix(k)
            # k(x)=x implies cc*x²+(dd-aa)*x-bb=0.
            # Substitute x=(d*y-b)/(a-c*y), then y=(z-dn)/c.
            # Do the substitutions directly as degree-two coefficients.
            D0=aa-dd
            U=cc*f*f+D0*f*e-bb*e*e
            V=-2*cc*f*b-D0*(f*a+b*e)+2*bb*a*e
            W=cc*b*b+D0*a*b-bb*a*a
            A=U;B0=V*c-2*U*dn;C=U*dn*dn-V*c*dn+W*c*c
            g=gcd(A,B0,C)
            if A<0:g=-g
            A,B0,C=[q//g for q in (A,B0,C)]
            x,y=labelBox(p,k)
            x,y=2*A*(dn+c*x)+B0,2*A*(dn+c*y)+B0
            assert x*y>0
            rep=('poly',A,B0,C,int(x>0))
        assert tag not in tags or tags[tag]==rep,(tag,tags.get(tag),rep)
        tags[tag]=rep
fmt=lambda w:w or '-'
rat=lambda x:f'{x.numerator} {x.denominator}'
print('TERNARY_ATLAS_V1')
print(len(glob))
for p,c in glob:print(fmt(p),fmt(c))
print(len(descs))
for w,(a,b),ns in descs:print(fmt(w),rat(a),rat(b),len(ns),*ns)
print(len(E)); print(*map(fmt,E))
print(max(tags)+1)
for i in range(max(tags)+1):print(*tags.get(i,['none']))
