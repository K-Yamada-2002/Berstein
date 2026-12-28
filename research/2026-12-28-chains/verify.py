"""Rational checks for the two marked chain classifications."""
from fractions import Fraction as F
from itertools import product
from math import isqrt

J = F(".263"), F(".792")
LOW = F("4.127")
HIGH = F("4.3243")
D = 10**70


def root(n):
    a = isqrt(n*D*D)
    assert a*a < n*D*D < (a+1)**2
    return F(a,D), F(a+1,D)


def interval(word, tail=J):
    a,b = tail
    for d in reversed(word):
        a,b = 1/(int(d)+b), 1/(int(d)+a)
    return a,b


def matrix(word):
    a,b,c,d = 1,0,0,1
    for digit in map(int,word):
        a,b,c,d = b,a+digit*b,d,c+digit*d
    return a,b,c,d


def check_guards():
    assert (3+6*J[0])**2 < 21 < (3+2*J[1])**2
    for d in "123":
        a,b = interval(d)
        assert J[0]<a<b<J[1]
    for d,e in ("32","21"):
        assert interval(d)[1]<interval(e)[0]
    for stem,target,other,cut in (
            ("1","113","1",LOW), ("1","11313","13",HIGH), ("13","133","1",HIGH)):
        rejected = []
        for x in product("123",repeat=len(target)-len(stem)):
            w = stem+"".join(x)
            if w!=target:
                rejected.append(3+interval(w)[0]+interval(other)[0])
        assert min(rejected)>cut
        print("force",target,len(rejected),"other minimum",number((min(rejected),)*2,12))
    for w in ("12","13"):
        assert 3+interval("23")[0]+interval(w)[0] > LOW
    assert 3+interval("111")[0]+interval("1")[0] > LOW
    assert 3+interval("132")[0]+interval("1")[0] > HIGH
    assert 3+interval("2")[1]+interval("11")[1] < F("4.085")
    assert 3+interval("2")[1]+interval("1")[1] < F("4.235")
    assert 3+2*interval("12")[0] > HIGH
    assert 3+interval("2")[1]+J[1] < HIGH
    # With no 131, the largest available three-letter prefix is 132.
    u = max(interval("".join(w))[1] for w in product("123",repeat=3)
            if "".join(w)!="131")
    assert u==interval("132")[1] and u<F(".775")
    assert 3+1/(2+u)+interval("13")[0]>F("4.12578")


def plus(x,y):
    return 3+x[0]+y[0], 3+x[1]+y[1]


def number(x,n=24):
    i,j = (u*10**n//1 for u in x)
    assert i==j and i>0
    return (str(i)[:-n] or "0")+"."+str(i)[-n:]


def periodic(w):
    a,b,c,d = matrix(w)
    return tuple((v+a-d)/(2*c) for v in root((a-d)**2+4*b*c))


def check_chains():
    assert matrix("113") == (1,4,2,7)
    assert matrix("13313113") == (111,395,145,516)
    assert matrix("231113") == (11,40,25,91)
    assert matrix("3132") == (4,9,15,34)
    z = periodic("113")
    y = periodic("13313113")
    c = interval("113",periodic("231113"))
    e = interval("13",periodic("3132"))
    assert c[0] > z[1] and e[0] > y[1]
    assert interval("113",c)[1] < z[0] and interval("13313113",e)[0] > y[1]
    a0 = plus(z,z)
    b0 = plus(y,interval("113",y))
    assert number(a0)==number(root(17))
    assert number(b0)==number(tuple(5*v/29 for v in root(629)))
    print("periods",number(a0),number(b0))
    print("outward",number(c),number(e))
    u,v = c,e
    for n in range(1,6):
        a,b = plus(c,u),plus(e,interval("113",v))
        assert a0[1]<a[0] and a[1]<LOW
        assert b0[1]<b[0] and b[1]<HIGH
        print("n",n,number(a),number(b))
        u,v = interval("113",u),interval("13313113",v)
    print("limits",number(plus(c,z)),number(plus(e,interval("113",y))))
    # The low-side cut used for the support refinement.
    w = "113231"
    assert periodic(w)[0] <= c[1] and periodic(w)[1] >= c[0]
    assert 3+interval("23")[0]+interval("12")[0] > LOW


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    check_guards()
    check_chains()
