#!/usr/bin/env python3
"""Small independent Fraction sanity test of raw past-shape transition keys.

Reads chart only; does not check any donor row coverage or closed descent.
"""
from fractions import Fraction as F
from pathlib import Path
import json,sys

def chart(path):
    z=list(map(int,Path(path).read_text().split()))
    n,w,D,t,Q=z[:5];i=5
    axes=[]
    for k in range(n):
        row=z[i:i+9];i+=9
        axes.append((row[:3],tuple(row[3:5])))
    i+=w*t+1
    rest=z[i:]
    partial=rest[:n] if rest else [-1]*n
    second=rest[n:] if len(rest)>n else [-1]*n
    assert len(partial)==len(second)==n
    return Q,axes,partial,second
def mul(a,b):
    return tuple(a[2*i]*b[j]+a[2*i+1]*b[2+j] for i in range(2) for j in range(2))
def image(m,x):
    a,b,c,d=m
    return (a*x+c)/(b*x+d)
def cuts(lo,hi,g):
    return [lo+(hi-lo)*i//g for i in range(g+1)]
def floor(x):return x.numerator//x.denominator
def ceil(x):return -floor(-x)

def run(path):
    Q,axes,P,S=chart(path)
    n=len(axes);nd=nz=0
    transitions=[]
    for i,(row,(lo,hi)) in enumerate(axes):
        for d,j in enumerate(row,1):
            if j<0:continue
            nd+=1
            m=(0,1,1,d)
            want=axes[j][1]
            exact=sorted(image(m,F(x,Q))*Q for x in (lo,hi))
            assert want[0]<=exact[0]<=exact[1]<=want[1]
            transitions.append((i,j,m))
        for j in (P[i],S[i]):
            if j<0:continue
            nz+=1;assert P[j]<0 and S[j]<0
            assert axes[j][1][0]<=lo<=hi<=axes[j][1][1]
            transitions.append((i,j,(1,0,0,1)))
    choices=0;outward_extras=0;singleton_endpoints=0
    # All grid combinations, including coarse/fine asymmetry, for each legal
    # move. This tests boundary inclusion, exact and rounded selectors, and
    # matching the source S-grid projection size to child shape grids.
    for i,j,m in transitions:
        for gp in (1,2,4,8,16):
            base=cuts(*axes[i][1],gp)
            for gc in (1,2,4,8,16):
                dest=cuts(*axes[j][1],gc)
                for x0,x1 in zip(base,base[1:]):
                    a,b=sorted(image(m,F(x,Q))*Q for x in (x0,x1))
                    exact=[k for k,(l,h) in enumerate(zip(dest,dest[1:])) if l<=b and h>=a]
                    rounded=[k for k,(l,h) in enumerate(zip(dest,dest[1:])) if l<=ceil(b) and h>=floor(a)]
                    assert exact and set(exact)<=set(rounded)
                    assert dest[exact[0]]<=a and b<=dest[exact[-1]+1]
                    assert exact==list(range(exact[0],exact[-1]+1))
                    choices+=1;outward_extras+=len(rounded)-len(exact)
                    singleton_endpoints+=sum(F(x)==a or F(x)==b for x in dest)
    # Direct compare product composition against recursive Mobius update.
    # Test every legal path through three digit moves from each whole hull;
    # add either possible zero-digit restriction after the final move.
    composed=0
    for i,(_,base) in enumerate(axes):
        frontier=[(i,(1,0,0,1),'')]
        for depth in range(4):
            new=[]
            for j,m,w in frontier:
                for x in base:
                    y=F(x,Q)
                    for d in w:y=1/(int(d)+y)
                    assert image(m,F(x,Q))==y
                    for k in [j]+[k for k in (P[j],S[j]) if k>=0]:
                        lo,hi=axes[k][1]
                        assert F(lo,Q)<=y<=F(hi,Q)
                        composed+=1
                if depth<3:
                    new.extend((k,mul(m,(0,1,1,d)),w+str(d)) for d,k in enumerate(axes[j][0],1) if k>=0)
            frontier=new
    return dict(states=n,digit_edges=nd,zero_edges=nz,
                grid_images=choices,rounded_extra_cells=outward_extras,
                grid_endpoint_hits=singleton_endpoints,composed_endpoint_tests=composed)
print(json.dumps({Path(p).parent.name:run(p) for p in sys.argv[1:]},indent=2))
