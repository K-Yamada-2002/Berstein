"""An outer estimate for V, and separation of the two possible displacements."""
from fractions import Fraction as F
from functools import lru_cache
from gold import s, ratio, P, Q, X, Y, BETA, LIMIT, matrix

B = F(".48438298420832455163436078048138219")
T = F("4.54707696691988331684075761595134269")
EPS = F(101,10**19)


@lru_cache(None)
def box(w):
    """Pair of intervals for the unused tail and for the whole arm (or None)."""
    if not w:
        return F(1,5),F(5,6),F(1,5),F(5,6)
    v = w[:-1]
    _,_,c,d = matrix(v)
    l,h,_,_ = box(v)
    k = int(w[-1])
    a = max(F(1,5),1/h-k)
    b = min(F(5,6),1/l-k,T-k-F(c,d))
    if a>b:
        return None
    p,q,c,d = matrix(w)
    x,y = (p*a+q)/(c*a+d),(p*b+q)/(c*b+d)
    return a,b,min(x,y),max(x,y)


def prefixes():
    n = [("","",1+B),("","",2-B)]
    counts = []
    for _ in range(32):
        keep = []
        for x,y,t in n:
            for a in "1234":
                u = x+a
                left = box(u)
                if not left:
                    continue
                for b in "1234":
                    v = y+b
                    if u>v:
                        continue
                    right = box(v)
                    if right and left[2]+right[2]<=t+EPS and left[3]+right[3]>=t-EPS:
                        keep.append((u,v,t))
        n = keep
        counts.append(len(n))
    assert n and all(t==1+B and x.startswith(P+"1"*8) and y.startswith(Q+"1"*8)
                     for x,y,t in n)
    return counts


def displacements():
    assert len(P)%2==0 and len(Q)%2==1
    assert B < BETA < B+F(1,10**35)
    assert T-F(1,10**35) < LIMIT < T
    assert B+EPS > BETA+F(1,10**17)
    assert X==(456242531865+s)/633109274461
    assert Y==(327101749388-s)/428286547421
    assert LIMIT==(23547355293+4*s)/5178569764
    assert 0<ratio<F(".146")
    assert 4+F(1,2)+F(1,5)>T
    assert 1/(2+1/(T-F(1,3)))<F(".447")

    def delta(t):
        return (s-t)/(t+1+s)

    lo,hi = F(".082"),F(".191")
    assert lo < delta(F(".447")) < delta(F(6,23)) < hi
    assert hi*F(".146")**4 < F(".001")
    den = []
    for w in (P,Q):
        _,_,c,d = matrix(w)
        assert 0 < d-c*(1+s) < d+c*s
        den.append(d+c*s)
    a = den[1]/den[0]
    assert F(".347")<a*a<F(".348")
    assert F(".348")*hi/lo*F("1.001") < F(".99")
    assert F(".347")*lo/hi/F("1.001")/F(".146") > F("1.01")
    assert 1600*T*T < 34000


def verify():
    displacements()
    return prefixes()


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    print(verify())
