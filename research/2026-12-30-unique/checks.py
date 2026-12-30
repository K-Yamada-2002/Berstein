"""Independent endpoint/weight checks, and three negative controls per graph."""
from fractions import Fraction as F
from pathlib import Path
import json
import diagonal,entry,lock

H=Path(__file__).resolve().parent
P=10**12


def evalword(w,x):
    for d in w[::-1]:
        x=1/(int(d)+x)
    return x


def step(g,i,w):
    for c in w:
        i=g[i][int(c)-1]
        assert i>=0
    return i


def outer(g,i,w,maximum):
    # Extend to the indicated extreme by 102 greedy digits.
    i=step(g,i,w)
    high=bool(maximum)^(len(w)%2!=0)
    for _ in range(102):
        d=(min if high else max)(d for d,j in enumerate(g[i],1) if j>=0)
        i=g[i][d-1]
        w+=str(d)
        high=not high
    return sorted(evalword(w,z) for z in (F(1,4),F(4,5)))


def coordinates(b,words):
    g,i=b.g,b.i
    # Use the negative fixed point, computed by reversing the period.
    period=("231113","1333")[b.u]
    m,M=outer(g,i,"",False)
    h,H0=outer(g,i,"",True)
    r,R=sorted(evalword(period[::-1]*24,x) for x in (F(1,4),F(4,5)))
    assert max(M-m,H0-h,R-r)<F(1,10**38)
    def f(x,t):return x/(1+x*t)
    def zg(lo,hi):
        # Enclose (p(H)-p(x))/(p(H)-p(L)) with independent intervals.
        u,v=f(h,R),f(H0,r)
        return (max(0,u-f(hi,r))/(v-f(m,R)),
                (v-f(lo,R))/(u-f(M,r)))
    for w,v in words.items():
        for k in (0,1):
            lo,hi=zg(*outer(g,i,w,not k))
            assert F(v[2*k],P)<=lo<=hi<=F(v[2*k+1],P)
    return len(words)*2


def pressures(name,rec,g):
    e=rec["dimension_milli"]
    weights=rec["weights"]
    count=0
    # Independent continued-fraction denominator recurrence, and root
    # extraction at a different precision from diagonal.py.
    for line in (H/"routes.txt").read_text().splitlines():
        k,i,w,*aa=line.split()
        if k!=name:continue
        hi=max(evalword(w[::-1],x) for x in (F(1,4),F(4,5)))
        total=0
        D=10**15
        for a in aa:
            j=step(g,int(i),a)
            target=str(j)+"/"+(w+a)[-3:]
            x,y=hi,F(1)
            for d in a:
                x,y=y,int(d)*y+x
            u,v=y.as_integer_ratio()
            z=int((v/u)**(e/500)*D)
            # Reject a bad floating estimate, adjust and certify with powers.
            assert 0<z<D
            p,q=F(e,500).as_integer_ratio()
            r=D**q*v**p
            s=u**p
            while z**q*s>r:z-=1
            while (z+1)**q*s<=r:z+=1
            assert z**q*s<=r
            total+=weights[target]*z
            count+=1
        assert P*total>=D*rec["factor"]*weights[i+"/"+w]
    assert count==rec["edges"]
    return count


def reject(fn,*args):
    try:
        fn(*args)
    except AssertionError:
        return 1
    raise AssertionError("negative control went through")


def verify(name,rec):
    A,B=entry.anchors(name)
    n=sum(coordinates(b,entry.partition(b)) for b in (A,B))
    k=pressures(name,rec,A.g)
    # Mixed corner beyond the proposed range, impossible single loop pressure,
    # and using the wrong cylinders when testing for a second contact.
    ng=reject(entry.one,A,B,"231113","133",1,1,6020)
    ng+=reject(diagonal.pressure,{0:[(0,10**11)]},0)
    _,o=lock.model(name)
    G=lock.project("2133","11133","31133","111233")
    ng+=reject(lock.direct,A.g,o,G,"11133","2133")
    assert ng==3
    print(name,n,"endpoints,",k,"edge weights,",ng,"controls")


if __name__=="__main__":
    for rec in json.loads((H/"diagonal.json").read_text()):
        verify(rec["graph"],rec)
