"""Choose the sign at one arm in the projection at two constant tails."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json
import sys

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/"2026-12-28-projective"))
from cover import Table, adj, raw, multiply, PAD

K=10**12
A=414213562373
C=353553390593
GUESSES=HERE/"moves.txt"


def evals(table,pair,sign,k,first,last,r,s,z,w):
    u,v=pair
    i,j=table.state("2"+u),table.state("2"+v)
    assert min(i,j)>=0
    a,b,c,d=multiply(raw(u),adj(table.charts[i]))
    e,f,g,h=multiply(raw(v),adj(table.charts[j]))
    m=(-1)**len(u)
    n=m*sign*(-1)**len(v)
    e*=n
    g*=n
    # C^t H D, H for (p_r-z) + sign*T*(p_s-w).
    def entry(x,y,u,v):
        left=x*r+y*K
        right=u*s+v*K
        return (m*(x*K*K-z*left)*right,m*sign*left*(u*K*K-w*right))
    P=entry(a,c,f,h)
    Q=entry(b,d,e,g)
    G=entry(a,c,e,g)
    Z=tuple(-t for t in entry(b,d,f,h))
    idx=table.address(i,j,int(n<0),k) if k<12 else table.address(j,i,int(n<0),23-k)
    assert (first,last) in table.rows[idx]
    if n<0 and k>=12:
        first,last=36-last,36-first
    result=[]
    for p,q,mixed,height in zip(P,Q,G,Z):
        total=p+q
        rad=p*table.rho[j]+q*table.rho[i]
        S=table.unit
        def pos(a):
            x,y=2*a-36,72
            return height*y*y-total*x*y-mixed*x*x
        result.append((total,
            S*PAD*q-(table.cuts[k]*PAD-S)*total,
            (table.cuts[k+1]*PAD+S)*total-S*PAD*q,
            rad+S*mixed,rad-S*mixed,pos(first),-pos(last)))
    return zip(*result)


def gap(word):
    a,b,c,d=raw(word)
    p,q=sorted((F(a*x+b,c*x+d) for x in (F(1,4),F(4,5))))
    if K*p>A+1:
        return 1,p-F(A+1,K)
    assert K*q<A
    return -1,F(A,K)-q


def interval(table,item,eps):
    sign,u,v,k,a,b=item
    assert sign in (-1,1) and 0<=k<24
    lo,hi=F(1,3),F(1)
    gapmin=F(1)
    for pre in ("","2"):
        pair=(pre+u,pre+v)
        for word in pair:
            side,dist=gap(word)
            assert side==(-1)**len(pre)*gap(word[len(pre):])[0]
            gapmin=min(gapmin,dist)
        for i,j,x,y in product((-eps,eps),repeat=4):
            fs=evals(table,pair,sign,k,a,b,A+i,A+j,C+x,C+y)
            for l,(t,f) in enumerate(fs):
                if l==0:
                    assert t+f>0 and 3*t+f>0
                if f>0:
                    lo=max(lo,F(-t,f))
                elif f<0:
                    hi=min(hi,F(-t,f))
                else:
                    assert t>=0
                if not lo<hi:
                    return None
    return lo,hi,gapmin


def read(path):
    for line in path.read_text().splitlines():
        s,u,v,k,a,b=line.split()
        yield int(s),u,v,int(k),int(a),int(b)


def collect(moves,eps,needed):
    table=Table()
    assert table.width==12 and table.grid==36
    assert (A+K)**2<2*K*K<(A+1+K)**2 and 8*C*C<K*K<8*(C+1)**2
    for r in (A-eps,A+eps):
        for x in (A,A+1):
            assert abs(F(x*K,K*K+r*x)-F(C,K))<F(eps,2*K)
    out=[]
    for sign in (-1,1):
        starts=[]
        for item in moves:
            if item[0]!=sign:
                continue
            w=interval(table,item,eps)
            if w is not None:
                starts.append((*w,item))
        at=F(1,3)
        chain=[]
        while at<1:
            used=[v for v in starts if v[0]<=at<v[1]]
            if not used:
                if needed:
                    raise AssertionError((sign,at))
                return None
            v=max(used,key=lambda r:r[1])
            chain.append(v)
            at=v[1]
        out.append(chain)
    return out


def check():
    moves=list(read(GUESSES))
    eps=10**6
    chains=collect(moves,eps,True)
    assert len(moves)==sum(map(len,chains))
    dist=min(z[2] for u in chains for z in u)
    assert dist>F(1,300)
    a,b,c,d=raw("2"*8)
    assert F(A-eps,K)<F(b,d)<F(a+b,c+d)<F(A+eps,K)
    assert c+d==1393 and (c+d)**2<2*10**6
    return dict(eps=str(F(eps,K)),minimum_displacement=str(dist),
                counts=list(map(len,chains)),
                ranges=[[[str(a),str(b)] for a,b,_,_ in c] for c in chains])


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    print(json.dumps(check(),indent=2))
