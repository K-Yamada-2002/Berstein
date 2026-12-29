
"""One-sided neighborhoods and actual gaps at the alternating points."""
from fractions import Fraction as F
from math import isqrt

S = 10**32
D = 208
z = isqrt(3*S*S)
assert z*z < 3*S*S < (z+1)**2
ROOT = (F(z,S), F(z+1,S))
ALPHA = tuple(x-1 for x in ROOT)
BETA = tuple(x/2 for x in ALPHA)
MU = tuple(1/(2+x)**2 for x in ROOT[::-1])
assert F(3,100) < F(42,100)*MU[0] and MU[1]<1
assert F(26,100)**2 < MU[0]


def place(chart):
    # Normalized coordinate of alpha in the limiting chart at 5.
    _,_,m,n,u,v=chart.box[5]
    a,b=ALPHA
    r,t=BETA
    assert m<=n<a<b<u<=v and 0<r<t
    lo=(a-n)*(1+r*u)/((v-m)*(1+r*b))
    hi=(b-m)*(1+t*v)/((u-n)*(1+t*a))
    assert F("0.917929752")<lo<hi<F("0.917929753")
    return lo,hi


def lower_side(root,chart,skip):
    lo,hi=place(chart)
    i=2*(5*42+5)*419
    out=[]
    with (root/"rows").open("rb") as f:
        for _ in range(i):
            next(f)
        for k in range(419):
            t=list(map(int,next(f).split()))
            if chart.cuts[k+1]<F(26,100):
                continue
            bits={z for a,b in zip(t[::2],t[1::2]) for z in range(a,b)
                  if (i+k,z) not in skip}
            out.append(bits)
    assert len(out)==234
    assert F(190,D) < lo < hi < F(191,D)
    assert F(103,D) < lo-F(42,100) < hi-F(3,100) < F(185,D)
    center=side=0
    for p,q in zip(out,out[1:]):
        if 190 in p&q:
            center+=1
        else:
            assert set(range(103,185)) <= p&q
            side+=1
    return dict(center=center,side=side)


def outer(chart,n=4):
    # All depth-n cylinders of the ordinary graph at 5.
    nodes=[("",5)]
    for _ in range(n):
        nodes=[(w+str(d),j) for w,i in nodes for d,j in
               enumerate(chart.next[i],1) if j>=0]
    a,b=ALPHA
    r,t=BETA
    values=[]
    for w,i in nodes:
        x,y=chart.box[i][2],chart.box[i][5]
        for d in reversed(w):
            x,y=1/(int(d)+y),1/(int(d)+x)
        lo=x/(1+t*x)-b/(1+r*b)
        hi=y/(1+r*y)-a/(1+t*a)
        assert lo<hi
        values.append((w.startswith("12"),lo,hi))
    return values


def gap(chart,angles,offset):
    t,u=map(F,angles)
    a,b=map(F,offset)
    assert 0<t<u<1 and 0<a<b
    test=[(a*MU[0],b*MU[1]),(a*MU[0]**2,b*MU[1]**2),(0,b*MU[1]**3)]
    words=outer(chart)
    limit=max(h for _,_,h in words)
    assert 0<limit and (1+u)*limit<a
    margin=a-(1+u)*limit
    count=0
    for p,x,y in words:
        for q,z,w in words:
            if p and q:
                continue
            l=x+min(t*z,u*z)
            h=y+max(t*w,u*w)
            for r,s in test:
                assert h<r or s<l,(angles,r,s,l,h)
                margin=min(margin,max(r-h,l-s))
            count+=1
    return dict(angles=angles,offset=offset,words=len(words),pairs=count,
                margin_scaled_1e12=int(10**12*margin))


def gaps(chart):
    return [gap(chart,[".4948",".4954"],[".397",".4"]),
            gap(chart,[".5379",".5381"],[".392",".393"])]
