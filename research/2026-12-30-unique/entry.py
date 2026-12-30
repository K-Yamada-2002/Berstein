"""Closed ratio intervals with a single winning pair and strict margins."""
from functools import lru_cache
import json
from anchors import anchors,endpoint,greedy,GRAPHS,T,stop,integer,F

# At the left endpoint use the listed pair, up to and including the next cut.
# Each block ends with a sentinel. Use millionths for the ratio.
UNIT=10**6
SWITCH={
    ("cp35",0):[
        (9800,"231113","23113",1),
        (52214,"2232","3133",1),
        (57133,"221213","231111",0),
        (60287,"231113","231111",1),
        (135578,"23113","23313",1),
        (310000,)],
    ("nine",0):[
        (9800,"231113","23113",1),
        (52632,"231112","21132",0),
        (59642,"231113","2322",1),
        (71165,"231113","231111",1),
        (136715,"23113","23313",1),
        (310000,)],
    ("cp35",1):[
        (18800,"133","113",1),
        (143601,"133","1113",0),
        (250711,"133","1211",1),
        (631410,"133","1212",1),
        (797630,"133","122",1),
        (860214,"1211","133",1),
        (UNIT,)],
    ("nine",1):[
        (18800,"133","113",1),
        (144576,"133","123",1),
        (415213,"133","1211",1),
        (636515,"133","1212",1),
        (803293,"133","122",1),
        (860242,"1211","133",1),
        (UNIT,)]
}


@lru_cache(maxsize=None)
def partition(u):
    n=(32,5)[u.u]
    return {w:u.cylinder(m,j) for j,m,w in stop(u.g,u.i,(1,0,0,1),"",n)}


def one(x,y,a,b,k,l,r):
    # k=1 means the upper end in inward coordinates (the minimum fraction).
    assert k in (0,1) and 0<l<=r<=UNIT
    C,E=partition(x),partition(y)
    vx=endpoint(x.g,x.I,x.i,a,k==0)
    vy=endpoint(y.g,y.I,y.i,b,k==0)
    xp,xq=C[a][2*k:2*k+2]
    yp,yq=E[b][2*k:2*k+2]
    # If we are outside one repeated block, a normalized distance is at
    # least 4.38 or 2.29 on that side before applying the ratio.
    e,f=(4380000,2290000)[x.u],(4380000,2290000)[y.u]
    lower=lambda t:UNIT*xp+t*yp
    upper=lambda t:UNIT*xq+t*yq
    margin=min(lower(l),e*T-upper(r),f*(T//UNIT)*l-upper(l),f*(T//UNIT)*r-upper(r))
    assert margin>0,(x.u,y.u,a,b,k,l,r,"outside",margin)
    swap=False
    sides=[0,0]
    for u,(p,_,_,q) in C.items():
        for v,(s,_,_,t) in E.items():
            if (u,v)==(a,b): continue
            # A final half-open row has exactly one tie at the excluded end.
            if r==UNIT and (u,v)==(b,a) and a!=b:
                assert x is y and k==1 and xp>yq and (a,b)==("1211","133")
                margin=min(margin,xp-yq)
                swap=True
                sides[0]+=1
                continue
            # Same strict separation at both ends.
            lo=min(lower(h)-UNIT*q-h*t for h in (l,r))
            hi=min(UNIT*p+h*s-upper(h) for h in (l,r))
            assert max(lo,hi)>0,(x.u,y.u,a,b,k,l,r,u,v,lo,hi)
            margin=min(margin,max(lo,hi))
            sides[int(hi>0)]+=1
    assert sum(sides)==len(C)*len(E)-1
    return dict(pair=[a,b],high=k,limits=[l,r],open_end=swap,entry=[vx,vy],margin=margin,others=sides)


def test(name):
    A,B=charts=anchors(name)
    g,I=A.g,A.I
    count,n=greedy(g,I)
    outside=[x.outside() for x in charts]
    parts=[]
    for u,x in enumerate(charts):
        rows=SWITCH[name,u]
        assert rows[0][0]==(9800,18800)[u] and rows[-1]==((310000,UNIT)[u],)
        for (l,a,b,k),y in zip(rows[:-1],rows[1:]):
            d=one(x,x,a,b,k,l,y[0])
            p,q=d["entry"]
            assert p[0]!=q[0] and d["open_end"]==(u==1 and y[0]==UNIT)
            parts.append(d)
    same=one(A,A,"231113","231113",1,310000,UNIT)
    mixed=one(A,B,"231113","133",1,6000,6020)
    for d in (same,mixed):
        assert d["entry"]==[(1,"2311133"),(1,("2311133" if d==same else "133"))]
    x,X=A.derivative("2311133",B)
    y,Y=B.derivative("133",B)
    assert F(6000,UNIT)<x/Y<=X/y<F(6020,UNIT)
    return dict(name=name,greedy=count,max_path=n,outside=outside,
                sizes=[len(partition(x)) for x in charts],
                A_to_B=integer(x,X),B_to_B=integer(y,Y),ratio=integer(x/Y,X/y),
                same=same,mixed=mixed,switches=parts)


if __name__=="__main__":
    print(json.dumps([test(name) for name in GRAPHS],indent=2))
