"""Separate by reading forbidden substrings, using outward integer arithmetic."""
from pathlib import Path
from functools import lru_cache
import json

BANS = tuple(json.loads((Path(__file__).resolve().parents[1]/
                         "2026-12-20-width"/"maxima.json").read_text())["cp35"]["bans"])
Q = 10**21
V = "323111"


@lru_cache(maxsize=None)
def children(s):
    return tuple(c for c in "123" if not any((s+c).endswith(w) for w in BANS))


def ends(word):
    # Starting from either 222 or 111, enclose the extreme continuations
    # by greedy digits. Every step in a word is decreasing.
    def extend(s,upper):
        for k in range(38):
            opts = children(s[-10:])
            s += opts[0] if upper==((len(s)-3)%2==0) else opts[-1]
        a,b = Q//4,4*Q//5
        for d in reversed(s[3:]):
            a,b = Q*Q//(int(d)*Q+b),-(-Q*Q//(int(d)*Q+a))
        return a,b
    return extend(word,False)[0],extend(word,True)[1]


def root(a,b,c):
    def f(x):
        return a*x*x+b*x*Q-c*Q*Q
    l,h = 0,Q
    while h-l>1:
        t = (l+h)//2
        if f(t)<0:
            l = t
        else:
            h = t
    assert f(l)<0<f(h)
    return l,h


def delta(s):
    a,b = ends(s)
    if s.startswith("222"):
        l,h = root(1,2,1)
        p,q = l-Q//10**6,h+Q//10**6
    else:
        l,h = root(55,70,25)
        p,q = root(25,70,55)
    assert 0<a<=b<Q and 0<p<q<Q and 0<l<h<Q
    bounds = []
    for diff in (a-h,b-l):
        for den in ((Q*Q+a*p)*(Q*Q+l*p),(Q*Q+b*q)*(Q*Q+h*q)):
            bounds.extend((diff*Q**4//den,-(-diff*Q**4//den)))
    return min(bounds),max(bounds)


def verify():
    assert len(BANS)==41 and max(map(len,BANS))<=11
    assert all('3' in w for w in BANS)
    for w in ('2'*20,V*5,'111'+V*5):
        assert not any(v in w for v in BANS)
    u = "111"
    count = 0
    for digit in V:
        assert digit in children(u)
        for c in children(u):
            if c!=digit:
                assert delta(u+c)[0]*10**7>437*Q
                count += 1
        u += digit
    assert count==9
    pairs = [("222","111")]
    leaves = 0
    while pairs:
        x,y = pairs.pop()
        a,b = delta(x)
        p,q = delta(y)
        if 10*a+2259*max(0,p)+6095*(Q//10**7)>0 or 10*b+2261*q+6105*(Q//10**7)<0:
            leaves += 1
        else:
            assert len(x)+len(y)<120 and leaves<1000
            if b-a>226*(q-p):
                assert children(x)
                pairs.extend((x+c,y) for c in children(x))
            else:
                assert children(y)
                pairs.extend((x,y+c) for c in children(y))
    return leaves


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    print(verify())
