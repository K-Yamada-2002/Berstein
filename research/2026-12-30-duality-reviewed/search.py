"""Exact outer hulls for a restricted family in duality (12).
Use normalized a=f*r^2 where r is the smallest realizable past of a state.
Factor f positive rational, f>=1, f*r_hi^2<=1.
All hull endpoints are evaluated on the same 2^-55 grid as the source.
Pad each arm by half the desired normalized tolerance + 2 ticks:
this is a superset of the exact padded arm.
"""
import sys
from math import gcd
from pathlib import Path
from fractions import Fraction as F
import os
sys.path.insert(0,str(Path(os.environ["BERSTEIN_OWNER"])/"research/2026-12-30-duality"))
from forced import reverse
from images import Q,UNIT,model,hulls,nextstep
G,O=model("cp35"); H=hulls(G); R=reverse(G)
def directed(i,mat,r,f):
    a,b,c,d=mat
    def fn(t):
        u,v=a*t+b*UNIT,c*t+d*UNIT
        return Q*f.numerator*r*r*u//(f.denominator*UNIT*(UNIT*v+r*u))
    return tuple(sorted(map(fn,H[i])))
def hull(i,f,k):
    lo,hi=R[i][0]
    assert f>=1 and f*hi**2<=UNIT**2
    pad=Q>>(k+1); stack=[(i,(1,0,0,1))]; out=[]
    while stack:
        v,m=stack.pop()
        a,b=directed(v,m,lo,f)
        # For true r, each endpoint moves <2 ticks: r uncertainty 1024*2^-100,
        # derivative <= 2f on x,r∈[0,1], f<=16, so 2^55 times error <<1.
        # Outer hull padded by pad+2; splitting to width<=2pad is an efficiency choice.
        if b-a<=2*pad:
            out.append((a-pad-2,b+pad+2))
        else:
            stack.extend((j,p) for _,j,p in nextstep(G,v,m))
    out.sort(); merged=[]
    for a,b in out:
        if merged and a<=merged[-1][1]:
            merged[-1]=(merged[-1][0],max(b,merged[-1][1]))
        else: merged.append((a,b))
    return merged
if __name__=='__main__':
    k=int(sys.argv[1]); pairs=[]
    if len(sys.argv)>2:
        for spec in sys.argv[2:]:
            i,n,d=map(int,spec.split(':'));pairs.append((i,F(n,d)))
    else:
        sizes=sorted((directed(i,(1,0,0,1),R[i][0][0],F(1))[1]-directed(i,(1,0,0,1),R[i][0][0],F(1))[0],i) for i in range(len(G)))
        for _,i in sizes[:16]:
            for f in map(F,('1','9/8','5/4','3/2','7/4','2','5/2','3','4')):
                if f*R[i][0][1]**2<=UNIT**2:pairs.append((i,f))
    print(k,len(pairs))
    for i,f in pairs:
        a=hull(i,f,k)
        print(i,f.numerator,f.denominator,len(a),*(x for v in a for x in v))
