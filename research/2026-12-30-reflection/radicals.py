"""Separate sign calculation on all 662 cuts using exact integer squaring."""
from pathlib import Path
from collections import Counter

if not __debug__:
    raise SystemExit("enable assertions")
HERE = Path(__file__).resolve().parent


def product(w):
    # Complete quotients, rather than the fractional matrices in checks.py.
    a,b,c,d = 1,0,0,1
    for j in map(int,w):
        a,b,c,d = j*a+b,a,j*c+d,c
    return a,b,c,d


def sign(x):
    return int(x > 0)-int(x < 0)


def quadratic(a,b,g):
    # a+b*sqrt(g)
    if a*b >= 0:
        return sign(a+b)
    return sign(a)*sign(a*a-g*b*b)


def positive(a,b,c,d,g):
    # U + V sqrt(2), with U=a+b sqrt(g) and V=c+d sqrt(g)
    s,t = quadratic(a,b,g),quadratic(c,d,g)
    if s*t >= 0:
        return s+t > 0
    return s*quadratic(a*a+g*b*b-2*c*c-2*g*d*d, 2*a*b-4*c*d, g) > 0


def inspect(w, i):
    n = len(w)
    assert 0 <= i < n and "1" <= w[i] <= "3" and w[i] != "2"
    a,b,c,d = product(w)
    assert n%2 == 0 and a*d-b*c == 1
    g = (a+d)**2-4
    v = w[i:]+w[:i]
    data = [product(v[j:]+v[:j]) for j in range(n)]
    f = min(row[2] for row in data)
    assert f > 0 and g > 16*f*f
    for j,(A,B,C,D) in enumerate(data):
        assert C > 0 and (A+D)**2 == g+4
        # (m - digit - past) * (2*C*f) = x + y sqrt(g).
        q = 2*C*f
        x,y = f*(A-D)-q*int(v[j]),2*C-f
        # The new right fraction is (c*r+d)/(a*r+b) for r=1+sqrt(2).
        a,b,c,d = product(v[j+1:])
        assert a > 0 and b >= 0
        assert positive(x*(a+b)-q*(c+d), y*(a+b), x*a-q*c, y*a, g)
    return n


def run():
    table = (HERE.parent / "2026-12-28-parity/periods.txt").read_text().splitlines()
    words = {a.split()[0] for a in table}-{"11113113", "11131131", "113113"}
    assert len(words) == 331
    rows = (HERE/"ends.txt").read_text().splitlines()
    seen = Counter()
    sites = 0
    for r in rows[1:332]:
        p,i,_,j,_,_ = r.split()
        q = p[0]+p[1:][::-1]
        q = min(q[h:]+q[:h] for h in range(0,len(p),2))
        sites += inspect(p,int(i))+inspect(q,int(j))
        seen[p] += 1
    assert seen == Counter(words)
    print(len(seen),2*len(seen),sites)


if __name__ == "__main__":
    run()
