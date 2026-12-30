"""The exceptional exponent of the doubled set. Integer checks in a trace chart."""
import json
from bisect import bisect_left
from paired import numbers,S,P,A,model
from fractions import Fraction as F

BLOCKS=((0,70000,900000),(70000,83000,763000),(83000,100000,760000),
        (100000,120000,680000),(120000,140000,552000),(140000,152600,360000))
ONE=("2133","11222")
TWO=("2111111","111132")
CAP=37100
KLO,KHI=1715728,1715729
R=215730


def line(x,y):
    return (y-x)*S*P,-(x+y)*S,-x*y


def make(rows):
    cells={}
    for w,(l,r) in rows.items():
        for v,(a,b) in rows.items():
            if b-l>=-S//100 and a-r<=S//10:
                cells[w,v]=line(r-3,a+3),line(l+3,b-3)
    return cells


def check_caps():
    assert KLO*S<(3*S-2*A-2)*P<(3*S-2*A)*P<KHI*S
    assert R*KHI<CAP*P
    assert R**2<2*BLOCKS[-1][1]**2
    for j,(a,b,u) in enumerate(BLOCKS):
        assert a<b and a==(BLOCKS[j-1][1] if j else 0)
        u2=2*u*u if j!=1 else u*u+900000**2
        assert R**2*P**2<2*(a*P)**2+KLO**2*u2


def tests(rows):
    cells=make(rows)
    ext=cells[ONE][0],cells[TWO][1]
    nodes=work=0

    def go(a,b,c,d,pairs,targets):
        nonlocal nodes,work
        nodes+=1
        work+=len(pairs)
        seq=[]
        wide=[]
        for cell in pairs:
            (r,x,y),(s,X,Y)=cell
            lo=r+max(x*a,x*b)+max(y*c,y*d)
            hi=s+min(X*a,X*b)+min(Y*c,Y*d)
            if lo<=hi:
                seq.append((lo,hi))
            wide.append((r+min(x*a,x*b)+min(y*c,y*d),
                         s+max(X*a,X*b)+max(Y*c,Y*d),cell))
        ask=[]
        seq.sort()
        i=0
        for l,h in targets:
            while i<len(seq) and seq[i][0]<=h:
                x,y=seq[i]
                if x>l:
                    ask.append((l,x))
                l=max(l,y)
                if y>h:
                    break
                i+=1
            if l<h:
                ask.append((l,h))
        if not ask:
            return
        assert all(l<h for l,h in ask)
        assert all(h<=x for (l,h),(x,y) in zip(ask,ask[1:]))
        assert a+1<b or c+1<d,(a,b,c,d,ask[0][0]/(S*S*P))
        ends=[h for l,h in ask]
        smaller=[]
        for x,y,f in wide:
            j=bisect_left(ends,x)
            if j<len(ends) and y>=ask[j][0]:
                smaller.append(f)
        if (b-a)*16>d-c and a+1<b or c+1>=d:
            z=(a+b)//2
            go(a,z,c,d,smaller,ask)
            go(z,b,c,d,smaller,ask)
        else:
            z=(c+d)//2
            go(a,b,c,z,smaller,ask)
            go(a,b,z,d,smaller,ask)

    pairs=list(cells.values())
    for a,b,u in BLOCKS:
        go(a,b,-CAP,CAP,pairs,[(0,u*S*S)])
        go(-b,-a,-CAP,CAP,pairs,[(0,u*S*S)])
        if a==70000:
            go(a,b,-CAP,CAP,pairs,[(0,900000*S*S)])
            go(-b,-a,-CAP,CAP,pairs+[ext],[(0,900000*S*S)])
    return dict(nodes=nodes,work=work,rectangles=len(cells))


class Box:
    def __init__(self,a,b=None):
        self.l=F(a)
        self.h=F(a if b is None else b)
        assert self.l<=self.h

    def __add__(self,z):
        return Box(self.l+z.l,self.h+z.h)

    def __sub__(self,z):
        return Box(self.l-z.h,self.h-z.l)

    def __mul__(self,z):
        s=[x*y for x in (self.l,self.h) for y in (z.l,z.h)]
        return Box(min(s),max(s))

    def __truediv__(self,z):
        assert z.l*z.h>0
        return self*Box(1/z.h,1/z.l)

    def outer(self,q):
        return self.l*q//1,-((-self.h*q)//1)


def vertex(rows):
    from math import isqrt
    k=Box(F(3*S-2*A-2,S),F(3*S-2*A,S))
    def entry(i,j,s):
        l=rows[i][s]
        h=rows[j][1-s]
        x=Box(F(l-3,S),F(l+3,S))
        y=Box(F(h-3,S),F(h+3,S))
        return x+y,Box(1)+k*k*x*y,y-x
    a,b,c=entry(*ONE,0)
    d,e,f=entry(*TWO,1)
    det=a*e-b*d
    t=(c*e-b*f)/det
    u=(a*f-c*d)/det
    h=k*k*u
    assert ((t*e-d*h)/det).l>F(1,2)
    assert ((t*b-a*h)/det).l>F(1,2)
    rsq=Box(2)*(t*t+u*h)
    assert 0<rsq.l<=rsq.h<F(R,P)**2
    scale=10**10
    rt=[isqrt(z*scale**2//1)+j for j,z in enumerate((rsq.l,rsq.h))]
    assert rt==[215721859,215721860]
    lo,hi=u.outer(S)
    tl,th=t.outer(S)
    hl,hh=h.outer(S)
    def value(x,y):
        return (x-y)*S*S+min((x+y)*tl,(x+y)*th)*S+lo*S*S+min(x*y*hl,x*y*hh)
    def neg(x,y):
        return (y-x)*S*S-max((x+y)*tl,(x+y)*th)*S-hi*S*S-max(x*y*hl,x*y*hh)
    lower=min(max(value(l-3,B+3),neg(r+3,A0-3))
              for w,(l,r) in rows.items() for v,(A0,B) in rows.items()
              if (w,v) not in (ONE,TWO))
    assert lower*10**6>9*S**3
    return dict(t=[tl,th],u=[lo,hi],radius=rt,slack=lower//(S*S))


def infinite(name):
    g,o=model(name)
    def follow(w,h):
        i=o
        for c in w:
            i=g[i][int(c)-1]
            assert i>=0
            h=not h
        seen={}
        while (i,h) not in seen:
            seen[i,h]=len(w)
            t=(min if h else max)(d for d,j in enumerate(g[i],1) if j>=0)
            w+=str(t)
            i=g[i][t-1]
            h=not h
        j=seen[i,h]
        return w[:j],w[j:]
    strings=[follow(w,h) for q in (ONE,TWO) for w,h in zip(q,((q==TWO),(q==ONE)))]
    assert strings==[("2133","3133"),("11222311","132311"),
                     ("21111113","231113") if name=="cp35" else ("2111111","323111"),
                     ("111132","311132")]
    return strings


def verify(name):
    rows,_,_=numbers(name,26)
    return dict(model=name,strings=infinite(name),**vertex(rows),**tests(rows))


if __name__=="__main__":
    check_caps()
    print(json.dumps([verify(name) for name in ("cp35","nine")],indent=2))
