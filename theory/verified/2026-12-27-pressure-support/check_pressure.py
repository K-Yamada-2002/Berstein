"""Exact independent pressure upper bounds: only final positive test vectors matter."""
from fractions import Fraction as Q
from functools import lru_cache
import json
D0=10**11
@lru_cache(None)
def fac(a,b,p,q):
    # Upper grid for (b/a)^(p/q); choose first integer by exact tests.
    lhs=a**p; rhs=b**p*D0**q
    lo,hi=0,D0
    while hi-lo>1:
        k=(hi+lo)//2
        if k**q*lhs>=rhs: hi=k
        else: lo=k
    assert (hi-1)**q*lhs<rhs<=hi**q*lhs
    return hi

def states(bans):
    P=sorted({''}|{w[:i] for w in bans for i in range(len(w))})
    T=[]
    for p in P:
        row=[]
        for j in '123':
            z=p+j
            row.append(-1 if any(z.endswith(w) for w in bans) else P.index(max((v for v in P if z.endswith(v)),key=len)))
        T.append(row)
    return T

def certificate(bans,s,mesh=192,rounds=40):
    T=states(bans)
    e=2*s
    data=[]
    for i in range(mesh+1):
        row=[]
        for k in range(1,4):
            a=k*mesh+i
            j,r=divmod(mesh**2,a)
            # The exact next ratio is mesh/a. Convex interpolate at j/mesh.
            row.append((j,min(mesh,j+1),a-r,r,a,fac(a,mesh,e.numerator,e.denominator)))
        data.append(row)
    def apply(w):
        out=[]
        for state,row in enumerate(T):
            v=[]
            for i,params in enumerate(data):
                total=0
                for target,(j,k,a,b,c,f) in zip(row,params):
                    if target<0: continue
                    num=f*(a*w[target][j]+b*w[target][k]); den=c*D0
                    total+=(num+den-1)//den
                v.append(total)
            out.append(v)
        return out
    w=[[D0]*(mesh+1) for _ in T]
    for _ in range(rounds): w=apply(w)
    z=apply(w)
    pairs=[(a,b) for w1,z1 in zip(w,z) for a,b in zip(w1,z1)]
    assert all(0<b<a for a,b in pairs)
    rho=max((10**12*b+a-1)//a for a,b in pairs)
    assert rho<10**12
    return dict(bans=bans,exponent=str(s),mesh=mesh,rounds=rounds,states=len(T),rho_upper_numerator=rho,rho_denominator=10**12,min_slack=min(a-b for a,b in pairs),vector=w)
if __name__=='__main__':
    cases=[([],Q(199,282)),('131 2313 3132 21323 32312'.split(),Q(33,50)),('131 2313 3132 21323 32312 21322 22312'.split(),Q(327,500))]
    print(json.dumps([certificate(b,s) for b,s in cases],indent=2))
