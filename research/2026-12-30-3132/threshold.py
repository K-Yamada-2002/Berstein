"""The first appearance of 3132. Exact arithmetic, independent of graph data."""
from fractions import Fraction as F
from itertools import product
from math import isqrt
import json

LOW,HIGH = F(1,4),F(4,5)
CORE = "313313"
BRIDGE = "21322132223122312"
STEM = BRIDGE+"3"
LOOP = "3133"
BOUND = F(4126046,10**6)
CUTS = ("31*1","21*1","31*22","121*22","321*23","221*23","3221*221",
        "2221*2213","11221*2213","21221*2213","23122*122133",
        "223122*1221321","223122*1221322")
D = 2805


def bounds(word):
    a,b = LOW,HIGH
    for d in map(int,reversed(word)):
        a,b = 1/(d+b),1/(d+a)
    return a,b


def direct(cut):
    u,v = cut.split("*")
    return 3+bounds(u[::-1])[0]+bounds(v)[0]


def forbidden():
    assert all(LOW<bounds(d)[0] and bounds(d)[1]<=HIGH for d in "123")
    assert min(map(direct,CUTS))>BOUND
    banned = set()
    for w in CUTS:
        a = w.replace("*","3")
        banned.update((a,a[::-1]))
    return banned


def force():
    banned = forbidden()
    def arms(head):
        for extra in product("123",repeat=6-len(head)):
            w = head+"".join(extra)
            if not any(v in "3"+w for v in banned):
                yield w,bounds(w)[0]
    a = list(arms("13"))
    b = list(arms("2"))
    score = min(3+x+y for w,x in a if w!="133132" for v,y in b)
    assert score>BOUND
    # At 31*2 the inward arm is 133132 through digit six.
    for k,h in enumerate("133132"):
        if k<2:
            continue
        for d in "123":
            if d!=h:
                w = d+"133132"[:k][::-1]+"32"
                banned.update((w,w[::-1]))
    return banned,score


def completion(w,banned,limit):
    if any(b in w for b in banned):
        return False
    return limit==0 or any(completion(w+d,banned,limit-1) for d in "123")


def prove_minimum():
    banned,score = force()
    r = max(map(len,banned))
    w = STEM+LOOP*(r+1)
    assert len(w)>=len(STEM)+r+len(LOOP)
    assert completion("3"+w,banned,0)
    counts = [0]*5
    for i in range(1,len(STEM)+r+len(LOOP)):
        for d in "123":
            if not (d<w[i] if i%2 else d>w[i]):
                continue
            v = "3"+w[:i]+d
            n = next(j for j in range(5) if not completion(v,banned,j))
            if i>=len(STEM)+r:
                # This same length-r suffix decides all later periods.
                assert not completion(v[-r:],banned,4)
            counts[n] += 1
    return dict(direct=str(min(map(direct,CUTS))),alternative=str(score),
                length=r,first_differences_by_extra_depth=counts)


def prefix(word,t):
    a,b = t
    for d in map(int,reversed(word)):
        a += d
        norm = a*a-D*b*b
        a,b = a/norm,-b/norm
    return a,b


def decimals(a,b,digits=42):
    n = 10**digits
    p = isqrt(D*n**4)
    lo,hi = sorted((a+b*F(p+j,n*n))*n//1 for j in (0,1))
    assert lo==hi
    return f"{lo//n}.{lo%n:0{digits}d}"


def maximum():
    m = F(-3,2),F(1,30)
    assert prefix(LOOP,m)==m
    assert F(1,4) < F(decimals(*m)) < F(3,4)
    a,b = x = prefix(STEM,m)
    y,z = prefix(CORE[1:],x)
    a,b = 3+a+y,b+z
    assert 4<F(decimals(a,b))<BOUND-F(1,10**7)
    # Take the palindromic middle and all phases beyond its second end.
    n = 16
    w = STEM+LOOP*(2*n+2)
    seq = w[::-1]+CORE+w
    assert seq==seq[::-1]
    tests = []
    for j in range(1,len(CORE)+len(STEM)+n+len(LOOP)):
        i = len(w)+j
        if j==len(CORE)-1 or seq[i]!="3":
            continue
        hi = 3+bounds(seq[i-n:i][::-1])[1]+bounds(seq[i+1:i+n+1])[1]
        tests.append(hi)
    assert max(tests)<F(4125,1000)
    return dict(radical=[str(a),str(b)],lower=decimals(a,b),exterior_tests=len(tests),
                exterior_upper=str(max(tests)))


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    print(json.dumps(dict(force=prove_minimum(),minimum=maximum()),indent=2))
