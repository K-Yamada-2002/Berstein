"""Additional entrances using the eight-rule closure as a lemma.

The checks on rows and arms are adapted from ../2026-12-28-fork/entries.py.
The free arms have the old ceiling. Fixed sites may have a higher one.
"""
import argparse
from collections import Counter
from fractions import Fraction as F
from functools import cache
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "2026-12-28-fork"))
import entries as e
from cycles import check_cycle
from entries import n, Chart, N, D, Q, W, interval, shape


def b(x):
    return F("4.366461816")+F(x)/10**12


TESTS = (
    ("first", "466.58", "524.30680", "4.31157660"),
    ("g", "524.35", "526.7008", "4.31157660"),
    ("H31194", "524.30680", "526.70526", "4.311938062"),
    ("H31207", "524.30680", "526.71905", "4.31207"),
    ("H312075128", "526.71905", "526.8", "4.312075128"),
    ("H31208", "524", "38440.74", "4.31208"),
    ("H3121", "524", "118592.10", "4.3121"),
    ("H3125", "524", "798320", "4.3125"),
    ("H314", "524", "38643774", "4.314"),
    ("Hmin", "38643774", "55675465.68726", "4.325630468021682"),
    ("Hpeak", "55675465.68726", "55675465.68736", "4.32563046802168765"),
    ("Ipre", "55675465.68736", "66112350", "4.325630468021682"),
    ("Ipost", "117744411000", "117744450274.58360134759916", "4.32563"),
    ("I2", "526.74", "526.96206", "4.31157660"),
    ("I3", "5397.95", "11917.39", "4.31157660"),
    ("I4", "54103.31", "79992.33", "4.31208"),
    ("I5", "513349.44", "698039.58", "4.31157660"),
    ("I6", "13622453.03", "18711981.63", "4.31157660"),
)


def extend(i, rng, back, future, adj, trace, ceiling):
    todo = [(i,rng,0)]
    while todo:
        i, (l,h), depth = todo.pop()
        trace["visits"] += 1
        trace["depth"] = max(trace["depth"],depth)
        assert depth < 30 and trace["visits"] < 10000
        if i in back and back[i][0] < l <= h < back[i][1]:
            continue
        for digit,j in adj[i]:
            if j not in future:
                continue
            if digit == "3":
                bound = 3+h+future[j][1]
                assert bound < ceiling, (trace, float(bound), ceiling)
                trace["tests"] += 1
                trace["maximum"] = max(bound,trace["maximum"])
            todo.append((j,interval(digit,(l,h)),depth+1))


def stable(c, rows, active, past, omitted):
    """An entrance valid after arbitrary ternary prefixes ending in sixteen 2s."""
    i = 16
    row = (2*(N*i+i)+1)*W-1
    assert row == 576962 and row not in omitted
    data = list(map(int,rows[row].split()))
    assert (25,189) in zip(data[::2],data[1::2]) and D == 208
    assert frozenset() in active[i]
    assert c.adj[i][1] == i
    r,s = interval("2"*16,(F(0),F(1)))
    lo,hi,a,A,d,B = [F(t,Q) for t in c.box[i]]
    assert lo < r < s < hi and past[i][0] < r < s < past[i][1]

    def project(p,x):
        return x/(1+p*x)
    small = project(s,d)-project(s,A)
    big = project(r,B)-project(r,a)
    ratio = F(999,1000)*small/big
    assert F(c.ratio[-2],Q) < ratio < 1 and c.ratio[-1] == Q
    # P_p(K) + t P_q(K), 0.999 <= t <= 1.001. Both sums below
    # use the worst ends before contracting the output band.
    L = F(2001,1000)*(183*project(r,A)+25*project(r,B))/D
    H = F(1999,1000)*(19*project(s,a)+189*project(s,d))/D
    assert H-L > F(1,2)
    return dict(row=row,shape=[str(r),str(s)],ratio_lower=str(ratio),
                interval=[str(L),str(H)])


def check_cover(root, plan):
    record = json.loads(n.RECEIPT.read_text())
    n.check(record)
    assert n.d.plan.filehash(plan) == record["proof"]["plan"]["sha256"]
    assert n.d.plan.filehash(n.CUTS) == record["histories"]["sha256"]
    assert n.d.plan.filehash(root/"rows") == n.d.plan.PINS["rows"]
    c = Chart(root)
    rows = (root/"rows").read_bytes().splitlines()
    assert len(rows) == N*N*2*W
    active, reach = e.contexts(c)
    past, future, adj = e.past_ranges()
    assert F(record["proof"]["guard"]["lower"]) > e.THRESHOLD == F("4.31157660")
    excluded = {int(line.split()[0]) for line in n.CUTS.read_text().splitlines()}
    with plan.open() as f:
        next(f)
        assert int(next(f)) == len(n.RULES)
        for _ in n.RULES:
            next(f)
        size = int(next(f))
        for k, line in enumerate(f,1):
            excluded.add(int(line.split(" ",1)[0]))
        assert k == size == 887274

    @cache
    def arm(w, i):
        assert w and set(w) <= set("123") and 0 <= i < 34
        p = shape(w)
        r, R, a, A, b, B = (F(j,Q) for j in c.box[i])
        assert r < p < R
        assert any(all(reach[tag][0] < p < reach[tag][1] for tag in tags)
                   for tags in active[i])
        low = sorted((interval(w,(a,a))[0],interval(w,(A,A))[0]))
        high = sorted((interval(w,(b,b))[0],interval(w,(B,B))[0]))
        if len(w)%2:
            low,high = high,low
        assert low[0]<=low[1]<high[0]<=high[1]
        return low,high,(high[0]-low[1],high[1]-low[0]),(a,B)

    results = {"stable":stable(c,rows,active,past,excluded)}
    def chain(name, x0, x1, cap, lines):
        trace = Counter()
        largest = F(4)
        front = b(x0)
        margin = F(1)
        count = 0
        heights = []
        for line in lines:
            x, i, y, j, row, u, v = line.split()
            i,j,row,u,v = map(int,(i,j,row,u,v))
            assert row not in excluded, (name, count, row)
            k = row%W
            assert row//W == 2*(N*i+j)+(len(x)+len(y))%2
            data = list(map(int,rows[row].split()))
            assert (u,v) in zip(data[::2],data[1::2])
            l,h,w,alpha = arm(x,i)
            m,B,z,beta = arm(y,j)
            if (x,i)==(y,j):
                assert k==W-1
            else:
                assert c.ratio[k]*w[1]<Q*z[0] and Q*z[1]<c.ratio[k+1]*w[0]
            a0,a1 = (D-v,D-u) if len(x)%2 else (u,v)
            lower = 3+((D-a0)*(l[1]+m[1])+a0*(h[1]+B[1]))/D
            upper = 3+((D-a1)*(l[0]+m[0])+a1*(h[0]+B[0]))/D
            assert lower < front < upper, (name, count, float(10**12*(lower-b(0))),float(10**12*(front-b(0))),float(10**12*(upper-b(0))))
            margin = min(margin, front-lower, upper-front)
            front = upper
            for word, state, tail, other in ((x,i,alpha,(m[0],B[1])),(y,j,beta,(l[0],h[1]))):

                left,right = interval(word[::-1]+"3",other)
                assert left < right
                if not (state in past and past[state][0] < left < right < past[state][1]):
                    trace["exceptions"] += 1
                    extend(state,(left,right),past,future,adj,trace,F(cap))
                for ix, digit in enumerate(word):
                    if digit != "3":
                        continue
                    near = interval(word[:ix][::-1]+"3",other)[1]
                    far = interval(word[ix+1:],tail)[1]
                    largest = max(largest,3+near+far)
                    assert 3+near+far < F(cap), (name, count, word, ix, float(3+near+far))
                    heights.append(3+near+far)
            count += 1
        assert front > b(x1), (name, x1, float((front-b(0))*10**12))
        trace["maximum"] = str(trace["maximum"])
        assert b(x0)<b(x1)
        return dict(start=x0, end=x1, cap=cap, rows=count,
                             prefix_sites=len(heights), upper=str(largest),
                             exceptions=dict(trace), margin=str(margin),
                             last=str(front))

    for name,x0,x1,cap in TESTS:
        path = HERE/(name+".txt")
        results[name] = chain(name,x0,x1,cap,path.read_text().splitlines())
        results[name]["sha256"] = n.d.plan.filehash(path)
    path = HERE/"shoulder.txt"
    cap = "4.32224"
    stream = iter(path.read_text().splitlines())
    blocks = []
    point = "59211000"
    for line in stream:
        kind,x,y,*args = line.split()
        assert point == x and b(x) < b(y)
        if kind == "band":
            size, = map(int,args)
            group = [next(stream) for _ in range(size)]
            proof = chain(str(len(blocks)),x,y,cap,group)
        else:
            assert kind == "cycle"
            h,k,m,sz,t,ct = args
            parts = [(int(a),[next(stream) for _ in range(int(v))])
                     for a,v in ((m,sz),(t,ct))]
            proof = check_cycle(b(x),b(y),[h,k],parts,F(cap),c,rows,excluded,
                                active,reach,past,future,adj,interval,extend,N,W,D,Q)
        blocks.append(proof)
        point = y
    assert point == "117744411000"
    results["I7"] = dict(start="59211000",end=point,cap=cap,
                         blocks=blocks,sha256=n.d.plan.filehash(path))
    return results


def run(root, ranks=None, plan=None):
    if plan is None:
        n.prepare(root,ranks)
        plan = root/"alarms"
    else:
        n.d.old.pitch.replay.base.data(root)
    return check_cover(root,plan)


if __name__ == "__main__":
    assert __debug__
    parser = argparse.ArgumentParser(description=__doc__)
    m = parser.add_mutually_exclusive_group()
    m.add_argument("--cached-plan", type=Path)
    m.add_argument("--cached-ranks", type=Path)
    args = parser.parse_args()
    with TemporaryDirectory() as tmp:
        res = run(Path(tmp),args.cached_ranks,args.cached_plan)
        print(json.dumps(res,indent=2))
