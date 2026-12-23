"""Independent rational donor geometry, on the fixed Bud chart.
No log/derivative bound, no C++ integer rounding."""
from fractions import Fraction as F
from pathlib import Path
import hashlib, json
from itertools import product

Q=2**40
lines=Path('chart').read_text().splitlines()
N,W,D,T,q=map(int,lines[0].split()); assert q==Q
axes=[list(map(int,l.split())) for l in lines[1:N+1]]
cuts=list(map(lambda s:F(int(s),Q),lines[N+1].split()))
parts=list(map(int,lines[N+2].split()))
rows=[tuple(zip(*[iter(map(int,s.split()))]*2)) for s in Path('rows').read_text().splitlines()]
assert len(rows)==2*N*N*W

def box(a,b): return (F(a,Q),F(b,Q))
def mul(a,b): return (a[0]*b[0],a[1]*b[1]) # nonnegative
def div(a,b): assert b[0]>0; return (a[0]/b[1],a[1]/b[0])
def sub(a,b): return (a[0]-b[1],a[1]-b[0])
def factor(a,b,r):
    return ((1+r*a[0])/(1+r*b[1]),(1+r*a[1])/(1+r*b[0]))
def img(w,x):
    for d in reversed(w): x=(1/(d+x[1]),1/(d+x[0]))
    return x
def states(i,w=(),limit=5):
    yield w,i
    if parts[i]>=0: yield w,parts[i]
    if len(w)<limit:
        for d,t in enumerate(axes[i][:3],1):
            if t>=0: yield from states(t,w+(d,),limit)
def axis(i,w,j,shape):
    _,_,_,_,_,m0,m1,M0,M1=axes[i]
    m,M=box(m0,m1),box(M0,M1)
    _,_,_,_,_,u0,u1,v0,v1=axes[j]
    u,v=img(w,box(u0,u1)),img(w,box(v0,v1))
    if len(w)%2: u,v=v,u
    # Precalculated rounded hull extrema: exact true u,v lie within these boxes,
    # with the additional semantic condition m <= u <= v <= M.
    def coord(x,r):
        a=div((max(F(0),x[0]-m[1]),x[1]-m[0]),sub(M,m))
        z=mul(a,factor(M,x,r))
        return max(F(0),z[0]),min(F(1),z[1])
    a,b=shape
    # Width monotone factor product. Within m<=u<=v<=M first factor
    # increases in r; second decreases.
    k=div(sub(v,u),sub(M,m))
    lower=mul(mul(k,factor(M,v,a)),factor(m,u,b))[0]
    upper=mul(mul(k,factor(M,v,b)),factor(m,u,a))[1]
    assert 0<lower<=upper
    return (coord(u,a),coord(v,a)),(coord(u,b),coord(v,b)),(lower,upper)
def reflect(z): return tuple((1-x[1],1-x[0]) for x in reversed(z))
def coord_mix(x,y,t): return (x+t*y)/(1+t)
def idx(k,a,b,parity):
    ab=a*N+b if k<0 else b*N+a
    return (2*ab+parity+1)*W+(k if k<0 else -1-k)
def cut(k): return cuts[W*T+k*T] if k<=0 else 1/cut(-k)
def ranges(i,j,s,wx,ax,wy,ay,shape1,shape2,rlo,rhi):
    x0,x1,w=axis(i,wx,ax,shape1); y0,y1,t=axis(j,wy,ay,shape2)
    if s: y0,y1=reflect(y1),reflect(y0)
    lower,upper=rlo*t[0]/w[1],rhi*t[1]/w[0]
    if lower<cut(-W) or upper>cut(W): return
    ks=[k for k in range(-W,W) if lower<cut(k+1) and upper>cut(k)]
    # Include touching bins as well (stronger than needed).
    ks=[k for k in range(-W,W) if lower<=cut(k+1) and upper>=cut(k)]
    parity=s^((len(wx)+len(wy))%2)
    allowed=[(0,D)]
    for k in ks:
        rr=rows[idx(k,ax,ay,parity)]
        flip=(len(wx)%2)^(parity and k>=0)
        if flip: rr=[(D-b,D-a) for a,b in reversed(rr)]
        allowed=[(max(a,c),min(b,d)) for a,b in allowed for c,d in rr if max(a,c)<min(b,d)]
    for a,b in allowed:
        def knot(z,k,e): return (D-k)*z[0][e]/D+k*z[1][e]/D
        l=max(coord_mix(knot(x1,a,1),knot(y1,a,1),t) for t in (rlo,rhi))
        h=min(coord_mix(knot(x0,b,0),knot(y0,b,0),t) for t in (rlo,rhi))
        if l<h: yield l,h,wx,wy,ax,ay,ks,a,b
def cover(ds,need):
    out=[]
    for a,b in need:
        x=F(a,D); end=F(b,D)
        while x<end:
            best=max((d for d in ds if d[0]<=x<d[1]),key=lambda d:d[1],default=None)
            if best is None: return None,x
            out.append(best); x=best[1]
    return out,None

def run(n):
    g,k=divmod(n,W); i,j,s=g//2//N,g//2%N,g%2; k-=W
    ds=[]
    for (wx,ax),(wy,ay) in product(states(i),states(j)):
        if not 0<len(wx)+len(wy)<=5: continue
        ds.extend(ranges(i,j,s,wx,ax,wy,ay,box(*axes[i][3:5]),box(*axes[j][3:5]),cut(k),cut(k+1)) or [])
    cert,failed=cover(ds,rows[n]); print('root',n,i,j,s,k,'donors',len(ds),'chain',None if cert is None else len(cert),'first uncovered',failed)
    if cert:
        for l,h,wx,wy,ax,ay,ks,a,b in cert: print(float(l),float(h),wx,wy,ax,ay,ks,a,b)
        Path('packet.json').write_text(json.dumps([dict(lo=str(l),hi=str(h),left=wx,right=wy,leftstate=ax,rightstate=ay,bins=ks,band=[a,b]) for l,h,wx,wy,ax,ay,ks,a,b in cert],indent=2)+'\n')
if __name__=='__main__': run(1593)
