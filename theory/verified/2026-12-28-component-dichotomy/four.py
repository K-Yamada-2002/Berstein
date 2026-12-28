"""Quaternary interpolation and pressure tests. All powers are certified by integers."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
import json

J = (F(1,5), F(5,6))
MAXIMUM = F("4.52173")
MIXED = F("4.49")
SCALE = 10**12
PADDING = "2"*32


@lru_cache(None)
def span(word):
    if not word:
        return J
    a, b = span(word[1:])
    d = int(word[0])
    return 1/(d+b), 1/(d+a)


def initial():
    for i in range(1,5):
        a,b = span(str(i))
        assert J[0] <= a < b <= J[1]
        if i > 1:
            assert b < span(str(i-1))[0]
    # A 4 only touches 3 or 4. In a transition the opposite arm
    # at a 4 either starts with 3 or has a second digit >= 3.
    assert 4+span("2")[0]+J[0] > MAXIMUM
    assert 4+2*span("3")[0] > MAXIMUM
    assert 3+2*span("13")[0] > MAXIMUM
    m = min(span(w)[0] for w in ("3","43","44"))
    assert 4+span("3")[0]+m > MIXED
    return str(4+span("3")[0]+m)


def allowed(word):
    return not any(w in word for w in ("14","41","24","42","343","31313"))


def safety(w, prev):
    # After w, every site is a 2. In w the past can be arbitrary
    # except for 31312, used only at a branch with a 4.
    assert set(w) <= set("123")
    return max([2+2*J[1]]+
               [3+span(w[:i][::-1]+a)[1]+span(w[i+1:]+PADDING)[1]
                for i, d in enumerate(w) if d == "3" for a in prev])


def cuts():
    caps, comparisons = {}, 0
    assert safety("2",[""]) < MIXED
    assert safety("3",["3","4"]) < MIXED
    for word, up, force, other in (
        ("1133", False, "113", "2"),
        ("23111", True, "231", "1"),
        ("21312", False, "2131", "3"),
        ("331", True, "33/34", "2"),
        ("31312", False, "31312", "4"),
    ):
        prev = ["3","4"] if other=="4" else [""]
        c = safety(word,prev)
        assert c < MIXED
        caps[word] = str(c)
        a,b = span(word+PADDING)
        assert b < span(other)[0] if up else span(other)[1] < a
        heads = force.split('/')
        for z in product("1234",repeat=len(heads[0])-1):
            t = word[0]+''.join(z)
            if not allowed(t) or t in heads:
                continue
            l,h = span(t)
            assert (h < a if up else l > b), (word,t)
            comparisons += 1
    return caps, comparisons


def upper_power(x,power,root):
    # Upper rational approximation to x^(power/root).
    a,b = 0,2*SCALE
    target = x.numerator**power*SCALE**root
    factor = x.denominator**power
    while a+1<b:
        m = (a+b)//2
        if m**root*factor >= target:
            b=m
        else:
            a=m
    assert a**root*factor < target <= b**root*factor
    return b


def branch():
    # Over any nonempty prefix the previous denominator ratio >=1/5.
    # The quaternary 2/3 case needs another split after 3 only
    # when both the 33 and 34 options are present. Then use the
    # 3/4 test and the ban on 343.
    fans = [("113","231"), ("2131","33"), ("2131","34"),
            ("2131","331312","344"), ("31312","4")]
    ans = []
    for fan in fans:
        bounds = []
        for w in fan:
            a,b = 1,5
            for c in map(int,w):
                a,b = b,a+c*b
            bounds.append(upper_power(F(5,b),8,25))
        assert sum(bounds) < SCALE, (fan,bounds)
        ans.append([fan,sum(bounds)])
    return ans


def pressure():
    # Height below MAXIMUM excludes 14,41,24,42. Upper bound for
    # d at 18/25. The actual prefix may be empty (ratio zero).
    bins,steps = 128,80
    nexts = [(0,1,2),(0,1,2),(0,1,2,3),(2,3)]
    edges = {}
    for i in range(bins):
        for d in range(4):
            l = F(bins,(d+1)*bins+i+1)
            h = F(bins,(d+1)*bins+i)
            lo = max(0,(l.numerator*bins-1)//l.denominator)
            hi = min(bins-1,h.numerator*bins//h.denominator)
            assert 0 <= lo <= hi < bins
            assert F(lo,bins) <= l <= h <= F(hi+1,bins)
            edges[i,d] = lo,hi,upper_power(h,36,25)
    v = [[SCALE]*bins for _ in nexts]
    for _ in range(steps):
        u = [[0]*bins for _ in nexts]
        for i in range(bins):
            w = []
            for d in range(4):
                lo,hi,c = edges[i,d]
                w.append((c*max(v[d][lo:hi+1])+SCALE-1)//SCALE)
            for j,g in enumerate(nexts):
                u[j][i] = sum(w[b] for b in g)
        v = u
    high = max(map(max,v))
    assert high < SCALE
    return dict(bins=bins,steps=steps,upper=high)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('enable assertions')
    print(json.dumps(dict(mixed=initial(),cuts=cuts(),scale=SCALE,
                          fans=branch(),pressure=pressure()), indent=2))
