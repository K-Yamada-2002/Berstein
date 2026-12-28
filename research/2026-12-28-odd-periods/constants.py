"""Rational checks for the two periodic families. Python 3.12+."""
from fractions import Fraction as Q
from itertools import product
from math import isqrt
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "2026-12-28-crossings"))
from cuts import cap, greedy, span

UNIT = 10**120

def root(n):
    i = isqrt(n*UNIT**2)
    assert i*i <= n*UNIT**2 < (i+1)**2
    return Q(i,UNIT), Q(i+1,UNIT)

def matrix(w):
    a,b,c,d = 1,0,0,1
    for k in map(int,w):
        a,b,c,d = b,a+k*b,d,c+k*d
    return a,b,c,d

def periodic(w):
    a,b,c,d = matrix(w)
    return tuple((a-d+r)/(2*c) for r in root((a-d)**2+4*b*c))

def image(w,interval):
    a,b,c,d = matrix(w)
    return tuple(sorted((a*y+b)/(c*y+d) for y in interval))

def inverse_p(w,interval):
    a,b,c,d = matrix(w)
    assert (a-c*interval[0])*(a-c*interval[1])>0
    return tuple(sorted((b-d*y)/(a-c*y) for y in interval))

def show(lo,hi,n):
    a = lo.numerator*10**n//lo.denominator
    b = hi.numerator*10**n//hi.denominator
    assert a==b and 0<=lo<=hi
    return str(a//10**n)+"."+str(a%10**n).zfill(n)

def add(x,y):
    return x[0]+y[0],x[1]+y[1]

def plus(x,a):
    return x[0]+a,x[1]+a

def between(interval,l,h):
    assert Q(l)<interval[0]<=interval[1]<Q(h), (l,h,interval)

def check():
    low = Q("4.1255")
    for past,p,ending,minimum in (
            ("2","113231","1132",True), ("","3313","3",False)):
        print("first differences",p,greedy(past,"",p,minimum,low))
        assert cap(past,"",p,ending)<Q("4.082")
    h=cap("22","33121","3313","3")
    assert h<Q("4.082")
    print("extra ending bound",h)
    x=periodic("113231")
    y=periodic("3313")
    z=image("33121",y)
    assert span("331213")[0]<=z[0]<=z[1]<=span("331213")[1]
    v=span("331212")[1]
    assert v==Q(6610,21601)
    for w in map("".join,product("123",repeat=6)):
        if w!="331213":
            a,b=span(w)
            assert b<=v or a>z[1]

    px=inverse_p("23",x)
    py=inverse_p("213",y)
    pz=inverse_p("213",z)
    pv=inverse_p("213",(v,v))
    between(px,"7.43960","7.43961")
    between(py,"7.76777","7.76779")
    between(pz,"7.73443","7.73444")
    between(pv,"7.73235","7.73236")
    for name,t in zip("XYZV",(px,py,pz,pv)):
        print("P"+name,show(*t,18))

    rt=root(2)
    star=tuple(2+3*r/2 for r in rt)
    between(star,"4.12132","4.12133")
    print("limit",show(*star,38))
    b3=tuple(t/17 for t in root(70**2+4))
    between(b3,"4.1193","4.1194")
    assert 1-1/rt[0]>Q(".29289") and Q(5,17)<Q(".29412")
    # x=(b-3-f)/2 and z=(b-3+f)/2 with f the arm difference.
    X=(Q(".412"),Q(".415"))
    Z=(Q(".705"),Q(".709"))
    for b,f in product((b3[0],star[1]),(Q(".29289"),Q(".29412"))):
        assert X[0]<(b-3-f)/2<X[1] and Z[0]<(b-3+f)/2<Z[1]
    for p,arm in ((px,X),(py,Z),(pz,Z)):
        for h,b,u in product(p,(b3[0],star[1]),arm):
            assert 2<1+b/(h-3-u)<Q("2.04")
    assert px[1]+Q(".29412")<pz[0]<py[0]
    assert px[0]+Q(".29289")-pv[1]>Q(".00013")
    assert (px[1]-3-X[0])*(pv[1]-3-Z[0])<17
    assert Q("4.1")*Q(".00013")/17>Q(".00003")

    q=Q(1,4900)
    assert 2*Q("2.04")/(1-Q("2.04")*q*q)<5
    assert star[1]*(1+5*q*q)<low
    assert 4900*Q(1,400)-Q(1,6)>5
    assert Q("2.04")/(1-Q("2.04")*q*q)+Q(1,6)<3
    assert Q("2.04")/(1-Q("2.04")*q*q)+3*q<Q("2.1")
    assert q*Q(".1")<Q(".00003")

    # Even periods. F_2^2 sends each input toward sqrt(2)-1.
    even_x=span("223")
    even_z=span("12213")
    between(even_x,".409",".415")
    between(even_z,".702",".708")
    assert image("1",(rt[0]-1,rt[1]-1))[1]<Q(".708")
    assert py[0]-px[1]>Q(".708")-Q(".409")
    assert 1+Q("4.123")/(px[0]-3-Q(".415"))<3
    # At least two 3s and four 2s in the full period.
    assert 3**2*2**4>101
    assert Q("4.123")/(1-3*Q(1,100)**2)<low

    for r in (3,5,7,9,11,13,15):
        u="1"+"2"*r
        v=u[::-1]
        a=periodic(v+"3")
        b=periodic(u+"3")
        base=plus(add(a,b),3)
        departure=plus(add(a,image(u+"3"+u[:-1],x)),3)
        entry=plus(add(b,image(v+"3"+v[:-2],y)),3)
        assert base[1]<entry[0]<entry[1]<departure[0]<star[0]
        print("r",r,"height",show(*base,38),"entry",show(*entry,38),
              "departure",show(*departure,38))

if __name__=="__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    check()
