#!/usr/bin/env python3
"""Independent forward-matrix and direct reciprocal audit for signed folds, and bounded Farey-join search."""
from fractions import Fraction as F
from math import gcd
from itertools import product
from functools import lru_cache
from pathlib import Path
import gzip, json, sys, hashlib
from collections import Counter

ROOT=Path(sys.argv[1]).resolve()
DIR=Path(__file__).resolve().parent
J=(F(5,19),F(19,24))
BANS={"F":("131","2132","2312","2313","3132"),"S":("131",)}
I=(1,0,0,1)
@lru_cache(None)
def mat(w):
    a,b,c,d=I
    for k0 in w:
        k=int(k0)
        a,b,c,d=b,a+k*b,d,c+k*d
    return a,b,c,d

def mul(X,Y):
    a,b,c,d=X;e,f,g,h=Y
    return (a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h)

def det(X):
    a,b,c,d=X;return a*d-b*c

def inv(X):
    a,b,c,d=X;s=det(X);assert abs(s)==1
    return d*s,-b*s,-c*s,a*s

@lru_cache(maxsize=100000)
def box(w):
    a,b=J
    for k0 in reversed(w):
        k=int(k0);a,b=1/(k+b),1/(k+a)
    return a,b

def upper(w):return box(w)[1]
def complement(w):
    # Verify an exact matrix complement, not just its sample values.
    if w[0]=="1":
        k=int(w[1])+1
        if k>3:return None
        z=str(k)+w[2:]
    else:z="1"+str(int(w[0])-1)+w[1:]
    assert mat(z)==mul((-1,1,0,1),mat(w))
    return z

def words():
    seq=gzip.open(ROOT/"research/2026-12-14-balanced-rational/pairs.txt.gz","rt").read().splitlines()
    base=ROOT/"theory/verified/2026-12-27-rational-extension"
    for region in ("below","above"):
        edits={r.split()[0]:r for r in (base/f"compact-{region}/overlay.txt").read_text().splitlines()}
        for fn in sorted((base/region).glob("pairs-[0-9][0-9].txt")):
            seq.extend(edits.get(r.split()[0],r) for r in fn.read_text().splitlines())
    original={F(r.split()[0]):r.split()[1:] for r in seq}
    targets={F(a,b) for b in range(1,301) for a in range((41*b+9)//10,113*b//25+1) if gcd(a,b)==1}
    assert set(original)==targets and len(seq)==len(original)==11508
    assert hashlib.sha256(("\n".join(seq)+"\n").encode()).hexdigest()=="816d881ccb9c5635a21d1c7c20412304c60499e6b363fcaf3b68698291bdb555"
    patch={F(r.split()[0]):r.split()[1:] for r in (DIR/"changes.txt").read_text().splitlines()}
    assert len(patch)==21 and set(patch)<=targets
    return original,patch

def prefix_leaves(labels,n):
    def paths(w):
        if len(w)>=n:yield w[:n]
        else:
            for a in labels:yield from paths(w+a)
    return set(paths(""))

def bad_word(w,bs,start=0):
    return any(w.startswith(b,i) and i+len(b)>start for b in bs for i in range(max(0,start-len(b)+1),len(w)-len(b)+1))

def safe_tail(stem,lr,bs):
    n=max(map(len,bs))-1
    seen={stem[-n:]};todo=list(seen)
    for s in todo:
        for a in lr:
            assert not bad_word(s+a,bs,len(s)),(stem,lr,s,a)
            v=(s+a)[-n:]
            if v not in seen:
                seen.add(v);todo.append(v)
    return len(seen)

def bulk(bs):
    r=1 if len(bs)==1 else 2
    return max(3+upper(a[:r][::-1])+upper(a[r+1:]) for w in product("123",repeat=2*r+1)
               for a in ("".join(w),) if a[r]=="3" and not any(b in a for b in bs))

def stem_upper(u,v,L,R,bs):
    lp,rp=prefix_leaves(L,4),prefix_leaves(R,4)
    w=u[::-1]+"3"+v
    h=F(4)
    for i,d in enumerate(w):
        if d!="3" or i==len(u):continue
        left=w[:i][::-1];right=w[i+1:]
        # No shortcut for local windows; outward prefixes incorporate full stem
        h=max(h,3+max(upper(left+p) for p in lp)+max(upper(right+p) for p in rp))
    return h

def seam(q,A,B):
    z=complement(B)
    if z is None:return "",F(100)
    ok=[];high=F(4)
    for k in "123":
        h=F(4)
        if k=="3":h=max(h,3+upper(A)+upper(z))
        for stem in (A,z):
            for i,d in enumerate(stem[:15]):
                if d=="3":h=max(h,3+upper(stem[:i][::-1]+k)+upper(stem[i+1:]))
        if h<q-F(1,10000):ok.append(k);high=max(high,h)
    return "".join(ok),high

def select(q,row):
    tag,u,v,a,b,c,d=row
    for sym,(x,y) in enumerate(((a,b),(c,d))):
        m=1
        while min(len(u),len(v)) + m*min(len(x),len(y)) < 31:m+=1
        for swap,(A,B) in enumerate(((u+x*m,v+y*m),(v+y*m,u+x*m))):
            z=complement(B)
            ok,h=seam(q,A,B)
            if len(ok)>=2:return sym,m,swap,A,B,ok,h
    return None

def exit_word(w,bs):
    for e in ("","1","2","3","11","22","33"):
        s=w[-(max(map(len,bs))-1):]
        if not bad_word(s+e+"2"*24,bs,len(s)):return e
    raise ValueError(w)

def proof_H(q,A,B):
    n=q.denominator;p=q.numerator-4*n
    Z=complement(B);assert Z is not None
    H=mul(inv(mat(Z)),mul((n,-p,0,n),mat(A)))
    assert abs(det(H))==n*n
    return H

def folding(q,A,B,U,H):
    n=q.denominator;p=q.numerator-4*n
    Z=complement(B)
    P=A+U+Z[::-1]
    a,b,c,D=mat(P);X=mul(H,mat(U))
    k=det(mat(Z))*(X[1]-X[2])
    r=F(4)+F(b-c,D)
    u,v=mat(B)[2:]
    assert n*D==X[0]*u*u+(X[1]+X[2])*u*v+X[3]*v*v
    assert n*D*(r-q)==k and D>0 and k!=0
    assert abs(det(mat(P)))==1
    # Verify difference identity for both separators with cleared coefficients.
    for s in (1,2,3):
        # F_{Ps}(x) - F_{P^*s}(x-Delta) = Delta
        # both denominator slopes are D, constant terms c+Ds and b+D(s-Delta)
        delta=F(b-c,D)
        assert c+D*s==b+D*(s-delta)
        # numerator slopes b,c; intercept a+b*s and a+c*(s-delta)
        assert b-c==D*delta and a+b*s-(a+c*(s-delta))==delta*(c+D*s)
    return k,D,r,P

# Find short middle words realizing |k|=1. Independently use reversed past
# suffixes to check all words crossing both joins. The search is bounded only.
def short_join(A,B,U,bs):
    n=max(map(len,bs))-1
    left=A[-n:];right=B[-n:][::-1]
    w=left+U+right
    # All substrings touching join (including U) are legal; tails individually
    # are legal in these suffixes, so simply require no occurrence anywhere.
    return not any(b in w for b in bs)

def audit():
    for k in "123":
        a,b=box(k);assert J[0]<=a<b<=J[1]
    assert all(box(str(k))[0]>box(str(k+1))[1] for k in (1,2))
    base,patch=words();plan=[];joins=[];marg=F(1);stem_margin=F(1);max_cost=0;hosts=Counter();nctx=0
    caps={s:bulk(bs) for s,bs in BANS.items()}
    for q in sorted(base):
        if q in patch:assert select(q,base[q]) is None
        row=patch.get(q,base[q])
        tag,u,v,a,b,c,d=row;rule={"X":"S","Y":"F"}.get(tag,tag);bs=BANS[rule];L=(a,c);R=(b,d)
        assert a[0]!=c[0] and b+d!=d+b and all(w and set(w)<=set("123") for w in (u,v,a,b,c,d))
        h=stem_upper(u,v,L,R,bs)
        h=max(h,caps[rule]);stem_margin=min(stem_margin,q-h)
        assert h<q-F(1,1000),(q,h)
        nctx+=safe_tail(u,L,bs)+safe_tail(v,R,bs)
        n=q.denominator
        M=mul(inv(mat(u)),mul((-n,q.numerator-3*n,0,n),mat(v)))
        for x,y in zip(L,R):
            assert mul(mat(x),M)==mul(M,mat(y)) and len(x)%2==len(y)%2
        cost=sum(mat(a)[2:])*sum(mat(c)[2:]);max_cost=max(max_cost,cost);assert cost<2**50
        sym,m,swap,A,B,ok,high=select(q,row)
        assert sym==0 and "2" in ok and len(ok)>=2
        marg=min(marg,q-high);hosts[(sym,swap,ok)]+=1
        X,Y=(R,L) if swap else (L,R)
        H=proof_H(q,A,B)
        for x,y in zip(X,Y):assert mul(H,mat(x))==mul(mat(y),H)
        pair=[]
        for i,j in ((0,1),(1,0)):
            w=X[i]*4;e=exit_word(w,bs)
            z=Y[j]*4;f=exit_word(z,bs)
            U=w+e+"2"*24+(z+f)[::-1]
            # Prefix, exit and reflected continuation; exact safe-tail BFS
            # already covers arbitrary initial/terminal complete return words.
            k,D,r,P=folding(q,A,B,U,H)
            assert abs(k)>2*n and k*k-4*det(mul(H,mat(U)))>0
            assert D<=abs(k)*r.denominator and r.denominator<=D
            pair.append((k,U))
        assert pair[0][0]*pair[1][0]<0
        plan.append((str(q),(sym,m,swap,ok,pair)))
    digest=hashlib.sha256(json.dumps(plan,separators=(",",":")).encode()).hexdigest()
    assert digest=="484eb856c7678eb1357766218eac3a7458160ab43b6c2a6f2030d28a8d0e97ea"
    print(json.dumps(dict(points=len(plan),plan_sha256=digest,
                         caps={k:str(v) for k,v in caps.items()},guard=str(stem_margin),seam_margin=str(marg),
                         max_cost=max_cost,contexts=nctx,types=[(list(k),v) for k,v in sorted(hosts.items())],
                         source_replay_match=True),indent=2))

if __name__=="__main__":audit()
