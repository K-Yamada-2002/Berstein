"""Integer sign checks for a transfer operator on the digit graph."""
from fractions import Fraction as F
from math import comb

UNIT = 10**45
R = 66


def floor(x):
    return x.numerator // x.denominator


def exp_neg(x):
    assert 0 < x < 1
    a = b = F(1)
    for k in range(1,63):
        a *= x/k
        b += a
    return 1/(b+2*a*x/63), 1/b


def power(h, alpha):
    """Enclose UNIT*(2/h)^alpha using log via atanh and reciprocal exp."""
    assert h in (3,5,7) and 0 < alpha < 2
    t = F(h-2,h+2)
    n = 120
    y = sum(2*t**(2*k+1)/(2*k+1) for k in range(n))
    high = y + 2*t**(2*n+1)/(2*n+1)/(1-t*t)
    fac = 10**54
    lo = F(floor(alpha*y*fac),fac)
    hi = F(-floor(-alpha*high*fac),fac)
    k = 1 if hi < 1 else 4
    a = floor(UNIT*exp_neg(hi/k)[0]**k)
    b = -floor(-UNIT*exp_neg(lo/k)[1]**k)
    assert 0 < a < b <= a+2
    return a,b


def expansion(h, alpha, m):
    """Coefficients and tail of (2/h)^alpha (-4/h)^j (1-x/h)^(-alpha-j)."""
    a,b = power(h,alpha)
    table = []
    p,q = alpha.numerator,alpha.denominator
    for j in range(m+1):
        l,r = a,b
        terms = []
        for n in range(R+1):
            terms.append((l,r) if j%2 == 0 else (-r,-l))
            f = p+q*(j+n)
            d = h*q*(n+1)
            l,r = l*f//d,(r*f+d-1)//d
        # r bounds the absolute coefficient at R+1. Sum on |x|<=1.
        num = h*(R+2)
        assert num > R+3+j
        tail = 1+r*num//(num-R-2-j-(alpha>1))
        table.append((terms,tail))
        a,b = a*4//h,(b*4+h-1)//h
    return table


def verify(edges, vec, s, lower):
    """For lower=True verify L_s p > p. For upper verify L_s p < p."""
    assert len(edges)==len(vec)>0
    m = len(vec[0])-1
    assert 0 <= m <= R
    assert all(len(v)==m+1 and all(type(x) is int for x in v) for v in vec)
    bases = [expansion(h,2*s,m) for h in (3,5,7)]
    translated = [[sum(c*comb(k,j) for k,c in enumerate(row) if k>=j)
                   for j in range(m+1)] for row in vec]
    margins = []
    for i,row in enumerate(edges):
        assert len(row)==3 and all(-1 <= d < len(edges) for d in row)
        v = vec[i]
        assert v[0] > sum(map(abs,v[1:])), ("not positive",i)
        A = [-a*UNIT for a in v]+[0]*(R-m)
        B = list(A)
        rem = 0
        for t,d in enumerate(row):
            if d<0:
                continue
            for u,(terms,tail) in zip(translated[d],bases[t]):
                rem += abs(u)*tail
                for k,(a,b) in enumerate(terms):
                    A[k] += u*(a if u>=0 else b)
                    B[k] += u*(b if u>=0 else a)
        # |x| <= 7/12 < 3/5. Round all costs up, even when exactly integral.
        out = sum(1+max(abs(a),abs(b))*3**k//5**k
                  for k,(a,b) in enumerate(zip(A[1:],B[1:]),1))
        main = A[0] if lower else -B[0]
        assert main > out+rem, ("inconclusive",s,i)
        margins.append((F(main-out-rem,v[0]*UNIT),i))
    margin, i = min(margins)
    return dict(bound=str(s), worst_vertex=i, minimum_margin_times_10_22=floor(margin*10**22))
