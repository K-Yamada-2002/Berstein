"""Upper pressure by convex interpolation. Generalizes the 27 December check."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
import json

T = 10**11


def upper(x, s):
    a, b = x.numerator, x.denominator
    p, q = (2*s).as_integer_ratio()
    l, h = 0,T
    y = T**q * a**p
    z = b**p
    while h-l>1:
        m=(h+l)//2
        if z*m**q>=y:
            h=m
        else:
            l=m
    assert z*(h-1)**q < y <= z*h**q
    return h


def edges(x,bans):
    prefixes=sorted({''}|{w[:i] for w in bans for i in range(len(w))})
    def edge(v):
        if any(v.endswith(b) for b in bans):
            return -1
        return prefixes.index(max((p for p in prefixes if v.endswith(p)),key=len))
    return [[edge(u+str(d)) for d in range(1,x+1)] for u in prefixes]


def check_bans(x,bans,limit):
    a=Q(1,x+1)
    b=1/(1+a)
    assert a<=1/(x+b)
    @lru_cache(None)
    def segment(w):
        if not w:
            return a,b
        q,r=segment(w[1:])
        d=int(w[0])
        return 1/(d+r),1/(d+q)
    def bound(w):
        return max(int(d)+segment(w[:i][::-1])[0]+segment(w[i+1:])[0]
                   for i,d in enumerate(w))
    out={}
    for ban in bans:
        h=bound(ban)
        if h<=limit:
            # Check all possible two-letter contexts on each side.
            h=min(bound(''.join(t[:2])+ban+''.join(t[2:]))
                  for t in product('1234'[:x],repeat=4))
        assert h>limit,(ban,h)
        out[ban]=str(h)
    return out


def run(x,bans,limit,s,mesh=48,rounds=28):
    limit,s=Q(limit),Q(s)
    bans=bans.split()
    exclusions=check_bans(x,bans,limit)
    transition=edges(x,bans)
    interpolation=[]
    for i in range(mesh+1):
        row=[]
        for k in range(1,x+1):
            v=Q(mesh,k*mesh+i)
            m,rem=divmod(mesh*v.numerator,v.denominator)
            n=min(m+1,mesh)
            assert ((v.denominator-rem)*m+rem*n)==v.numerator*mesh
            row.append((m,n,v.denominator-rem,rem,v.denominator,upper(v,s)))
        interpolation.append(row)

    def apply(z):
        result=[]
        for state in transition:
            row=[]
            for weights in interpolation:
                total=0
                for dest,(i,j,a,b,c,r) in zip(state,weights):
                    if dest>=0:
                        y=z[dest]
                        total+=(r*(a*y[i]+b*y[j])+T*c-1)//(T*c)
                row.append(total)
            result.append(row)
        return result
    f=[[T]*(mesh+1) for _ in transition]
    for _ in range(rounds):
        f=apply(f)
    g=apply(f)
    pairs=[(a,b) for u,v in zip(f,g) for a,b in zip(u,v)]
    assert all(0<b<a for a,b in pairs)
    ratio=max((b*T+a-1)//a for a,b in pairs)
    assert ratio<T
    return dict(digits=x,ceiling=str(limit),exponent=str(s),bounds=exclusions,
                states=len(f),mesh=mesh,steps=rounds,scale=T,ratio=ratio,
                slack=min(a-b for a,b in pairs))


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('enable assertions')
    print(json.dumps([
        run(3,'131 2313 3132 21323 32312','4.116','0.66'),
        run(3,'1312 2131 1313 3131','4.218','0.679'),
        run(3,'1313 3131','4.32','0.697'),
        run(4,'14 24 41 42 343 434 334 433 31313','4.52173','0.705')
    ],indent=2))
