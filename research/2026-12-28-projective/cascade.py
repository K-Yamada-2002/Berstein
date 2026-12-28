"""Uniform entries, exclusions and dimension bounds for the marked cascade."""
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
import json

from annuli import D, Q, Y, beta, rho, x
from cover import HERE, Table, adj, forms, height, lc, multiply, orient, raw
from roots import competitors, intervals, value

low,high = F(".2637"),F(".7914")
p0,p1 = F(".0445"),F(".0447")
bmax = F(".375")
left,right = F(".0013"),F(".0019")
cut = F(".0012")
L = multiply(multiply(D,raw("1311")),adj(D))
digit = raw("121311")


def square(t):
    return t*t


def coordinates():
    assert 1/(3+high)>low and 1/(1+low)<high
    assert 3+2*value(Y,low)>beta+Q(0,2)*right
    assert 3+2*value(raw("12"),high)<beta
    assert 3+value(raw("11"),high)+high<beta
    assert value(raw("2"),low)<value(raw("11"),high)
    a,b,c,d = multiply((1,0,0,1),adj(D))
    assert b/d==x and (a*d-b*c)/(d*d)==Q(0,2) and c/d==-1
    # A nonempty block prefix begins in 12 and ends in 121311.
    for z in (x,value(raw("12"),high)):
        assert p0 < 1/square(4+z) < p1
    for z in (F(0),F(1)):
        r = value(raw("121311"[::-1]),z)
        assert 0 < (r*Q(1,1)-1)/(1+r*x) < bmax
    m = multiply(Y,adj(D))
    assert -1 < m[2]/m[3] < 0
    # Composition in D-coordinates, including the coefficient of z.
    a,b,c,d = L
    assert d>0 and c>0 and a*d>b*c
    assert b/d==value(D,value(raw("1311"),x))
    assert F(".0148")<b/d<value(L,cut)<F(".0149")
    assert F(".0149")*rho<cut
    r = (a*d-b*c)/(d*d)
    assert r/square(1-rho*b/d)<F(".0061")


def row_forms(t,which,h,p,k,l):
    # h is signed height displacement divided by A_R rho^n.
    # k,l are the two coefficients of the actual fractional denominators.
    v,w,row,L0,H0 = (("1","11",972,1,16), ("13","111",142,1,35),
                     ("132","11",743,1,35))[which]
    i,j,sg,r = t.decode(row)
    assert sg==1 and (L0,H0) in t.rows[row]
    a = multiply((1,0,k,1),multiply(D,raw(v)))
    b = multiply((p,0,l,1),multiply(D,raw(w)))
    if which==1:
        a,b = b,a
    a = multiply(a,adj(t.charts[i]))
    b = orient(multiply(b,adj(t.charts[j])),1,-1)
    P,R,G,Z = forms(a,b,-1)
    total = lc(1,P,1,R)
    rad = lc(t.rho[j],P,t.rho[i],R)
    S,d = t.unit,t.grid
    fs = [lc(S,R,-t.cuts[r],total),lc(t.cuts[r+1],total,-S,R),
          lc(1,rad,S,G),lc(1,rad,-S,G),height(total,G,Z,2*L0-d,2*d),
          tuple(-a for a in height(total,G,Z,2*H0-d,2*d))]
    return [a+b+z*h for a,b,g,z in fs]


def entries(t):
    # State 1 (index 0) recurs after each whole block.
    assert t.state("12")==t.state("1312")==3
    assert t.branch(0,"12")[1]==t.branch(3,"12")[1]==3
    assert t.branch(3,"1311")[1]==t.state("1")==0
    assert t.decode(972)[:3]==(t.branch(3,"1")[1],t.branch(0,"11")[1],1)
    assert t.decode(142)[:3]==(t.branch(0,"111")[1],t.branch(3,"13")[1],1)
    assert t.decode(743)[:3]==(t.branch(0,"132")[1],t.branch(0,"11")[1],1)
    for w in ("11","111","132"):
        assert t.branch(0,w)[1]==t.branch(3,w)[1]
    count = 0
    for which,h0,h1 in [(0,"-.038","-.0045"),(1,"-.009","-.0024"),(2,".0095",".0108")]:
        m = 1 if which==2 else rho
        for h,p,k,l in product((F(h0),F(h1)),(p0,p1),(0,bmax),(0,bmax)):
            vals = row_forms(t,which,h,p/m,k*m,l)
            assert all(v>0 for v in vals)
            count += len(vals)
    assert F(".038")*rho>F(".0024")
    assert F(".0108")*rho<left<right<F(".0095")
    return count


def forced():
    # The first deviation of the larger arm above x.
    L0 = value(D,value(Y,low))
    H0 = value(D,value(Y,high))
    a = value(D,value(raw("1311"),x))
    u = value(D,value(raw("1311"),high))
    v = value(D,value(raw("132"),low))
    l = -value(D,value(raw("11"),high))
    h = -value(D,low)
    assert 0<L0<v<a<u<H0<1 and 0<l<h<1
    assert (1+p1)*H0/(1-H0)*rho < left
    assert L0/(1+bmax*L0)-p1*h/(1-bmax*h) > right
    assert u/(1-rho*u) < p0*l/(rho*(1+l))
    # h/(rho^j) for entering a prescribed block and excluding other branches.
    assert (1+p0)*a/(1+bmax*rho*a) > F(".0154")
    assert (1+p1)*a/(1-rho*a)+F(".0061")*right < F(".0156")
    assert F(".0156")*rho < left
    assert (1+p1)*v/(1-rho*v) < F(".0154")
    assert (u-a)/square(1-rho*u) < p0*(a-v)/square(1+bmax*rho*a)
    # Ordered offsets at the limit of infinite words, and placement
    # below the unrestricted right endpoint when the first index is >=3.
    assert (1+p1)*cut/(1-cut)<left
    assert beta+Q(0,2)*(1+p1)*rho*rho*rho*F(".0149")/(1-cut)<F("4.520771")


def dimension():
    a,b,c,d = L
    lo,hi = F(".006049"),F(".00605531")
    r,s = F(".07179676"),F(".07179677")
    assert 0<lo<(a*d-b*c)/square(d+c*cut)<(a*d-b*c)/square(d)<hi
    assert r<rho<s
    # Rational powers, proved by raising both sides to the denominator.
    t,u = F(".14686"),F(".14688")
    m,n = F(".472300"),F(".679215")
    assert lo**t.numerator>m**t.denominator and r**t.numerator>n**t.denominator
    assert (1+m)*n>1
    m,n = F(".472325"),F(".679180")
    assert hi**u.numerator<m**u.denominator and s**u.numerator<n**u.denominator
    assert (1+m)*n<1
    return ["0.14686","0.14688"]


def higher(t):
    # Connect the C_1 component to the end for the single block 121311.
    a,b,c,d = multiply(digit,adj(D))
    z = b/d
    scale = (a*d-b*c)/(d*d)
    gamma = 3+z+value(Y,z)
    assert gamma==Q(F(24933355,5508074),F(-20117,16524222))
    start = F("4.521750950322")
    data = (HERE/"higher.txt").read_bytes()
    front = start
    rows = rivals = 0
    for line in data.decode("ascii").splitlines():
        x0,y0,r,i,j = line.split()
        (low0,high0), = [(l,h) for l,h,k,a,b in intervals(t,x0,y0)
                         if (k,a,b)==tuple(map(int,(r,i,j)))]
        guard,costs = competitors(t,x0,y0)
        assert max(low0,guard)<front<high0
        front = high0
        rows += 1
        rivals += len(costs)
    assert rows==35 and front > gamma-scale*rho*F(".038")
    assert start < beta+rho*F(".031") < beta+rho*F(".037") < gamma
    return dict(sha256=sha256(data).hexdigest(),start=str(start),rows=rows,
                competitors=rivals,reach=str(front))


def check(t):
    coordinates()
    forced()
    return dict(corners=entries(t),dimension=dimension(),upper=higher(t))


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Run without -O")
    print(json.dumps(check(Table()),sort_keys=True,indent=2))
