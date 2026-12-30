"""First displacement for two finite unions, uniform over geometric scales."""
from pathlib import Path
from math import isqrt
import sys
import json
if not __debug__:
    raise SystemExit("enable assertions")
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/"2026-12-30-chambers"))
from corner import model,endpoint,inner,Q,K,F
from images import stop,hulls,bounds

S=10**14
A=isqrt(2*S*S)
assert A*A<2*S*S<(A+1)**2 and 100*S<Q
P=10**7
PLAN={
    # special words, k cap, |t| cap, split, outside, upper bound for D
    6: ("311","1113",1716000,216000,45000,1235000,1256710),
    26: ("31113","111321",294400,37000,10000,1212000,1255710)
}


def z(x):
    # x is an integer at scale Q. Return Z(x/Q) at scale S, rounded.
    return S*(S*(Q+x)-Q*A)//(S*(Q+x)+Q*A)


def numbers(name,q):
    g,o=model(name)
    w,v,k,tmax,cut,pad,d=PLAN[q]
    x=endpoint(g,o,w,False)[0]
    y=endpoint(g,o,v,True)[0]
    assert x==K(-1,F(1,4))
    assert y=={6:K(F(-7,5),F(2,5)),26:K(F(2380,3707),F(-2,3707))}[q]
    rows={c:(z(a),z(b)) for a,b,c in inner(name,q)}
    assert all(-S//10<a<b<S//8 and a+6<b for a,b in rows.values())
    # Error <= 3 at either endpoint. Take an enclosing box for a,b.
    a,b=rows[w][0],rows[v][1]
    assert (b-a+6)*P<S*d<(b-a+10**8)*P
    assert a+3<0<b-3
    assert (abs(a+b)+6)**2+4*(a+3)*(b-3)<0
    assert 2*d*d<1780000**2 and tmax*P>=k*d
    assert (cut*P)**2>k*k*(d*d-pad*pad)
    return rows,a,b


def rects(rows):
    # [l,r] x [a,b] gives an interval of u values.
    for l,r in rows.values():
        for a,b in rows.values():
            if b-l<-S//100:
                continue
            x,y=r-3,a+3
            X,Y=l+3,b-3
            yield ((y-x)*S*P,(x+y)*S,abs(x*y),
                   (Y-X)*S*P,(X+Y)*S,abs(X*Y))


def chain(table,cap,pad,cut,end):
    low,high=end
    v=(cap*cap*1780000+P*P-1)//(P*P)
    # integer coordinates for t, v. Units P^-1.
    assert v*P*P>=cap*cap*1780000
    count=0
    worst=(0,None)

    def prove(m,n):
        nonlocal count,worst
        count+=1
        cells=[]
        for l,j,b,r,h,d in table:
            lo=l-min(j*m,j*n)+b*v
            hi=r-max(h*m,h*n)-d*v
            if lo<=hi and hi>=0:
                cells.append((lo,hi))
        p=0
        limit=(pad*S*S if n<=-cut or m>=cut else
               (high-low)*S*P-min((low+high)*S*m,(low+high)*S*n)+abs(low*high)*v)
        num=0
        for a,b in sorted(cells):
            if a>p:
                break
            if b>p:
                p=b
                num+=1
            if p>=limit:
                if num>worst[0]:
                    worst=(num,[m,n])
                return
        assert m+1<n,(m,n,p/(S*S*P),limit/(S*S*P))
        j=(m+n)//2
        prove(m,j)
        prove(j,n)

    return prove,lambda:dict(tiles=(count+3)//2,worst=worst,v=v)


def extra(name,q):
    g,o=model(name)
    left,right=PLAN[26][:2]
    h=hulls(g)
    a,b=[],[]
    for i,m,w in stop(g,o,(1,0,0,1),"",q):
        if w.startswith((left,right)):
            l,r=bounds(m,h[i])
            (a if w.startswith(left) else b).append((z(l),z(r)))
    assert a and b
    return [(x,y) for x in a for y in b]


def side(a,b,x,y):
    # Lower and upper bounds, in ticks, for the cleared difference
    # between (x,y) and the chosen (a,b). Monotone in k^2 after clearing.
    d=y-x-(b-a)
    n=(b-a)*x*y-(y-x)*a*b
    e=(P**2*S**2)
    k=PLAN[6][2]
    t=k*k*n//e
    return d+min(0,t)-32,d+max(0,t+1)+32


def separate(a,b,cells,los,his):
    above=below=0
    for (l,r),(L,R) in cells:
        if side(a,b,l,R)[1]<los:
            below+=1
        else:
            assert side(a,b,r,L)[0]>his
            above+=1
    return [below,above]


def verify(name,q):
    rows,a,b=numbers(name,q)
    w,v,cap,tmax,cut,pad,d=PLAN[q]
    table=list(rects(rows))
    # Reach at least the lower end of the distinguished interval.
    prove,report=chain(table,cap,pad,cut,(rows[w][1]-3,rows[v][0]+3))
    for i,j in ((-tmax,-cut),(-cut,cut),(cut,tmax)):
        prove(i,j)
    rest=((x,y) for i,x in rows.items() for j,y in rows.items() if (i,j)!=(w,v))
    counts=separate(a,b,rest,-5*10**9,45*10**7)
    assert sum(counts)==len(rows)**2-1
    small=separate(a,b,extra(name,150),-301*10**6,-229*10**6) if q==26 else None
    return dict(model=name,q=q,hulls=len(rows),a=a,b=b,sides=counts,
                extra=small,**report())


if __name__=="__main__":
    print(json.dumps([verify(model,q) for q in PLAN for model in ("cp35","nine")],indent=2))
