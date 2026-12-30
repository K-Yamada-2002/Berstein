"""Independent inward gaps at arbitrarily many scales, in both graphs."""
import json
from itertools import product
from corner import K,F,PEAKS,axes,verify,follow,solve,transpose,model,hulls,bounds,Q,row
from field import matrix,norm,sqrt_floor
from images import nextstep

BANDS=((1180,1420),(1596,1650),(1050,1300))  # billionths
W=F(17,10**7)
T=F(21,10**7)
L=10**14
PIXEL=L//10**8
C=10**7


def geometry(name):
    values=verify(name)
    assert values["slack_floor"]>69*10**6
    rec,B,z,c=axes(name)
    inverse=transpose([solve(B,[int(i==j) for i in range(3)]) for j in range(3)])
    assert max(sum(map(abs,r)) for r in inverse)<85
    assert min(c)>F(6,10)
    assert abs(z[0])<F(48,1000) and abs(z[2])<F(47,1000)
    for x,y in product((K(1)/4,K(4)/5),repeat=2):
        assert sum(map(abs,solve(transpose(B),row(x,y))))<7
    return rec,B,z,c


def depart(g,o,h,prefix,suffix,x,b):
    # Lower bound at the first deviation, exhaustive in its place and digit.
    d=K(1)
    for k in suffix:
        u=follow(g,o,prefix)
        for c,j,m in nextstep(g,u,matrix(prefix)):
            if c==k: continue
            lo,hi=bounds(m,h[j])
            d=min(d,b*(K(F(lo-2 if b>0 else hi+2,Q))-x))
        prefix+=k
    return d


def cover(g,o,h,w,data,b):
    x,u,p,i=data
    assert u.startswith(w) and u and p
    assert abs(1/(x-x.conj()))<1011
    a=depart(g,o,h,w,u[len(w):],x,b)
    d=depart(g,o,h,u,p,x,b)
    assert a>F(22,10**7) and d>F(22,10**11)
    # For each pair, one side has b>0.  Check a separating point there.
    if b>0:
        assert w==u and 0<1/(x-x.conj())<1
        hi=bounds(matrix(u),h[i])[1]
        assert F(4,10**4)<K(F(hi-2,Q))-x<K(F(hi+2,Q))-x<F(6,1000)
    q=x.floor(14)
    def go(i,m):
        lo,hi=bounds(m,h[i])
        lo=(lo-2)*L//Q
        hi=(hi+2)*L//Q+1
        l,r=(lo-q-1,hi-q) if b>0 else (q-hi,q+1-lo)
        assert r>=0
        if l>T*L:
            return
        if r-l<=PIXEL:
            yield max(l,0),min(r,int(T*L))
            return
        for _,j,k in nextstep(g,i,m):
            yield from go(j,k)
    out=list(go(i,matrix(u)))
    assert out and all(0<=a<=b for a,b in out)
    assert any(a==0 for a,b in out)
    return out,[a.floor(14),d.floor(14)]


def record(name):
    g,o=model(name)
    h=hulls(g)
    rec,B,z,c=geometry(name)
    digits=[]
    t,_,v=z
    for (a,b,p),(x,y,s),(l,r) in zip(PEAKS,rec,BANDS):
        assert p==s and 0<l<r<W*10**9
        xs,dx=cover(g,o,h,a,x,p)
        ys,dy=cover(g,o,h,b,y,-p)
        A=(1+t-v*y[0]).floor(7)
        D=(1-t+v*x[0]).floor(7)
        e=3*C//1000
        floor,ceil=0,L*C
        for i,j in xs:
            for k,m in ys:
                low=(A-e)*i+(D-e)*k
                high=(A+e+1)*j+(D+e+1)*m
                if high<l*(C*L//10**9):
                    floor=max(floor,high)
                else:
                    ceil=min(ceil,low)
        assert floor<l*(L*C//10**9)<r*(L*C//10**9)<ceil,(a,floor,ceil)
        digits.append(dict(prefix=[a,b],depart=[dx,dy],sizes=[len(xs),len(ys)],
                           lower=floor,upper=ceil,band=[l,r]))
    w=[K(F(r,10**9)) for l,r in BANDS]
    aim=[x-u for x,u in zip(z,solve(B,w))]
    assert norm(aim)<norm(z)
    return dict(model=name,proof=digits,norm_floor_30=sqrt_floor(norm(aim),30))


if __name__=="__main__":
    print(json.dumps([record(k) for k in ("cp35","nine")],indent=2))
