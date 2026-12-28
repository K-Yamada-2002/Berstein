"""The two boundary heights and an explicit repeated crossing of the upper one."""
from fractions import Fraction as F
from math import isqrt, lcm
import sys

from pair import FULL, HERE, inv, act, matrix, window, mul, norm, det, LOW, HIGH

sys.path.insert(0,str(HERE.parent / "2026-12-28-rewrite"))
from radical import Q
sys.path.pop(0)


class RootTwo(Q):
    radicand = 2


def value(word):
    u,v = word
    a,b,c,d = m = matrix(v)
    rad = (d-a)**2+4*b*c
    t = isqrt(rad//2)
    assert rad==2*t*t and c>0
    fixed = RootTwo(a-d,t)/(2*c)
    assert 0<fixed<1 and act(m,fixed)==fixed
    return act(matrix(u),fixed)


def prefix(word,n=48):
    u,v = word
    assert v
    return (u+v*(1+n//len(v)))[:n]


def equal(first,second):
    n = max(len(first[0]),len(second[0]))+lcm(len(first[1]),len(second[1]))
    return prefix(first,n)==prefix(second,n)


MINUS = ("2122111121331333","121333"), ("1212312","113221113222")
OUTER = ("21213311213212","133312")
W = F(362,97)+value(OUTER)
PLUS = W+F(100,97**2)/W
assert W>4 and LOW<PLUS<HIGH
assert PLUS==RootTwo(869506342211268824400,-5784469863260)/212061712578346559831
assert F("4.1002514006839046956835374438")<PLUS<F("4.1002514006839046956835374439")


def patterns():
    ml,mr = (2,-8,-7,-22),(2,-7,-8,-22)
    left,right = ("331213",)*2,("312133",)*2
    bridge = ("331212312113312123121332111321112133133",
              "331331211123111233121321213311213212133")
    join = ("31213",)*2
    return ml,mr,left,right,bridge,join


def crossing():
    ml,mr,left,right,bridge,join = patterns()
    flip = (0,1,1,0)
    src = mul(matrix(bridge[1][:21]),flip)
    dst = mul(matrix(bridge[0][:17]),flip)
    assert norm(mul(inv(dst),mul(ml,src)))==(362,266,97,71)
    for u,v,(y,x) in ((ml,ml,left),(ml,mr,bridge),(mr,mr,right),(mr,ml,join)):
        assert norm(mul(u,matrix(x)))==norm(mul(matrix(y),v))
    for p,m in ((left,ml),(right,mr)):
        fixed = value(("",p[1]))
        assert det(m)==-100 and act(m,fixed)==fixed
    # All near-junction sites; all remaining sites have a periodic radius 8 window.
    hits = []
    for left_pair,glue,right_pair in ((left,bridge,right),(right,join,left)):
        for s,(l,w,r) in enumerate(zip(left_pair,glue,right_pair)):
            a,b = l*4,r*4
            z = a+w+b
            found = [(k,w0) for w0 in FULL for k in range(len(z)) if z.startswith(w0,k)]
            marker = "12331213212"
            assert found==([(len(a)+14,marker if s else marker[::-1])] if glue==bridge else [])
            # Locate the two complete quotients in the bridge itself.
            if glue==bridge:
                j = 21 if s else 17
                x = value((w[:j][::-1],l[::-1]))
                y = value((w[j+1:],r))
                if s:
                    assert y==value(OUTER)
                else:
                    assert x==value(OUTER)
            for j in range(len(a)-8,len(a)+len(w)+8):
                if z[j]=="3":
                    h = 3+value((z[:j][::-1],l[::-1]))+value((z[j+1:],r))
                    if h==PLUS:
                        assert glue==bridge
                        hits.append([s,j-len(a)])
                    else:
                        assert h<F("4.09")
    for p in (left[0],right[0]):
        for j in range(2*len(p),3*len(p)):
            if (5*p)[j]=="3":
                assert window((5*p)[j-8:j+9],8)[1]<F("4.09")
    assert hits==[[0,17],[1,21]]
    return {"a":str(PLUS.a),"b":str(PLUS.b),"hits":hits}


if __name__=="__main__":
    print(crossing())
