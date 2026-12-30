"""Rational enclosures for the marked ternary restriction and the half-turn."""
from fractions import Fraction as F
from itertools import combinations_with_replacement
from math import isqrt


def root(n):
    d = 10**45
    a = isqrt(n*d*d)
    assert a*a < n*d*d < (a+1)*(a+1)
    return F(a,d),F(a+1,d)


def decimal(x):
    z = int(x*10**21)
    return f"{z//10**21}.{z%10**21:021d}"


def local():
    a,b = map(F,("4.48432","4.48442"))
    assert 20<a*a and 4+F(6,23)+F(3,13)>b
    lo,hi = root(21)
    m,M = (lo-3)/6,(hi-3)/2
    assert (1+M)/(2+M)<F(".69")<a-3-M
    assert b<F("4.54")-1/(4*F("4.54"))
    assert 4+1/(1+M)>F("4.558")
    assert b+1/F("4.558")<5

    def hull(w):
        x,y = m,M
        for t in reversed(w):
            x,y = 1/(int(t)+y),1/(int(t)+x)
        return x,y

    below,above,inside = [],[],[]
    for u,v in combinations_with_replacement("31 32 33 41 42 43".split(),2):
        p,q = hull(u)
        r,s = hull(v)
        if 5-p-r<a:
            below.append((5-p-r,u,v))
        elif 5-q-s>b:
            above.append((5-q-s,u,v))
        else:
            inside.append((u,v))
    assert inside==[("32","41"),("33","41")]
    assert max(below)[1:]==("32","42") and min(above)[1:]==("31","43")
    return list(map(decimal,(max(below)[0],min(above)[0],4+1/(1+M))))


def half():
    l,h = root(410)
    H,K = (192+8*l)/83,(192+8*h)/83
    assert 4<H<K<5
    assert F(53,6)>2*K
    assert min(2+F(1,8)+F(1,9),1+F(15,17)+F(3,11))>K/2
    assert max((7+F(4,3))/2,2*(1+F(10,9)))<H
    a,b,c,d = 1,0,0,1
    for j in "711411":
        a,b,c,d = b,a+b*int(j),d,c+d*int(j)
    assert (a,b,c,d)==(11,20,83,151)
    return decimal(H)


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    print(local(),half())
