"""Data-only verification of both orientations for 11,508 levels."""
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from hashlib import sha256
from itertools import product
from pathlib import Path
import gzip
import json

HERE = Path(__file__).resolve().parent
ORIGINAL = HERE.parent / "2026-12-14-balanced-rational" / "pairs.txt.gz"
EXTRA = HERE.parents[1] / "theory/verified/2026-12-27-rational-extension"
DIGITS = "123"
J = Q(5,19), Q(19,24)
BANS = {"F": ("131","2132","2312","2313","3132"), "S": ("131",)}


def inputs():
    lines = gzip.decompress(ORIGINAL.read_bytes()).decode().splitlines()
    for name in ("below","above"):
        edits = (EXTRA / ("compact-"+name) / "overlay.txt").read_text().splitlines()
        new = {s.split()[0]:s for s in edits}
        for file in sorted((EXTRA / name).glob("pairs-[0-9][0-9].txt")):
            for row in file.read_text().splitlines():
                lines.append(new.get(row.split()[0],row))
    digest = sha256(("\n".join(lines)+"\n").encode()).hexdigest()
    assert digest == "816d881ccb9c5635a21d1c7c20412304c60499e6b363fcaf3b68698291bdb555"
    data = {Q(row.split()[0]):row.split()[1:] for row in lines}
    targets = {Q(a,b) for b in range(1,301)
               for a in range((41*b+9)//10,113*b//25+1)}
    assert len(lines)==len(data)==len(targets)==11508 and set(data)==targets
    return data


def product2(m,n):
    a,b,c,d=m
    e,f,g,h=n
    return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h


def adj(m):
    a,b,c,d=m
    return d,-b,-c,a


def dual(m):
    a,b,c,d=m
    return d,-c,-b,a


def canon(m):
    return m if next(z for z in m if z)>0 else tuple(-z for z in m)


@lru_cache(maxsize=50000)
def matrix(word):
    a,b,c,d=1,0,0,1
    for k in map(int,word[::-1]):
        a,b,c,d=c,d,a+k*c,b+k*d
    return a,b,c,d


def relation(q,u,v):
    n=q.denominator
    s=(-n,q.numerator-3*n,0,n)
    return canon(product2(adj(matrix(u)),product2(s,matrix(v))))


@lru_cache(maxsize=30000)
def segment(word):
    a,b,c,d=matrix(word)
    return tuple(sorted((a*z+b)/(c*z+d) for z in J))


def bulk(rule):
    banned=BANS[rule]
    r=2 if rule=="F" else 1
    assert {w[::-1] for w in banned}==set(banned)
    assert min(map(len,banned))>r and max(map(len,banned))<=2*r+1
    return max(3+segment(w[:r][::-1])[1]+segment(w[r+1:])[1]
               for z in product(DIGITS,repeat=2*r+1) for w in ("".join(z),)
               if w[r]=="3" and not any(b in w for b in banned))


def starts(words):
    frontier={""}
    while any(len(s)<4 for s in frontier):
        frontier={v for s in frontier
                  for v in ([s] if len(s)==4 else [(s+w)[:4] for w in words])}
    return frontier


def safe_extensions(rule,stem,words):
    # No forbidden word may end beyond the stem. Every suffix can stop.
    bans=BANS[rule]
    size=max(map(len,bans))-1
    def safe(old,new):
        w=old+new
        return all(not w[:i].endswith(bans) for i in range(len(old)+1,len(w)+1))
    tails=[stem[-size:]]
    for s in tails:
        assert any(safe(s,p+"2"*size) for p in ("","1","2","3","11","22","33"))
        for z in words:
            assert safe(s,z),(stem,words,s,z)
            last=(s+z)[-size:]
            if last not in tails:
                tails.append(last)
    return len(tails)


def guards(rule,q,u,v,A,B,ceiling):
    assert set(u+v+"".join(A+B))<=set(DIGITS)
    assert min(len(u),len(v)) >= (2 if rule=="F" else 1)
    left=starts(A)
    right=starts(B)
    margin=q-max(ceiling,2+2*J[1])
    z=u[::-1]+"3"+v
    sites=0
    for i,c in enumerate(z):
        if c!="3" or i==len(u):
            continue
        r=2 if rule=="F" else 1
        sites+=1
        if r<=i<len(z)-r and not any(b in z[i-r:i+r+1] for b in BANS[rule]):
            continue
        past=z[:i][::-1]
        future=z[i+1:]
        h=3+max(segment(past+w)[1] for w in left)+max(segment(future+w)[1] for w in right)
        margin=min(margin,q-h)
    assert margin>0,(rule,q,u,v,margin)
    return margin,sites,safe_extensions(rule,u,A)+safe_extensions(rule,v,B)


def audit():
    data=inputs()
    for d in DIGITS:
        l,h=segment(d)
        assert J[0] <= l < h <= J[1]
    top={s:bulk(s) for s in BANS}
    seen=set()
    types=Counter()
    min_margin=Q(1)
    sites=contexts=maxcost=maximum=0
    for row in (HERE/"dual.txt").read_text().splitlines():
        t,kind,e,f=row.split()
        q=Q(t)
        assert q not in seen
        seen.add(q)
        tag,u,v,a,b,c,d=data[q]
        assert tag in ("F","S","X","Y")
        rule={"X":"S","Y":"F"}.get(tag,tag)
        if kind=="S":
            rule=kind
            h,k=e,f
        else:
            assert kind in ("0","1")
            x,y=((a,b),(c,d))[int(kind)]
            h=u+x*6+("" if e=="-" else e)+x[::-1]*6
            k=v+y*6+("" if f=="-" else f)+y[::-1]*6
        assert min(map(len,(u,v,h,k,a,b,c,d)))>0
        M=relation(q,u,v)
        N=relation(q,h,k)
        assert canon(dual(M))==N,(q,M,N)
        assert a[0]!=c[0] and b+d!=d+b
        A=(a,c)
        B=(b,d)
        C=tuple(w[::-1] for w in A)
        D=tuple(w[::-1] for w in B)
        for i,j,T,P,R in ((u,v,M,A,B),(h,k,N,C,D)):
            for m,n in zip(P,R):
                assert product2(matrix(m),T)==product2(T,matrix(n))
            gap,s,r=guards(rule,q,i,j,P,R,top[rule])
            min_margin=min(min_margin,gap)
            sites+=s
            contexts+=r
        maximum=max(maximum,len(h),len(k))
        z=sum(matrix(a)[2:])*sum(matrix(c)[2:])
        assert z<2**50
        maxcost=max(maxcost,z)
        types[kind]+=1
    assert seen==set(data)
    return dict(levels=len(seen),kinds=dict(types),bulk={r:str(x) for r,x in top.items()},
                noncentral_stem_tests=sites,exit_contexts=contexts,
                gap_lower=str(min_margin),max_product=maxcost,max_dual_stem=maximum,
                dual_sha256=sha256((HERE/"dual.txt").read_bytes()).hexdigest())


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    print(json.dumps(audit(),indent=2))
