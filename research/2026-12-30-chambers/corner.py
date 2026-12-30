"""The three contact equations and the remaining strict inequalities."""
from pathlib import Path
import sys
import json
from field import K,sq,norm,sqrt_floor,solve,act,period,transpose,row,side,F

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/"2026-12-30-duality"))
from images import Q,model,hulls,bounds,stop

PEAKS=(("311","23",1),("221","11113",-1),("113","132",1))
ETA=sq(K(51,-10))
assert 0<ETA<F(1,10000)


def follow(g,i,w):
    for c in w:
        i=g[i][int(c)-1]
        assert i>=0
    return i


def endpoint(g,o,w,high):
    i=follow(g,o,w)
    high=high^(len(w)%2==1)
    u=w
    seen={}
    while (i,high) not in seen:
        seen[i,high]=len(u)
        t=(min if high else max)(j for j,p in enumerate(g[i],1) if p>=0)
        u+=str(t)
        i=g[i][t-1]
        high=not high
    k=seen[i,high]
    a,b=u[:k],u[k:]
    assert follow(g,o,a)==follow(g,o,a+b)==i
    return act(a,period(b)),a,b,i


def inner(name="cp35",cap=6):
    g,o=model(name)
    h=hulls(g)
    data=[]
    for i,m,w in stop(g,o,(1,0,0,1),"",cap):
        a,b=bounds(m,h[i])
        assert b-a>4
        data.append((a,b,w))
    return sorted(data)


def axes(name):
    g,o=model(name)
    records=[]
    for a,b,p in PEAKS:
        x=endpoint(g,o,a,p<0)
        y=endpoint(g,o,b,p>0)
        records.append((x,y,p))
    A=[row(x[0],y[0]) for x,y,p in records]
    z=solve(A,[y[0]-x[0] for x,y,p in records])
    B=[[p*t for t in a] for a,(_,_,p) in zip(A,records)]
    c=solve(transpose(B),[2*z[0],z[1],z[2]])
    assert min(c)>0 and norm(z)<K(9)/400
    assert all(side(z,x[0],y[0])==0 for x,y,p in records)
    return records,B,z,c


def verify(name):
    records,B,z,c=axes(name)
    cells=inner(name)
    assert len(cells)==28
    req={(a,b):p for a,b,p in PEAKS}
    intervals={w:(K(F(a-2,Q)),K(F(b+2,Q))) for a,b,w in cells}
    for (a,b,_),(x,y,p) in zip(PEAKS,records):
        for w,u,l in ((a,x,p<0),(b,y,p>0)):
            q=intervals[w][int(l)]
            assert abs(u[0]-q)<=F(4,Q)
    # Each expression is increasing in x and decreasing in y.
    signs=[]
    slack=K(1)
    for u,(a,b) in intervals.items():
        for v,(d,e) in intervals.items():
            if (u,v) in req:
                continue
            pos=side(z,a,e)
            neg=-side(z,b,d)
            assert max(pos,neg)>0
            slack=min(slack,max(pos,neg))
            signs.append(1 if pos>0 else -1)
    assert len(signs)==781
    d=[solve(B,[int(q==j) for q in range(3)]) for j in range(3)]
    return dict(name=name,
                contacts=[dict(x=x[0].data(),y=y[0].data(),left=x[1:],right=y[1:],sign=p)
                          for x,y,p in records],
                z=[a.data() for a in z],normal=[a.data() for a in c],
                norm_squared=norm(z).data(),norm_floor_45=sqrt_floor(norm(z),45),
                inverse_max_floor=max(abs(a) for r in d for a in r).floor(8),
                slack_floor=slack.floor(12),positive=signs.count(1),negative=signs.count(-1))


if __name__=="__main__":
    data=[verify(s) for s in ("cp35","nine")]
    assert data[0]["z"]==data[1]["z"]
    print(json.dumps(data,indent=2))
