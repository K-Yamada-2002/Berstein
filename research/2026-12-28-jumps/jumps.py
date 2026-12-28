"""Exact inequalities for the two families of optimal marks and jumps."""
from fractions import Fraction as F
from itertools import product
import json
from pathlib import Path
import sys

if not __debug__:
    raise SystemExit("run without -O")
HERE = Path(__file__).resolve().parent
SECOND = HERE.parent / "2026-12-28-second"
sys.path.insert(0, str(SECOND))
import peaks
from optimum import (A, B, BELOW, C, D, EXTENT, Flexible, R, RADIUS, RHO, T,
                     Z, guaranteed, raw, read, scale, value, window)
from thirds import hull

V = "313111"
LEFT = [
    (False, "3", "111212", 327, 1, 30),
    (False, "32", "111213", 850, 5, 35),
    (True, "111213", "33", 1376, 1, 34),
]


def power(n):
    q = R(1)
    for _ in range(n):
        q *= RHO
    return q


def rounded(x, digits):
    u = 10**digits
    a,b = -1000*u,1000*u
    assert a<x*u<b
    while b-a>1:
        m = (a+b)//2
        if x*u < m:
            b = m
        else:
            a = m
    assert a==x*u or a<x*u
    return F(a,u), F(b,u)


def interval(w):
    # Increasing -D in the negative of the tail variable.
    lo,hi = peaks.hull(w,3)
    return -value(D,hi), -value(D,lo)


def tails():
    assert raw(V)==(9,14,34,53)
    assert A[:2]=="12" and B[:7]=="1311132"
    # Read inward before the second 3 of a block. A preceding 2 is
    # only possible for the first block of the second extreme.
    for a in ("111111", "1111112", V):
        assert (a+"31")[::-1][:7]!=B[:7]
    assert 3+hull("13")[0]+hull("12")[0]>peaks.CAP
    # Unknown exteriors, one complete period on either side when available.
    worst = max(window(a+V+b,len(a)+i,1)
                for a,b,i in product(("111111","1111112",V),(V,"222222"),(0,2)))
    assert worst<F("4.427")<C-336*RADIUS
    return str(worst)


def derivatives():
    x,y = value(raw(A),Z),value(raw(B),Z)
    a,b = 1/((4+x)*(4+x)),1/((1-y)*(1-y))
    for w,z,l,h in ((A,x,".0446",".0447"), (B,y,"21.5215","21.5216")):
        for v in hull(w):
            sec = 1/((4+z)*(4+v)) if w==A else 1/((1-z)*(1-v))
            assert F(l)<sec<F(h)
    assert scale("13"+A)==a*scale(A)
    assert scale(B[2:])==b*scale(B)
    return a,b


def shells():
    assert EXTENT==power(6) and F(".1458")<power(2)<F(".146")
    assert scale(A)*power(10)<RADIUS
    assert C-F("6.65")*scale(A)*power(64)>BELOW
    eps = EXTENT/5
    assert 1/(5*(1-eps))<F(".201")
    L,H = (interval(v+V*6) for v in ("2",""))
    assert L[0]/(1+eps)>F(".08558") and L[1]/(1-eps)<F(".08570")
    assert H[0]/(1+eps)>F(".18784") and H[1]/(1-eps)<F(".18809")
    for w,l,h in (("2", ".0854", ".13156"), ("3",".1618",".1884"),
                  ("212",".12397",".12742"), ("213",".1294",".1316"),
                  ("21",".11298",".13156")):
        lo,hi = interval(w)
        assert lo/(1+eps)>F(l) and hi/(1-eps)<F(h)
    g,h = (scale(B)/scale(A)*power(i) for i in (3,5))
    assert F("2.5294")<g<F("2.5295") and F(".3690")<h<F(".3691")
    return L,H,g,h


def slopes(a,b,L,H,g,h):
    out = {}
    for side in ("left","right"):
        l,r = (H[0]/L[1],H[1]/L[0])
        if side=="left":
            u,v = l/g,r/g
            f = lambda x:(b-a*x)/(1-x)
        else:
            u,v = h*l,h*r
            f = lambda x:(b*x-a)/(1-x)
        assert 0<u<v<1
        lo,hi = rounded(f(u),10)[0],rounded(f(v),10)[1]
        assert hi-lo==F(1,10**10)
        out[side] = [str(lo),str(hi)]
    return out


def compare():
    # Bounds in the proof, written with rational constants only.
    r = F(".146")
    L,H = F(".08558"),F(".18809")
    g,G = F("2.5294"),F("2.5295")
    h,K = F(".3690"),F(".3691")
    a,b,Bmax = F(".045"),F("21.52"),F("21.53")
    assert L*g-H>F(".028") and L-H*K>F(".016")
    assert F(".08570")*G-F(".18784")<F(".029")
    assert F(".08570")-F(".18784")*h<F(".017")
    assert H*r/(L*g)<F(".13") and H*r*K/L<F(".12")
    assert Bmax/(1-F(".13"))<25 and Bmax*F(".12")/(1-F(".12"))<3
    assert Bmax*H*G*r<F("1.5") and Bmax*H*K*r<F(".22")
    assert b*L*g-a*F(".201")>F("4.64")
    assert b*L*h-a*F(".201")>F(".67")
    assert b*H*K-a*H>F("1.48")
    assert b*F(".18784")*h-a*H>F("1.48")
    assert F(".028")/r>F(".175") and F(".016")/r>F(".091")
    assert Bmax*(F(".175")+F(".13156"))<F("6.65")
    assert F(".1618")+F(".175")>G*F(".13156")
    assert H+F(".175")<g*F(".1618")
    assert Bmax*(F(".13156")-F(".091"))<F(".88")
    assert F(".1618")-F(".091")>H*K
    assert H*r<F(".13156")
    assert b*g*F(".12397")-a*F(".201")>F("6.65")
    assert b*h*F(".11298")-a*F(".201")>F(".88")
    assert r*F("6.65")<F("4.64") and r*F(".88")<F(".67")


def bands():
    t = Flexible()
    results = {}
    for side,hints,lo,hi in [(1,LEFT,F(".134"),F(".168")),
                             (-1,list(read("onesR.txt"))[-4:][::-1],F(".019"),F(".070"))]:
        first = next(read("onesL.txt" if side==1 else "onesR.txt"))
        start = guaranteed(t,A,B,first,Z,"1",6,side)[1]/scale(A)
        assert start<(F(".392") if side==1 else F(".1251"))
        assert start*power(2)<lo
        data = []
        for hint in hints:
            rev,x,y,*_ = hint
            if rev:
                x,y = y,x
            assert all(not any(v in "1111"+w for v in t.bans) for w in (x,y))
            assert y.startswith(("111212","111213") if side==1 else
                                ("111113","1111121"))
            l,u = (q/scale(A) for q in guaranteed(t,A,B,hint,Z,"1",6,side))
            assert l<lo<u
            data.append([str(rounded(l,9)[1]),str(rounded(u,9)[0])])
            lo = u
        assert lo>hi
        results["left" if side==1 else "right"] = data
    return results


def check():
    assert json.loads(json.dumps(peaks.proof()))==json.loads((SECOND/"verification.json").read_text())
    compare()
    return dict(period_bound=tails(),slopes=slopes(*derivatives(),*shells()),bands=bands())


if __name__=="__main__":
    print(json.dumps(check(),indent=2))
