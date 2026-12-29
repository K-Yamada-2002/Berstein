"""Rational checks for the two one-arm and two marked thresholds."""
from scope import (Arm, DIGITS, A, B, X14, Y13, F, apply, matrix,
                   tails, heights, ends, pair, json)

U = "121321313"
V = "131231213"
X = "", U
Y = "", V
Z = "1312313121313113", "131213131113"
CAP = F("4.5217474919")
OTHER = F("4.5217")
SMALL = F(1,10**15)


def expand(arm, n=256):
    p,q = arm
    return (p+q*n)[:n]


def hull(arm):
    return tails(expand(arm))


def add(*values):
    return tuple(map(sum,zip(*values)))


def sub(a, b):
    return a[0]-b[1], a[1]-b[0]


def translate(v, c=3):
    return tuple(x+c for x in v)


def shift(arm, word):
    return word+arm[0], arm[1]


def height(a,b):
    return translate(add(hull(a),hull(b)))


def decimal(v, places=32):
    a,b = (x*10**places//1 for x in v)
    assert a==b and a>=0
    z = str(a).zfill(places+1)
    return z[:-places]+"."+z[-places:]


def thresholds():
    assert V==U[-2::-1]+U[-1]
    assert matrix(U)==(169,640,230,871)
    assert matrix(V)==(181,676,230,859)
    assert 1040**2+4==4*270401
    period = U[-1]+U[:-1]
    minima = [matrix(period[i:]+period[:i])[1] for i in range(len(U))]
    assert minima[0]==230 and min(minima[1:])>230

    a,b = (height(*ab) for ab in pair(3))
    p = height(X,Y)
    star = height(A,Y)
    c = height(X,shift(Z,V))
    r = height(A,shift(B,V*2))
    r1 = height(A,shift(Z,V))
    d = sub(hull(A),hull(X))
    assert F("1.79e-10")<d[0]<d[1]<F("1.8e-10")
    assert F("1.46e-11")<sub(c,p)[0]<sub(c,p)[1]<F("1.47e-11")
    assert F("1.35e-17")<sub(star,r)[0]<sub(star,r)[1]<F("1.36e-17")
    assert F("4.52174749163") < p[0] < p[1] < c[0] < c[1] < r[0]
    assert r[1] < star[0] < star[1] < r1[0] < r1[1] < CAP
    assert CAP-p[0] < F("2.7e-10")
    assert F("1.58e-5") < sub(hull(Y),hull(Z))[0]
    assert sub(hull(Y),hull(B))[1] < F("1.59e-5")
    assert F("4.5217316673") < height(X,B)[0]
    assert a[1] < F("4.52173166") < height(X,B)[0]-SMALL
    assert height(X,Z)[1]+SMALL < b[0] < b[1] < p[0]
    assert hull(B)[1] < hull(Z)[0]
    assert F(1,859**4)<F("2e-12")
    assert F("2e-10")/871**2<SMALL
    assert F("1.59e-5")/859**2<F("2.2e-11")
    assert F("2.7e-10")/871**2 < SMALL
    assert F("1.79e-10")-F("2e-12") > F("2.2e-11")+SMALL
    assert CAP - F("4.52173166") < F(".000017")
    return dict(minima=minima, P=decimal(p), C=decimal(c), R=decimal(r),
                limit=decimal(star), R1=decimal(r1),
                first=decimal(height(X,Z)), recurrent=decimal(height(shift(A,U*2),B)))


def first_differences():
    g = Arm()
    assert X14==(2*U)[:14]
    assert ends.same(g.greedy(Y13,False), B)
    assert ends.same(g.greedy(Z[0],True), Z)
    assert tails(X14)[0]>hull(X)[1]-F("1e-9")
    assert tails(X14)[1]<hull(X)[0]+F("1e-10")

    def larger(w):
        for i,d in enumerate(w):
            for e in DIGITS:
                if e==d or (e<d)!=(i%2==0):
                    continue
                v = w[:i]+e
                if g.vertex(v) is not None:
                    yield v,g.greedy(v,False)

    above = 0
    for w,z in larger(Z[0]):
        # Even the lowest such alternative overshoots the gap.
        assert hull(z)[0]+3+hull(X)[0]-SMALL > height(A,B)[1]
        above += 1
    exits = []
    for w,z in larger(2*U):
        assert len(w)<=14
        equal = ends.same(z,A)
        assert equal or hull(z)[0] > hull(A)[1]
        exits.append([w,equal])
    assert [w for w,e in exits if e]==[A[0][:14]]
    return dict(larger_y=above, larger_x=exits)


def check_family(n, tail, d):
    ax = X if not n else shift(A,U*n)
    x,y = ax[0]+ax[1]*(4*d+4), tail[0]+tail[1]*(4*d+4)
    w = x[::-1]+"3"+y
    # Positive distance is out on the x arm.
    high = F(0)
    count = 0
    for i in range(-len(tail[0])-d-len(tail[1]),len(ax[0])+d+len(ax[1])+1):
        if i==0 or (i>0 and i%9==0 and (n==0 or i<=9*n)):
            continue
        j = len(x)-i
        window = w[j-d:j+d+1]
        assert len(window)==2*d+1
        h = heights(window,d)[1]
        assert h<OTHER, (n,tail,i,float(h))
        high = max(high,h)
        count += 1
    return count,high


def seam(arm,d):
    cycle = arm[1]
    w = cycle*(2*d+1)+"2"*(2*d+1)
    j = len(w)-(2*d+1)
    h = max(heights(w[i-d:i+d+1],d)[1] for i in range(j-d,j+d))
    assert h<OTHER
    return h


def local():
    d = 16
    last = 1+(2*d+8)//9
    assert 9*last>2*d+8
    bounds = [check_family(n,y,d) for n in range(last+1) for y in (B,Z)]
    pads = [seam(y,d) for y in (A,B,Z)]
    return dict(radius=d, last=last, windows=sum(i for i,h in bounds),
                highest=str(max(h for i,h in bounds)),
                junctions=list(map(str,pads)))


def verify():
    return dict(thresholds=thresholds(), first=first_differences(), other=local())


if __name__ == "__main__":
    print(json.dumps(verify(),indent=2))
