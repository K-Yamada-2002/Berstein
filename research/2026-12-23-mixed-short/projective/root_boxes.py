"""Certify a physical all-2 past point and an open parameter neighborhood.

A fixed projective cell must contain the entire image of each parameter
box. All raw homogeneous entries are multi-affine, so all extrema of the
projectively normalized coordinates occur at corner points when the
denominator is positive. This checks actual r,s,t,z neighborhoods.
"""
from fractions import Fraction as F
from itertools import product
import json,sys
from certify import Graph,Table,trans
from bisect import bisect_right

def configs(G,T):
    i,j=G.hi,G.hj
    def affine(i):
        a,b=G.hl[i];return ((b-a)/2,(b+a)/2,0,1)
    R=(F('0.41421355'),F('0.41421358'))
    assert (1+R[0])**2<2<(1+R[1])**2
    found={}
    for t in [F('0.72'),F('0.83'),F('0.91'),F('1.07'),F('1.17'),F('1.35')]:
        dt=F(1,10**8)
        for iz in range(20,181):
            z=F(iz,100);dz=F(1,10**6)
            box=(R,R,(t-dt,t+dt),(z-dz,z+dz))
            pts=[]
            for r,s,t0,z0 in product(*box):
                H=(s+t0*r-z0*r*s,1-z0*r,t0-z0*s,-z0)
                A,B,C,D=trans(affine(i),H,affine(j))
                if B<0:A,B,C,D=-A,-B,-C,-D
                if B<=0 or C==0:break
                sg=0 if C>0 else 1
                sign=1 if C>0 else -1
                L=B+abs(C);pts.append((sg,(A/L,abs(C)/L,(D+sign*A)/L)))
            if len(pts)!=16 or len({p[0] for p in pts})!=1:continue
            vals=list(zip(*(p[1] for p in pts)));ranges=[(min(v),max(v)) for v in vals]
            kk=[]
            for cuts,(a,b) in zip(T.cuts(),ranges):
                k=bisect_right(cuts,a)-1
                if k<0 or k+1>=len(cuts) or not cuts[k]<a<=b<cuts[k+1]:break
                kk.append(k)
            if len(kk)!=3:continue
            key=(i,j,pts[0][0],*kk)
            if T.data[T.idx(*key)]:
                found[key]={'key':key,'r':list(map(str,R)),'s':list(map(str,R)),
                         't':list(map(str,box[2])),'height':list(map(str,box[3])),
                         'projective_ranges':[[str(a),str(b)] for a,b in ranges]}
    return list(found.values())
if __name__=='__main__':
    G=Graph(sys.argv[1]);T=Table(sys.argv[2],G)
    print(json.dumps(configs(G,T),indent=2))
