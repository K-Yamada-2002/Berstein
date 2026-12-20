"""Recurrent holes below maxima of specific background shifts, with no free mark."""
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import json

from chart import Language, cf_matrix, cf_outer, digits
from maxima import candidates, maximum
from verify import inward

HERE = Path(__file__).resolve().parent


class Cut:
    def __init__(self, lg, stem, period, extra):
        self.lg = lg
        u = digits(stem+period[:extra])
        w = digits(period[extra:]+period[:extra])
        self.u = u
        self.offset = extra
        self.state = lg.scan(u)
        assert len(w)%2 == 0 and lg.scan(u+w) == self.state
        self.options = sorted(lg.allowed_digits(self.state),reverse=len(u)%2==1)
        assert self.options[0] == w[0]
        # alpha is the maximizing continuation in the original orientation.
        self.alpha = cf_outer(w*60)
        assert lg.extremal_tail(self.state,len(u)%2==1).digits(len(w)) == w
        p,a,q,b = cf_matrix(w)
        self.trace = a+q
        assert a*q-b*p == 1 and self.trace>2
        lo,hi = self.alpha
        # alpha and -beta are the two fixed points of the period.
        self.beta = p/(b*hi), p/(b*lo)
        _,_,m,n = cf_matrix(u)
        self.d = m+n*lo, m+n*hi
        assert 0<lo<hi and self.beta[0]>0 and self.d[0]>0

    def coefficient(self, bounds):
        # Enclose |x-alpha| (alpha+beta) / ((x+beta)*D_u(alpha)^2).
        l,h = bounds
        a,A = self.alpha
        b,B = self.beta
        d,D = self.d
        return (max(0,a-h,l-A)*(a+b)/((h+B)*D*D),
                max(A-l,h-a)*(A+B)/((l+b)*d*d))

    def hull(self, digits_after):
        state = self.lg.scan(self.u+digits_after)
        assert state is not None
        ends = []
        for low in (False,True):
            tail = self.lg.extremal_tail(state,low != bool(len(digits_after)%2))
            ends.append(self.coefficient(cf_outer(digits_after+tail.digits(100))))
        unit = 10**80
        lo,hi = min(x for x,y in ends), max(y for x,y in ends)
        return F((unit*lo)//1,unit), F(-((-unit*hi)//1),unit)

    def scalar(self):
        # A is an upper bound on the inner width, B a lower bound on
        # the first competing deficit. Ignore tiny lower rounding errors.
        a = self.hull((self.options[0],))[1]
        b = self.hull((self.options[1],))[0]
        assert 0 < a < b
        return a,b

    def pieces(self, depth):
        level = [(self.options[0],)]
        for _ in range(depth):
            level = [v+(d,) for v in level for d in
                     self.lg.allowed_digits(self.lg.scan(self.u+v))]
        return [self.hull(v) for v in level]


def contraction(trace):
    q = 10**80
    root = isqrt((trace**2-4)*q*q)
    return (F(2*q,trace*q+root+1)**2, F(2*q,trace*q+root)**2)


def decompose(lg, u, w):
    cuts = [Cut(lg,u,w,i) for i in range(len(w))]
    assert len({c.trace for c in cuts})==1
    return [(c,*c.scalar()) for c in cuts if len(c.options)>=2]


def shared(left, right):
    tr = left[0][0].trace
    lo,hi = contraction(tr)
    powers = {k:sorted((lo**k,hi**k)) for k in range(-6,7)}
    scores = []
    for c,a,b in left:
        for d,x,y in right:
            for k,(p,q) in powers.items():
                scores.append((min(b,p*y)/(a+q*x)-1,c.offset,d.offset,k))
    score, i, j, k = max(scores)
    if score>0:
        return score, dict(mode="single", offsets=[i,j], shift=k)
    # A simple cut on each arm need not expose a hole. Use all subcylinders
    # three digits below each inner branch, with the same period count.
    c,_,b = left[-1]
    d,_,y = right[-1]
    top = min(b,y)
    A,B = c.pieces(3),d.pieces(3)
    sums = sorted((l+u,h+v) for l,h in A for u,v in B if l+u<top)
    edge, gaps = 0,[]
    for l,h in sums+[(top,top)]:
        if 0 < edge < l:
            gaps.append((l/edge-1,edge,l))
        edge = max(edge,h)
    score, a, b = max(gaps)
    return score, dict(mode="union", offsets=[c.offset,d.offset], shift=0,
                       depth=3, pieces=[len(A),len(B)], sums=len(sums),
                       inward_gap=[inward(a,True,40),inward(b,False,40)])


def independent(left, right):
    p,q = left[0][0].trace, right[0][0].trace
    h = (p*p-4)*(q*q-4)
    assert isqrt(h)**2 != h
    score,i,j = max((1/(a/b+x/y)-1,c.offset,d.offset)
                    for c,a,b in left for d,x,y in right)
    return score, dict(mode="dense", offsets=[i,j])


def gaps(a):
    lg = Language([1,2,3],map(digits,a["bans"]))
    x,y = [decompose(lg,u,w) for u,w in zip(a["stems"],a["period"])]
    traces = [x[0][0].trace,y[0][0].trace]
    score, data = shared(x,y) if traces[0]==traces[1] else independent(x,y)
    assert score > 0
    return dict(traces=traces,**data,relative_lower=inward(score,False,12))


def groups():
    for tag, _, bans in candidates():
        yield tag, bans
    for tag in ["nine","short","trim","five","spur","mix","hazel","bud"]:
        yield tag, json.loads((HERE/(tag+".json")).read_text())["bans"]
    for tag, bans in [
        ("sweep0m","111312 1213112 1313 2113121 213111 21312 3131"),
        ("wave1s","111312 12131 13121 1313 213111 21312 3131"),
        ("four","1313 3131 2131 1312"),
        ("kf","131"),
        ("three","131 32313 31323"),
        ("low","131 2132 2312 2313 3132"),
    ]:
        yield tag, bans.split()


def main():
    result, values = {}, {}
    for tag,bans in groups():
        a = dict(bans=bans,**maximum(bans))
        assert values.setdefault(a["upper"],a["algebraic"]) == a["algebraic"]
        result[tag] = dict(maximum=a["upper"],**gaps(a))
    assert len(result) == len({tuple(sorted(b)) for _,b in groups()}) == 49
    assert len({x["maximum"] for x in result.values()}) == 43
    print(json.dumps(result,indent=2))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    main()
