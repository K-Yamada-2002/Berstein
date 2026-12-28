"""New entrance rows for the ten-rule recurrence. Uses the certified cover as a lemma."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import cache
import argparse
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory


if not __debug__:
    raise SystemExit("enable assertions")
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "2026-12-28-marked"))
import period as n
from audit_landings import Chart, N, D, Q, W

START = F("3.64")
END = F("4.36646181646658")
THRESHOLD = F("4.31157660")
CHAIN = HERE / "chain.txt"


@cache
def interval(word, bounds):
    l, h = bounds
    for a in reversed(word):
        l, h = 1/(int(a)+h), 1/(int(a)+l)
    return l, h


def shape(word):
    return interval(word[::-1], (F(0), F(0)))[0]


def contexts(c):
    # History prior to the activating 2, plus the state at each step.
    # Retain precisely the bits used by the conditional cuts.
    menus = []
    for line in n.n.headers():
        origins, word = line.decode().split()
        menus.append((tuple(map(int,origins.split(","))), word))
    assert n.STRONG[5:12] == tuple((v,w+"2",n.d.C[:9],"") for v,w in menus)
    begin = [frozenset((j,0) for j,(origins,_) in enumerate(menus) if i in origins)
             for i in range(34)]
    states = [(i,begin[i]) for i in (1,32)]
    by_vertex = defaultdict(list)
    for i,active in states:
        for j in (8,27):
            if i == j:
                assert any(k == len(menus[a][1]) and (a == 6) == (i == 27)
                           for a,k in active)
        by_vertex[i].append(active)
        for d, dest in enumerate(c.adj[i],1):
            if dest < 0:
                continue
            bits = begin[dest] | {(a,k+1) for a,k in active
                                  if menus[a][1][k:k+1] == str(d)}
            if (dest,bits) not in states:
                states.append((dest,bits))

    # Start with the union hull for the prescribed origins exactly as
    # the actual C++ check does. Use exact fractions for all updates.
    ranges = {}
    for j,(origins,word) in enumerate(menus):
        l = F(min(c.box[i][0] for i in origins),Q)
        h = F(max(c.box[i][1] for i in origins),Q)
        for k in range(len(word)+1):
            ranges[j,k] = interval(word[:k][::-1],(l,h))
    assert len(states) == 47 and len(by_vertex) == 34
    return by_vertex, ranges


def past_ranges():
    # Reverse paths through the graph WITH the uncompleted bans.
    # Compute enclosure on depth 64, then shrink by the uniform
    # diameter bound. This is an INNER bound on the extremal range.
    nodes, edges = n.d.guard.machine(n.d.guard.q.chart_data(), n.SIMPLE)
    prev = defaultdict(list)
    for i,d,j in edges:
        prev[j].append((d,i))
    live = set(prev)
    while True:
        new = {j for j in live if any(i in live for _,i in prev[j])}
        if new == live:
            break
        live = new
    levels = dict.fromkeys(live,(F(0),F(1)))
    for _ in range(64):
        nxt = {}
        for j in live:
            candidates = [interval(str(d),levels[i]) for d,i in prev[j] if i in live]
            nxt[j] = min(a for a,b in candidates), max(b for a,b in candidates)
        levels = nxt
    err = F(1,2**63)
    back = {j:(x+err,y-err) for j,(x,y) in levels.items() if x+err < y-err}

    # Finite upper enclosure for all possible futures.
    edges_out = defaultdict(list)
    for i,d,j in edges:
        edges_out[i].append((str(d),j))
    levels = dict.fromkeys(range(len(nodes)),(F(0),F(1)))
    for _ in range(48):
        nxt = {}
        for i,links in edges_out.items():
            options = [interval(d,levels[j]) for d,j in links if j in levels]
            if options:
                nxt[i] = min(x for x,y in options), max(y for x,y in options)
        levels = nxt
    return back, levels, edges_out


def extend(i, rng, back, future, adj, trace):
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
                assert bound < THRESHOLD
                trace["tests"] += 1
                trace["maximum"] = max(bound,trace["maximum"])
            todo.append((j,interval(digit,(l,h)),depth+1))


def entries(root, plan):
    c = Chart(root)
    assert n.d.plan.filehash(root/"rows") == n.d.plan.PINS["rows"]
    rows = (root/"rows").read_bytes().splitlines()
    assert len(rows) == N*N*2*W
    active, reach = contexts(c)
    past, future, adj = past_ranges()
    trace = Counter()
    cap, simple, _, _ = n.bounds()
    assert THRESHOLD < F(cap["lower"]) and simple["states"] == 111
    assert max(map(len,simple["pads"])) <= 4
    excluded = {int(line.split()[0]) for line in n.CUTS.read_text().splitlines()}
    with plan.open() as f:
        next(f)
        assert int(next(f)) == len(n.RULES)
        for _ in n.RULES:
            next(f)
        size = int(next(f))
        for k, line in enumerate(f,1):
            excluded.add(int(line.split(" ",1)[0]))
        assert k == size == 923910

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

    marks = Counter()
    largest = F(4)
    front = START
    margin = F(1)
    count = 0
    heights = []
    for line in CHAIN.read_text().splitlines():
        x, i, y, j, row, u, v = line.split()
        i,j,row,u,v = map(int,(i,j,row,u,v))
        assert row not in excluded
        k = row%W
        assert row//W == 2*(N*i+j)+(len(x)+len(y))%2
        data = list(map(int,rows[row].split()))
        assert (u,v) in zip(data[::2],data[1::2])
        l,h,w,alpha = arm(x,i)
        m,b,z,beta = arm(y,j)
        if (x,i)==(y,j):
            assert k==W-1
        else:
            assert c.ratio[k]*w[1]<Q*z[0] and Q*z[1]<c.ratio[k+1]*w[0]
        a0,a1 = (D-v,D-u) if len(x)%2 else (u,v)
        lower = 3+((D-a0)*(l[1]+m[1])+a0*(h[1]+b[1]))/D
        upper = 3+((D-a1)*(l[0]+m[0])+a1*(h[0]+b[0]))/D
        assert lower < front < upper
        margin = min(margin, front-lower, upper-front)
        front = upper
        for word, state, tail, other in ((x,i,alpha,(m[0],b[1])),(y,j,beta,(l[0],h[1]))):
            marks[state] += 1
            left,right = interval(word[::-1]+"3",other)
            assert left < right
            if not (state in past and past[state][0] < left < right < past[state][1]):
                trace["exceptions"] += 1
                extend(state,(left,right),past,future,adj,trace)
            for ix, digit in enumerate(word):
                if digit != "3":
                    continue
                near = interval(word[:ix][::-1]+"3",other)[1]
                far = interval(word[ix+1:],tail)[1]
                largest = max(largest,3+near+far)
                assert 3+near+far < THRESHOLD
                heights.append(3+near+far)
        count += 1
    assert front>END
    trace["maximum"] = str(trace["maximum"])
    def floor(x):
        return str(F((x*10**24).__floor__(),10**24))
    return dict(extra=dict(trace), entrances=count, distinct=arm.cache_info().currsize,
                states=dict(sorted(marks.items())), backwards=len(past),
                prefix_sites=len(heights), prefix_upper=str(largest),
                start=str(START), end=str(END), margin=floor(margin),
                last=floor(front), sha256=n.d.plan.filehash(CHAIN),
                exclusions=n.d.plan.filehash(n.CUTS), alarms=n.d.plan.filehash(plan))



def run(root, ranks, cached):
    import gaps
    record = json.loads(n.RECEIPT.read_text())
    n.check(record)
    if cached is None:
        inputs = n.prepare(root, ranks)
        assert inputs["plan"] == record["proof"]["plan"]
        cached = root/"alarms"
    else:
        n.d.old.pitch.replay.base.data(root)
    ans = entries(root, cached)
    assert ans["sha256"] == "c4bdf46464a2ddb610efe2d0364d479142d325d202e6f727f89339bf986e54fa"
    assert ans["exclusions"] == record["histories"]["sha256"]
    assert ans["alarms"] == record["proof"]["plan"]["sha256"]
    assert (ans["entrances"],ans["distinct"],ans["prefix_sites"]) == (965,363,1325)
    x = ans["extra"]
    assert (x["exceptions"],x["visits"],x["tests"],x["depth"]) == (1,43,15,16)
    assert F(x["maximum"]) < F("4.31123")
    assert F(ans["margin"]) > F("0.0000000001700")
    assert F(ans["last"]) > END > F(record["proof"]["guard"]["upper"])
    test = gaps.proof()
    assert 0 < F(test["excluded"][0]["left"])-END <= F("0.00000000006442")
    return dict(cover=ans, obstruction=test)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    m = parser.add_mutually_exclusive_group()
    m.add_argument("--cached-plan", type=Path, help="use an alarms file with the pinned checksum")
    m.add_argument("--cached-ranks", type=Path, help="directory with bres and lowres")
    with TemporaryDirectory() as tmp:
        args = parser.parse_args()
        print(json.dumps(run(Path(tmp),args.cached_ranks,args.cached_plan),indent=2))
