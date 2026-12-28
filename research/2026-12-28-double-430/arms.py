"""Exact independent mixing. Each outward arm is oriented away from a marked 3."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
import json

from common import A41, A43, chart, enclosure, g, interval, report, same

Q41, Q43 = F(41,10), F(43,10)
EXTRA = "112312131132121"
L41 = (("2122112221121121331333", "121333"), ("12123121231211121121331333", "121333"))
U41 = (("2122111111211321121331333", "121333"), ("12123121231211322", "111322211322"))
L43 = (("12113123121311321211111113312112112", "31213113211211221331112112"),
       ("112111131112111311111113312112112", "31213113211211221331112112"))
V43 = (("121131231213", "1132121111111331211211231213"),
       ("112111131112111311111113", "3121121123121311321211111113"))
U43 = (("121111111133", "12211211222132213112211133"),
       ("1121322131", "12211133122112112221322131"))


def entrances(t, q):
    size = 14 if q == Q41 else 10
    queue, keep = [(0, ("",""))], []
    dropped = 0
    for i, w in queue:
        assert max(map(len,w)) <= 30
        if min(map(len,w)) >= size and i in t.fwd:
            mid = len(w[1])
            word = w[1][::-1]+"3"+w[0]
            if any(g.window(word,j)[0] > q for j,d in enumerate(word) if d == "3" and j != mid):
                dropped += 1
            else:
                keep.append((i,w))
        else:
            for k,s,j in t.live[i]:
                v = list(w)
                v[s] += k
                queue.append((j,tuple(v)))
    assert len(keep) == (202 if q == Q41 else 38)
    return keep, dropped


def both(t, entries):
    # A unified automaton on both projections. The desired digit uses flag 1.
    fwd = {-1: []}
    num = -2
    for s in (0,1):
        for i,row in t.fwd.items():
            fwd[s,i] = [(k,int(s == h),(s,j)) for k,h,j in row]
        for i,w in entries:
            j = (s,i)
            for d in w[s][1:][::-1]:
                fwd[num] = [(d,1,j)]
                j = num
                num -= 1
            fwd[-1].append((w[s][0],1,j))
    back = g.reverse(fwd)
    back[-1] = [("3",1,(-1,))]
    for i,row in fwd.items():
        back[(i,)] = [(k,h,(j,)) for k,h,j in row]
    return fwd, back


def greedy(graph, start, low=False):
    states = frozenset(start)
    seen, word, visits = {}, "", []
    while (states,low) not in seen:
        assert states and len(word) <= 500
        seen[states,low] = len(word)
        if -1 in states:
            visits.append(len(word))
        options = list(g.expand(graph,states,1))
        digit = (max if low else min)(k for k,j in options)
        states = frozenset(j for k,j in options if k == digit)
        word += digit
        low = not low
    h = seen[states,low]
    return (word[:h],word[h:]), visits


def rivals(fwd, back, critical, q):
    count, hits = 0, []
    below = F("4.0990652") if q == Q41 else F("4.2999")
    assert below < interval(critical)[0] < interval(critical)[1] < q
    for i,row in fwd.items():
        for k,s,j in row:
            if k != "3" or not s:
                continue
            count += 1
            x, visits = greedy(back,[i])
            y, _ = greedy(fwd,[j])
            if interval((x,y))[1] < below:
                continue
            assert same((x,y), critical) and not visits
            hits.append((i,j))
    assert len(hits) == 4
    return dict(threes=count, hits=sorted(hits), below=str(below))


def avoid(fwd):
    bans = (EXTRA,EXTRA[::-1])
    pre = {w[:i] for w in bans for i in range(len(w))}
    queue, ids, out = [(-1,"")], {(-1,""):-1}, {}
    for i,p in queue:
        row = out[ids[i,p]] = []
        for k,s,j in fwd[i]:
            z = p+k if s else p
            if z.endswith(bans):
                continue
            while z not in pre:
                z = z[1:]
            if (j,z) not in ids:
                ids[j,z] = len(ids)
                queue.append((j,z))
            row.append((k,s,ids[j,z]))
    return g.trim(out)


def locate(fwd, cut, expected_left, expected_right):
    # The actual extreme images of each projected pair of cylinders.
    @lru_cache(None)
    def extreme(states, low):
        return greedy(fwd,states,low)[0]

    def end(states,word,low):
        head, period = extreme(states,low ^ (len(word)%2 != 0))
        return word+head, period

    lower = interval(expected_left)
    upper = interval(expected_right)
    a,b = interval(cut)
    assert lower[1] < a < b < upper[0]
    root = frozenset({-1})
    queue = [(root,"",root,"")]
    counts = Counter()

    @lru_cache(None)
    def children(states):
        opts = {}
        for k,j in g.expand(fwd,states,1):
            opts.setdefault(k,set()).add(j)
        return [(k, frozenset(u)) for k,u in opts.items()]

    for i,w,j,v in queue:
        assert len(queue) < 500
        x,y = end(i,w,True), end(j,v,True)
        X,Y = end(i,w,False), end(j,v,False)
        if interval((x,y))[0] > b:
            counts["right"] += 1
            if interval((x,y))[0] <= upper[1]:
                assert same((x,y),expected_right)
                counts["first"] += 1
            continue
        if interval((X,Y))[1] < a:
            counts["left"] += 1
            if interval((X,Y))[1] >= lower[0]:
                assert same((X,Y),expected_left)
                counts["last"] += 1
            continue
        # Split in the coordinate with greater span. This choice is heuristic.
        if interval((X,y))[1] < interval((x,Y))[1]:
            i,w,j,v = j,v,i,w
        for k,r in children(i):
            queue.append((r,w+k,j,v))
    assert counts["first"] and counts["last"]
    return dict(visited=len(queue), counts=counts, lower=report(expected_left),
                upper=report(expected_right), states=len(fwd))


def seams(z, cap):
    """Check all noncentral sites and the exits from both repeated ends to 2."""
    rad = 24
    (a,b),(c,d) = z
    assert b == d and cap < interval(z)[0]
    w = (a+b*12)[::-1]+"3"+c+d*12
    mid = len(a)+12*len(b)

    def test(word,indices):
        return max((g.window(word[i-rad:i+rad+1],rad)[1] for i in indices
                    if word[i] == "3"), default=0)

    upper = test(w, (i for i in range(rad,len(w)-rad) if i != mid))
    assert upper < cap
    # One full period well inside each repeating end is included.
    assert 12*len(b) >= 2*rad+len(b)
    v = b*12+"2"*(2*rad)
    tail = test(v, range(rad,len(v)-rad))
    assert tail < cap
    return dict(upper=str(upper), tail=str(tail), cap=str(cap))


def evaluate(q):
    t = chart(q,marked=True)
    assert len(t.parts) == 1
    start, drops = entrances(t,q)
    b = g.trim({i:[e for e in row if e[0] != "3"] for i,row in t.fwd.items()})
    assert b
    fwd, back = both(t,start)
    critical = A41 if q == Q41 else A43
    cert = dict(graph=t.stats, entries=len(start), rejected=drops, binary=len(b),
                rivals=rivals(fwd,back,critical,q), critical=report(critical))
    if q == Q41:
        cert.update(raw=locate(fwd,A41,L41,U41), seam=seams(L41,F("4.098")))
    else:
        assert g.window(EXTRA,7)[0] > F("4.29949") > interval(V43)[1]
        lo,hi = interval(V43)
        a,b = interval(L43)
        assert F("2.08255e-25") < lo-b < hi-a < F("2.08256e-25")
        cert.update(raw=locate(fwd,A43,V43,U43),
                    safe=locate(avoid(fwd),A43,L43,U43),
                    difference=enclosure(lo-b,hi-a), seam=seams(L43,F("4.29946")))
    return cert


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    print(json.dumps({str(q):evaluate(q) for q in (Q41,Q43)},indent=2,sort_keys=True))
