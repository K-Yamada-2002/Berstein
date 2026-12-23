"""Recover the original exact shape boxes, measure how many independent
derivative enclosures suffice, and identify non-syntactic tag coincidences."""
from pathlib import Path
from hashlib import sha256
from functools import lru_cache
from fractions import Fraction as Q
from collections import Counter,defaultdict
import sys,json
from direct_cert import source,enclose,matrix
D=Path(sys.argv[1])
N,off,ps,ext,S,*_=source(D)
M=json.loads((D/'candidate.json').read_text())
L=json.loads((D/'periodic-labels.json').read_text())
original=(D/'generate-selective.py').read_text()
needle=' ext=[\'\']'
assert original.count(needle)==1
env={'__name__':'input_builder'}
exec(original.replace(needle,' globals()[\'shape_result\']=shape\n'+needle),env,env)
dat,meta=env['proof_data'](M['forbidden'],2,4,10,32,140,Q(51,50),10,False)
assert sha256(dat.encode()).hexdigest()==sha256((D/'base.dat').read_bytes()).hexdigest()
shape=env['shape_result']
shapes=[]
for i,(p,r,raw,tr) in enumerate(S):
    key=tuple(M['geometry'][i])
    q=shape[key]
    assert r[0]<=q[0]<=q[1]<=r[1]
    shapes.append(q)
@lru_cache(None)
def raw_label(i,k,n):
    id=L['states'][i]['labels'][k][0]
    p,c=L['labelPool'][id]
    return enclose((p+c*(n+1))[:n],(Q(2637,10000),Q(7914,10000)))
@lru_cache(None)
def extmat(w):return matrix(w)
G=Counter()
caps=[]
tags=defaultdict(set)
fail=[]
for i,(p,r,raw,tr) in enumerate(S):
    origin=tr[0][-2]
    for e,row in enumerate(tr):
        if not row:continue
        j,sp,tag,der,_,_=row
        jroot=S[j][3][0][-2]
        word=ext[e]
        a,b,c,d=extmat(word)
        for ρ in shapes[i]:
            z=(Q(c)+d*ρ)/(Q(a)+b*ρ) if False else (Q(c)+ρ*a)/(Q(d)+ρ*b)
            assert shapes[j][0]<=z<=shapes[j][1],(i,j,e)
        if tag:
            v=L['states'][j]['labels'][jroot][0]
            tags[tag].add((d,c,v if c else 0))
        depths=[]
        for n in [24,30,40,60,90]:
            xlo,xhi=raw_label(i,origin,n)
            ylo,yhi=raw_label(j,jroot,n)
            if tag:
                mn=(1/(Q(d)+c*yhi))**2
                mx=(1/(Q(d)+c*ylo))**2
            else:
                def at(r,x,y):return ((1+r*x)/(d+c*y+r*(b+a*y)))**2
                mn=min(at(r,xlo,yhi) for r in shapes[i])
                mx=max(at(r,xhi,ylo) for r in shapes[i])
            if der[0]<=mn<=mx<=der[1]:
                G[n]+=1
                caps.append(n)
                break
        else: fail.append((i,e,j,tag,mn,mx,der))
print('derivative depths',G,'failed',len(fail),flush=True)
print('tags',{k:sorted(x) for k,x in tags.items() if len(x)>1},flush=True)
if fail: print(fail[:2]);raise SystemExit(1)
tag_poly={}
for tag,ff in tags.items():
    C,Dcoef,i=sorted(ff)[0]
    if Dcoef==0:
        assert ff=={(C,0,0)}
        tag_poly[tag]=["rat",C]
        continue
    f0=None
    for C,Dcoef,i in sorted(ff):
        u,v,w=env["polynomial"](tuple(L["labelPool"][i]))
        A,B,Cc=u,v*Dcoef-2*u*C,u*C*C-v*Dcoef*C+w*Dcoef*Dcoef
        from math import gcd
        g=gcd(A,B,Cc)
        if A<0:g=-g
        A,B,Cc=[q//g for q in (A,B,Cc)]
        p,c=L["labelPool"][i]
        a,b=enclose((p+c*33)[:32],(Q(2637,10000),Q(7914,10000)))
        x,y=2*A*(C+Dcoef*a)+B,2*A*(C+Dcoef*b)+B
        assert (x>0 and y>0) or (x<0 and y<0)
        f=["poly",A,B,Cc,int(x>0)]
        assert f0 is None or f==f0
        f0=f
    tag_poly[tag]=f0
D.joinpath('shape-tags.json').write_text(json.dumps(dict(shapes=shapes,tags=tag_poly,
    tagRoles={k:sorted(x) for k,x in tags.items()},depths=G),default=str,separators=(',',':'))+'\n')
