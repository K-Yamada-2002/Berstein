"""Check directed thresholds at the periodic orbit 33132132."""
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "2026-12-28-crossings"))
from cuts import span, excluded, cap, greedy

W = "33132132"
T = F("4.12738")
A = F(65, 123)
U = 10**55


def rotate(w, j):
    return w[j:] + w[:j]


def matrix(w):
    a,b,c,d = 1,0,0,1
    for k in map(int,w):
        a,b,c,d = b,a+k*b,d,c+k*d
    return a,b,c,d


def tail(s, p, field):
    a,b,c,d = matrix(p)
    delta = (d-a)**2 + 4*b*c
    k = isqrt(delta // field)
    assert k*k*field == delta and delta > (d-a)**2 and c > 0
    x,y = F(a-d,2*c), F(k,2*c)
    for z in s[::-1]:
        z = x+int(z)
        norm = z*z-field*y*y
        x,y = z/norm,-y/norm
    return x,y


def radical(n):
    s = isqrt(n*U**2)
    assert s*s < n*U**2 < (s+1)**2
    return F(s,U), F(s+1,U)


def lower(x):
    n = x.numerator*10**35//x.denominator
    return f"{n//10**35}.{n%10**35:035d}"


def alternatives(w, rotation, replacement):
    seen = set()
    for j in range(8):
        s = rotate(w, j)
        for k in "123":
            if k == s[0]:
                continue
            if not excluded((s*2)[-12:] + k, T):
                seen.add((j, k))
    assert seen == set(zip(rotation,replacement))
    print(w, "unexcluded pairs", sorted(seen))


def phase(w, j, e, distance, constant, coefficient, field):
    u = rotate(w,j)
    assert u[0] == "2" and u[-distance] == "3"
    assert e[0] == ("3" if distance % 2 == 0 else "1")
    # Compare the new arm with the extreme periodic departure.
    cases = greedy(u*3, "", e, e[0]=="1", T)
    ending = "3" if e=="3313" else "1132"
    h = cap(u*3, "", e, ending)
    assert h < F("4.082")
    # The phase -distance has exactly the claimed height.
    a,b = tail("", rotate(u,8-distance)[::-1],61)
    c,d = tail(u[-distance+1:], e,field)
    assert (3+a+c,b,d)==(constant,A/2,coefficient)
    lo,hi = (constant+b*x+d*y for x,y in zip(radical(61),radical(field)))
    assert A*radical(61)[1] < lo < hi < T and lower(lo)==lower(hi)
    for i in range(1,9):
        if u[-i]!="3":
            continue
        right = u[8-i+1:] + e*12
        left = (u*10)[:-i][::-1]
        x,y = span(left)
        z,t = span(right)
        if i==distance:
            assert 3+x+z < lo < hi < 3+y+t
        else:
            assert 3+y+t < lo
    print("rotation",j,u,"new period",e,"improvements",cases,
          "peak at",-distance,"floor",lower(lo))
    return lo,hi


def run():
    assert W[::-1] not in W*2
    peaks = []
    for j,k in enumerate(W):
        if k!="3":
            continue
        x,y = tail("",rotate(W,j)[::-1],61)
        a,b = tail("",rotate(W,(j+1)%8),61)
        assert 3+x+a==0 and 0<y+b<=A
        if y+b == A:
            peaks.append(j)
    assert peaks==[3,6]
    assert lower(A*radical(61)[0])==lower(A*radical(61)[1])
    print("periodic peaks",peaks,"floor",lower(A*radical(61)[0]))
    alternatives(W,[4],"3")
    alternatives(W[::-1],[0,3],"11")
    r = phase(W,4,"3313",6,F(10196,6519),F(1,106),2805)
    v = phase(W[::-1],0,"113231",7,F(6335275,3069957),F(1,99836),26)
    l = phase(W[::-1],3,"113231",7,F(55873,28290),F(2,115),26)
    assert l[1]<r[0]<r[1]<v[0]
    assert F("0.00000000228135")<r[0]-l[1]<r[1]-l[0]<F("0.00000000228136")
    assert lower(r[0]-l[1])==lower(r[1]-l[0])
    print("right minus left floor",lower(r[0]-l[1]))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    run()
