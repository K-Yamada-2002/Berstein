"""Two isolated tied products, either choice of field and either side."""
import json
from component import GRAPHS
from entry import anchors,stop,endpoint,T

# Field index, upper in Z, stopping denominator, prefixes.
TIES=((0,0,10,"1113","322"),(0,1,10,"11211","213"),
      (1,0,5,"1213","133"),(1,1,5,"1113","1213"))


def two(b,field,high,cut,w,v):
    C={u:b.cylinder(m,j) for j,m,u in stop(b.g,b.i,(1,0,0,1),"",cut)}
    assert w!=v
    X,Y=tuple(C[k][2*high:2*high+2] for k in (w,v))
    gap=max(X[0]-Y[1],Y[0]-X[1])
    assert gap>0
    l,r=X[0]+Y[0],X[1]+Y[1]
    margin=min(l,2*T-r)
    sides=[0,0]
    for p,x in C.items():
        for q,y in C.items():
            if (p,q) in ((w,v),(v,w)):
                continue
            lo,hi=l-x[3]-y[3],x[0]+y[0]-r
            margin=min(margin,max(lo,hi))
            sides[int(hi>0)]+=1
    assert margin>0 and sum(sides)+2==len(C)**2
    heads=[endpoint(b.g,b.I,b.i,t,high==0) for t in (w,v)]
    assert all(j==field for j,h in heads)
    return dict(field=field,upper=high,cut=cut,words=[w,v],paths=heads,
                gap=gap,level=[l,r],others=sides,margin=margin)


def check(name):
    b=anchors(name)[1]
    return dict(name=name,rows=[two(b,*spec) for spec in TIES])


if __name__=="__main__":
    print(json.dumps([check(k) for k in GRAPHS],indent=2))
