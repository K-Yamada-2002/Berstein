"""Extract the exact labels, shape boxes, and derivative tags from the
pinned legacy 313 geometry. Proposer only: Lean checks this atlas."""
import json,sys,re
from fractions import Fraction as Q
from functools import cache
from pathlib import Path
from collections import defaultdict
from math import gcd
from direct_cert import source,enclose,matrix
d=Path(sys.argv[1]);M=json.loads((d/'candidate.json').read_text())
n,off,pairs,ext,S,*_=source(d)
assert n==18 and M['forbidden']==[[3,1,3]]
def ctxt(w):return next(p for p in ('31','3','') if w.endswith(p))
def legal(w):return '313' not in w
def can(p,c):
    for j in range(1,len(c)+1):
        if len(c)%j==0 and c[:j]*(len(c)//j)==c:
            c=c[:j];break
    while p and p[-1]==c[-1]: p,c=p[:-1],c[-1]+c[:-1]
    return p,c
@cache
def cyc(s,low):
    seen={};w=''
    while (s,low) not in seen:
        seen[s,low]=len(w)
        x=next(k for k in ('321' if low else '123') if legal(s+k))
        w+=x;s=ctxt(s+x);low=not low
    j=seen[s,low]
    return w[:j],w[j:]
@cache
def val(p,c,k=70):
    return enclose((p+c*(k+1))[:k],(Q(2637,10000),Q(7914,10000)))
def pair(ctx,par,u):
    a,b=cyc(ctxt(ctx+u),True),cyc(ctxt(ctx+u),False)
    if (par+len(u))%2: a,b=b,a
    return can(u+a[0],a[1]),can(u+b[0],b[1])
def polynomial(p,c):
    ca,cb,cc,cd=matrix(c)
    a,b,co,dd=matrix(p)
    u,v,w=cc,cd-ca,-cb
    A=u*dd*dd-v*dd*co+w*co*co
    B=-2*u*dd*b+v*(dd*a+b*co)-2*w*a*co
    C=u*b*b-v*b*a+w*a*a
    return A,B,C
labels=[]; allraw=[];pool={};shapes=[]; tagroles=defaultdict(set)
for i,(par,rawShape,boxes,tr) in enumerate(S):
    prefix,p,suffix=M['keys'][i]
    s=''.join(map(str,prefix));sw=''.join(map(str,suffix))
    assert ctxt(sw)==s and p==par
    shape=enclose(sw[::-1],(Q(1,4),Q(4,5)))
    assert rawShape[0]<=shape[0]<=shape[1]<=rawShape[1]
    shapes.append(shape)
    raw=[None]*len(boxes)
    for e,row in enumerate(tr):
        u=ext[e]
        if not row: assert not legal(s+u); continue
        assert legal(s+u)
        for j,label in zip(row[-2:],pair(s,p,u)):
            if raw[j] is None:raw[j]=label
            assert raw[j]==label
            a,b=val(*label)
            assert boxes[j][0]<=a<=b<=boxes[j][1],(i,j,label)
    assert all(z is not None for z in raw)
    allraw.append(raw)
    labels.append(dict(summary=s,labels=[[pool.setdefault(z,len(pool)),70] for z in raw]))
for i,(par,rawShape,boxes,tr) in enumerate(S):
    for e,row in enumerate(tr):
        if not row:continue
        j,sp,tag,div,_,_=row
        if not tag:continue
        a,b,c,d0=matrix(ext[e])
        if c==0:
            tagroles[tag].add(('rat',d0));continue
        label=allraw[j][S[j][3][0][-2]]
        pa,pb,pc=polynomial(*label)
        A,B,C=pa,pb*c-2*pa*d0,pa*d0*d0-pb*c*d0+pc*c*c
        g=gcd(A,B,C)*(-1 if A<0 else 1)
        A,B,C=A//g,B//g,C//g
        u,v=val(*label)
        u,v=2*A*(d0+c*u)+B,2*A*(d0+c*v)+B
        assert (u>0 and v>0) or (u<0 and v<0)
        tagroles[tag].add(('poly',A,B,C,int(u>0)))
assert all(len(vals)==1 for vals in tagroles.values())
(d/'periodic-labels.json').write_text(json.dumps(dict(labelPool=list(pool),states=labels)))
(d/'shape-tags.json').write_text(json.dumps(dict(shapes=shapes,tags={k:next(iter(v)) for k,v in tagroles.items()}),default=str))
print(f'{n} shapes, {sum(len(x) for x in allraw)} raw labels in {len(pool)} label classes, {len(tagroles)} derivative tags')
