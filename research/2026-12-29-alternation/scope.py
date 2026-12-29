"""One finite prefix test for four gaps, both kinds of height cap."""
from collections import Counter
from fractions import Fraction as F
from functools import cache
import json
from pathlib import Path
import sys

if not __debug__:
    raise SystemExit("enable assertions")

HERE = Path(__file__).resolve().parent
BASE = HERE.parent / "2026-12-28-largest"
sys.path.insert(0, str(BASE))
import ends
import order
from largest import tails, heights, matrix

LOW, HIGH = F("4.5210389"), F("4.5221")
DIGITS = "1234"
BANS = ends.BANS | {"33443", "3343"}
assert len(BANS) == 17
RIGHT = order.ADDITIONAL[3][3]
A, B = RIGHT[:2], RIGHT[2:]
X14 = "12132131312132"
Y13 = "1312313121313"


def pair(rank):
    if rank == 1:
        return ends.LEFT, ends.RIGHT
    _, _, a, b = order.ADDITIONAL[rank]
    return (a[:2], a[2:]), (b[:2], b[2:])


def apply(w, z):
    a, b, c, d = matrix(w)
    return (a*z + b)/(c*z + d)


def minimum(w, site):
    """Earlier digits see an incoming fraction 1/(s-x), with s in [LOW,HIGH]."""
    low, high = tails(w)
    incoming = 1/(LOW-high) if site % 2 else 1/(HIGH-low)
    past = apply(w[:site][::-1], incoming)
    return int(w[site]) + past + tails(w[site+1:])[0]


class Arm:
    """Keep all right-infinite continuations avoiding just the displayed words."""

    def __init__(self):
        bounds = {w:max(heights(w,i)[0] for i in range(len(w))) for w in BANS}
        assert min(bounds.values()) > HIGH
        self.states = {w[:i] for w in BANS for i in range(len(w))}
        graph = {}
        for s in self.states:
            graph[s] = {e:self.suffix(s+e) for e in DIGITS
                        if not any((s+e).endswith(w) for w in BANS)}
        while any(not adj for adj in graph.values()):
            graph = {s:{e:j for e,j in adj.items() if graph[j]}
                     for s,adj in graph.items() if adj}
        self.graph = graph
        assert "" in graph
        self.details = dict(bans=sorted(BANS), least=str(min(bounds.values())),
                            states=len(self.states), live=len(graph))

    def suffix(self, w):
        return max((v for v in self.states if w.endswith(v)), key=len)

    @cache
    def vertex(self, w):
        s = ""
        for e in w:
            if e not in self.graph[s]:
                return None
            s = self.graph[s][e]
        return s

    @cache
    def greedy(self, w, high):
        s = self.vertex(w)
        assert s is not None
        seen = {}
        while (s,len(w)%2) not in seen:
            seen[s,len(w)%2] = len(w)
            e = (min if high==(len(w)%2==0) else max)(self.graph[s])
            s = self.graph[s][e]
            w += e
        k = seen[s,len(w)%2]
        return w[:k], w[k:]

    @cache
    def reason(self, w):
        if self.vertex(w) is None:
            return "bans"
        if any(minimum(w,i) > HIGH for i,d in enumerate(w) if d in "34"):
            return "inward"
        return ""


def scan(graph, rank):
    left, right = pair(rank)
    l0, l1 = ends.bracket(left)
    r0, r1 = ends.bracket(right)
    assert LOW < l0 < l1 < r0 < r1 < HIGH

    def why(x,y,k):
        xl,xh = tails(x)
        yl,yh = tails(y)
        if k+xl+yl > r1 or k+xh+yh < l0:
            return "free"
        reason = graph.reason(x) or graph.reason(y)
        if reason:
            return reason
        for high,target in ((False,right), (True,left)):
            arms = graph.greedy(x,high), graph.greedy(y,high)
            l,h = ends.bracket(arms)
            if (high and k-3+h < l0) or (not high and k-3+l > r1):
                return "inside_graph"
            if k == 3 and any(ends.same(arms[0],p) and ends.same(arms[1],q)
                              for p,q in (target,target[::-1])):
                return "endpoint"
        return ""

    todo = [("","",k) for k in (3,4)]
    counts = Counter()
    sizes = []
    for _ in range(14):
        rest = []
        for x,y,k in todo:
            for e in DIGITS:
                for f in DIGITS:
                    if x==y and e>f:
                        continue
                    u,v = x+e, y+f
                    reason = why(u,v,k)
                    if reason:
                        counts[reason] += 1
                    else:
                        rest.append((u,v,k))
        sizes.append(len(rest))
        todo = rest
        if not rest:
            break
    expected = [(X14,Y13+e,3) for e in "12"] if rank==3 else []
    assert todo == expected
    return dict(sizes=sizes, stopped=dict(counts), residual=todo)


def prefix_check():
    graph = Arm()
    assert order.check() == json.loads((BASE/"order.json").read_text())
    return dict(graph=graph.details,
                by_rank=[scan(graph, k) for k in range(1,5)])


if __name__ == "__main__":
    print(json.dumps(prefix_check(), indent=2))
