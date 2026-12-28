"""One exceptional height determines the exact optimal uniform bound."""
from fractions import Fraction as F
from hashlib import sha256

from radical import Golden as R
from thirds import (HERE, Flexible, centre, geom, guaranteed, raw, read, value,
                    window, words)
from lower import search
from upper import BELOW, HIGH, LEFT, RIGHT

A = "121322113212121213332"
B = "1311132122212223212"
Z = R(F(-1,2),F(1,2))
D = 1,-Z,1,1/Z
RHO = Z*Z
N = 6
EXTENT = RHO*RHO*RHO*RHO*RHO*RHO
T = centre(A,B,Z)
C = centre("13"+A,B[2:],Z)
RADIUS = F(1,10**18)
L,H = -value(D,F(4,9)),-value(D,F(1,4))


def scale(x):
    a,b,c,d = raw(x)
    assert a*d-b*c==-1
    w = (c/Z-d)/(c*Z+d)
    assert -1<w<1
    return (Z+1/Z)/((c*Z+d)*(c*Z+d))


def forced():
    leaves,counts = search(T-RADIUS,T+RADIUS,HIGH,28)
    assert A<B and leaves and all(x.startswith(A+"1"*N) and y.startswith(B+"1"*N)
                                  for x,y in leaves)
    # If the first non-1 on B follows k more 1s than that on A,
    # k odd, the larger displacement dominates by at least 14/13.
    assert 0<L<H<F(1,5) and value(D,F(4,5))<F(1,5)
    assert EXTENT<F(1,250) and N==6
    a,b = scale(A),scale(B)
    lo,hi = L/(1+EXTENT/5),H/(1-EXTENT/5)
    assert 14*a*hi<13*b*lo*RHO*RHO*RHO
    assert 14*b*hi*RHO*RHO*RHO*RHO*RHO<13*a*lo
    assert (4+F(4,5))**2<24
    return counts


def other(t):
    x,y = A+"1"*N,B+"1"*N
    w = x[::-1]+"3"+y
    assert B[:2]=="13"
    high = max(window(w,i,1) for i,c in enumerate(w)
               if c=="3" and i-len(x) not in (0,2))
    far = max(window(w,2,1) for w in words(5)
              if w[2]=="3" and all(s not in w for s in t.bans))
    assert max(high,far)<F("4.38")<C-4*(RIGHT-LEFT)
    return [str(high),str(far)]


def block(t,file,side,extra):
    front = first = None
    data = list(read(file))
    for hint in data:
        reverse,x,y,*_ = hint
        if reverse:
            x,y = y,x
        assert all(not any(c in "1111"+v for c in t.bans) for v in (x,y))
        assert y[:extra]=="1"*extra and y[extra] in "23"
        u,v = guaranteed(t,A,B,hint,Z,"1",N,side)
        assert 0<u<v
        if first is None:
            first = v
        else:
            assert u<front<v
        front = u
    assert first*RHO*RHO>front
    assert T-EXTENT*first<LEFT if side>0 else T+EXTENT*first>RIGHT
    # The height at +2 equals 3 + F_{13A} + F_{B[2:]}.
    # The last term decreases, the first can rise only slightly.
    assert extra%2==1
    k = R(1)
    for _ in range(extra):
        k *= RHO
    gain = scale(B[2:])*k*L/(1+EXTENT/5)-scale("13"+A)/5/(1-EXTENT/5)
    assert gain>4*first
    return dict(entries=len(data),sha256=sha256((HERE/file).read_bytes()).hexdigest())


def check():
    assert 0<Z<1 and value(raw("1"),Z)==Z
    m = geom(-RHO,D)
    assert m[1]>0 and all(c*m[1]==d for c,d in zip(raw("1"),m))
    assert LEFT<T-RADIUS<T+RADIUS<RIGHT and BELOW<C<HIGH
    assert T==R(F(311896672253115928479219621,69012101768149194118758641),
                F(-24477173644671,69012101768149194118758641))
    assert C==R(F(63668431567974381732695052,14378781327299919686698351),
                F(-532532413998618,71893906636499598433491755))
    t = Flexible()
    return dict(counts=forced(),others=other(t),
                left=block(t,"onesL.txt",1,3),right=block(t,"onesR.txt",-1,5))


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Run without -O")
    print(check())
