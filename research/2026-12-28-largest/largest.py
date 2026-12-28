"""An integer certificate for the largest gap. No search inputs."""
from fractions import Fraction as F
from math import isqrt
from pathlib import Path

HERE = Path(__file__).resolve().parent
LEFT, RIGHT = F("4.521041"), F("4.521263")
FIRST, LAST = F("4.521"), F("4.528")
UNIT = 10**8


def matrix(word):
    a,b,c,d = 1,0,0,1
    for i in map(int, word):
        assert 1 <= i <= 4
        a,b,c,d = b,a+i*b,d,c+i*d
    assert a*d-b*c == (-1)**len(word)
    return a,b,c,d


def periodic(word):
    """m(overline(word)) is in [s,s+1)/UNIT."""
    a,b,c,d = matrix(word)
    delta = (a+d)**2 - 4*(a*d-b*c)
    k = min(matrix(word[i:]+word[:i])[1] for i in range(len(word)))
    s = isqrt(UNIT**2*delta)//k
    assert (s*k)**2 <= UNIT**2*delta < ((s+1)*k)**2
    return s


def tails(word):
    lo,hi = F(1,5),F(5,6)
    for j in map(int,word[::-1]):
        lo,hi = 1/(j+hi),1/(j+lo)
    return lo,hi


def heights(w,i):
    a,b = tails(w[:i][::-1])
    c,d = tails(w[i+1:])
    return int(w[i])+a+c, int(w[i])+b+d


def survivors(lo,hi,radius):
    # Reflection is used only until the two outward prefixes differ.
    rows,counts = ["3","4"],[]
    for k in range(1,radius+1):
        new = []
        for w in rows:
            for e in "1234":
                for f in "1234":
                    if w == w[::-1] and e>f:
                        continue
                    v = e+w+f
                    l,h = heights(v,k)
                    if l>hi or h<lo:
                        continue
                    if any(i!=k and heights(v,i)[0]>min(h,hi) for i in range(len(v))):
                        continue
                    new.append(v)
        rows = new
        counts.append(len(rows))
    return rows,counts


def main():
    rows,counts = survivors(LEFT,RIGHT,8)
    assert counts == [2,1,1,3,3,2,1,0] and not rows
    periods = (HERE/"periods.txt").read_text().split()
    assert len(periods)==31 and max(map(len,periods))==13
    s = [periodic(w) for w in periods]
    assert RIGHT*UNIT<s[0] and s[-1]+1<LAST*UNIT
    assert all(b>a+1 for a,b in zip(s,s[1:]))
    other = max((LEFT-FIRST)*UNIT, s[0]+1-RIGHT*UNIT,
                LAST*UNIT-s[-1], max(b+1-a for a,b in zip(s,s[1:])))
    assert other < 22000 < (RIGHT-LEFT)*UNIT
    print("survivors",counts)
    print("periods",len(s),"largest length",max(map(len,periods)))
    print("certified empty length",RIGHT-LEFT)
    print("other lengths at most",F(other,UNIT))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O")
    main()
