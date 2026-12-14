"""Disprove a uniform chart-cell cover at a specified parameter point when possible.

Use the union of ALL compatible child-bin bits, and outward bounds on each
donor's physical band. A hole here is a fixed-mask, fixed-menu obstruction;
it is not a spectral gap or a claim the parameter point is physically visited.
"""
from bisect import bisect_left,bisect_right
from fractions import Fraction as Q
from functools import cache
from itertools import product
from pathlib import Path
import argparse,json

D=2**48

def add(A,B):return A[0]+B[0], A[1]+B[1]
def sub(A,B):return A[0]-B[1], A[1]-B[0]
def mul(A,B):
    z=[a*b for a,b in product(A,B)]
    return min(z),max(z)
def div(A,B):
    assert B[0]>0
    return mul(A,(1/B[1],1/B[0]))

def parse(p):
    it=iter(Path(p).read_text().split())
    assert next(it)=="FREIMAN_DYADIC_GRAPH_V1"
    z=lambda:int(next(it))
    box=lambda:(Q(z(),D),Q(z(),D))
    n,e,L,H,T,P,_=(z() for _ in range(7))
    assert -L==H and T==64
    B=[box() for _ in range(T)]
    pairs=[(z(),z(),z()) for _ in range(P)]
    grid=[box() for _ in range(H-L+2)]
    sides=[]
    for i in range(n):
        box();parity=z();shape=box();anchor,N=z(),z()
        tails=[box() for _ in range(N)]
        trans=[]
        for _ in range(e):
            target=z()
            if target<0:trans.append(None);continue
            spine,constant=z(),z()
            der=box();box();box()
            trans.append((target,spine,constant,der,z(),z()))
        sides.append((parity,shape,anchor,tails,trans))
    assert next(it,None) is None
    return n,H,B,pairs,grid,sides

if __name__=="__main__":
    p=argparse.ArgumentParser()
    for k in ["data","mask","cuts"]:p.add_argument(k)
    for k in ["geom","bin","slice","atom"]:p.add_argument(k,type=int)
    p.add_argument("--parts",type=int,default=8)
    p.add_argument("--degree",type=int,default=0)
    a=p.parse_args()
    n,w,bands,pairs,grid,sides=parse(a.data)
    M=Path(a.mask).read_bytes()
    assert len(M)==n*n*w*8
    cuts=list(map(int,Path(a.cuts).read_text().split()))
    assert cuts[0]==w; fine=cuts[1]
    starts=[grid[i][0] for i in range(2*w)]
    ends=[grid[i+1][1] for i in range(2*w)]
    idx=2+2*(2*w*fine+a.bin*fine+a.slice)
    rlo,rhi=Q(cuts[idx+1],D),Q(cuts[idx+2],D)
    assert 0<rlo<rhi
    # Dyadic-rational cuts are enclosing the true grid. Pick interior ratios.
    ratios=[(1-t)*rlo+t*rhi for t in (Q(1,8),Q(1,2),Q(7,8))]
    L,R=divmod(a.geom,n)
    if a.degree:
        depth=lambda i:0 if i==0 else 1 if i<4 else 2 if i<13 else 3 if i<40 else 4
        prior={(i,j) for i,j,s in pairs if not s}
        pairs += [(i,j,0) for i,j in product(range(1,121),repeat=2)
            if depth(i)+depth(j)<=a.degree and (i,j) not in prior]
    @cache
    def bits(g,k):
        if k>=0:g=(g%n)*n+g//n;k=-1-k
        off=8*(g*w+w+k)
        return int.from_bytes(M[off:off+8],"little")
    assert bits(a.geom,a.bin)>>a.atom&1
    @cache
    def runs(mask):
        c=[]
        for j in range(64):
            if mask>>j&1:
                if c and c[-1][1]==j:c[-1]=(c[-1][0],j+1)
                else:c.append((j,j+1))
        return c
    @cache
    def Z(i,r,k):
        parity,s,anchor,ts,_=sides[i]
        if k==anchor:return Q(0),Q(0)
        x,b=ts[k],ts[anchor]
        rr=(r,r)
        ans=mul(sub(x,b),div(add((Q(1),Q(1)),mul(rr,b)),add((Q(1),Q(1)),mul(rr,x))))
        return (-ans[1],-ans[0]) if parity else ans
    def E(i,r,move,j):
        t=sides[i][4][move]
        x,y=Z(i,r,t[4]),Z(i,r,t[5]);q=Q(j,64)
        return (1-q)*x[0]+q*y[0],(1-q)*x[1]+q*y[1]
    def pairband(r,x,y,i,j,l,h):
        u=E(L,x,i,l);v=E(R,y,j,l);s=E(L,x,i,h);t=E(R,y,j,h)
        return u[0]+r*v[0],u[1]+r*v[1],s[0]+r*t[0],s[1]+r*t[1]
    @cache
    def choice(r):
        RR=(r,r); result=[]
        for i,j,sp in pairs:
            X,Y=sides[L][4][i],sides[R][4][j]
            if X is None or Y is None or sp and not(X[1] and Y[1]):continue
            y=RR if X[2] and X[2]==Y[2] else mul(RR,div(Y[3],X[3]))
            k0=bisect_left(ends,y[0])-w;k1=bisect_right(starts,y[1])-w
            c=0
            for k in range(k0,k1):c|=bits(X[0]*n+Y[0],k)
            if c:result.append((i,j,runs(c)))
        return result
    def samples(s):
        lo,hi=sides[s][1]
        return [lo+(hi-lo)*Q(i,a.parts) for i in range(a.parts+1)]
    tests=0; best=None
    for r,x,y in product(ratios,samples(L),samples(R)):
        tests+=1
        _,lo,hi,_=pairband(r,x,y,0,0,a.atom,a.atom+1)
        if lo>=hi:continue
        outer=[]
        for i,j,ks in choice(r):
            for u,v in ks:
                p,_,_,q=pairband(r,x,y,i,j,u,v)
                if q>lo and p<hi:outer.append((p,q))
        p=lo
        for q,z in sorted(outer):
            if q>p:break
            p=max(p,z)
        if p<hi:
            q=min(q,hi) if outer and q>p else hi
            if q>p and (best is None or q-p>best[0]):
                best=q-p,r,x,y,p,q,len(outer)
    result={"geom":a.geom,"bin":a.bin,"slice":a.slice,"atom":a.atom,"extra_degree":a.degree,
      "tests":tests,"fixed_mask_obstruction":bool(best)}
    if best:
        width,r,x,y,p,q,N=best
        result|={"width":str(width),"width_approx":float(width),"point":[str(r),str(x),str(y)],
          "gap":[str(p),str(q)],"donor_bands":N}
    print(json.dumps(result))
