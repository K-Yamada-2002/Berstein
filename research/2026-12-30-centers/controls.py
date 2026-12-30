"""Check the reported separation independently at each rounded center."""
from fractions import Fraction as F
import json
import random
from heapq import heappop,heappush
import component
from boxes import I,Q,PLACES
from ties import anchors,two


def rootbounds(g,i,m):
    a,b,c,d=m
    x,y=F(a+4*b,c+4*d),F(4*a+5*b,4*c+5*d)
    return i,m,min(x,y),max(x,y)


def direct(name,z):
    # Enclose the true minimum at the rounded rational point by splitting
    # arbitrary tails in [1/4,4/5]. No extreme periodic paths are used.
    g,o=component.model(name)
    t,u,v=z
    def val(x):
        return ((1+t)*x+u)/(1-t+v*x)

    def children(s):
        i,(a,b,c,d)=s[:2]
        for k,j in enumerate(g[i],1):
            if j>=0:yield rootbounds(g,j,(b,a+k*b,d,c+k*d))

    todo=[]
    def add(x,y):
        heappush(todo,(max(val(x[2])-y[3],y[2]-val(x[3])),x,y))
    add(*((rootbounds(g,o,(1,0,0,1)),)*2))
    best=F(1)
    error=F(1,10**39)
    n=0
    while todo:
        lower,x,y=heappop(todo)
        n+=1
        assert n<15000
        a,b=val(x[2]),val(x[3])
        c,d=y[2:]
        best=min(best,max(abs(a-d),abs(b-c)))
        if lower>=best-error:
            break
        if b-a>=d-c:
            for w in children(x):add(w,y)
        else:
            for w in children(y):add(x,w)
    return best-error,best,n


def check(c):
    k=c["name"]
    d=10**PLACES
    z=[F(a,d) for a in c["center"]["z"]]
    l,h,n=direct(k,z)
    E=F(c["center"]["separation"],d)
    assert E-2*F(1,10**39)<l<=h<E+2*F(1,10**39)
    return k,n


def arithmetic():
    rng=random.Random(166)
    def includes(a,x):
        assert a.l<=x*Q<=a.h
    for i in range(240):
        a,b,c,d=[rng.randrange(1,10001) for _ in range(4)]
        if i%2:a=-a
        if i%4>=2:c=-c
        x,y=I(a)/b,I(c)/d
        f,g=F(a,b),F(c,d)
        includes(x+y,f+g)
        includes(x-y,f-g)
        includes(x*y,f*g)
        includes(x/y,f/g)
        includes((x*x).sqrt(),abs(f))


def controls():
    arithmetic()
    for t in json.loads((component.HERE/"component.json").read_bytes()):
        print(*check(t))
    u=anchors("cp35")[1]
    for f,args in ((component.check,("cp35",component.START,component.FACETS,(1,3,5,4))),
                   (component.check,("nine",component.START,tuple(reversed(component.FACETS)))),
                   (two,(u,0,1,5,"1113","1213")),
                   (two,(u,0,0,10,"1113","11211"))):
        try:
            f(*args)
        except AssertionError:
            continue
        raise AssertionError("missing rejection")
    print("240 samples, 4 rejections")


if __name__=="__main__":
    controls()
