"""Finite heuristic choices of symmetric bans. No spectral inclusion is tested here."""
from functools import lru_cache
from heapq import heappop, heappush
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from chart import Chart, Language, UNIT, digits
sys.path.pop(0)


@lru_cache(None)
def interval(w):
    a, b, c, d = 1, 0, 0, 1
    for i in map(int, w):
        a, b, c, d = b, a+i*b, d, c+i*d
    return sorted(((a+b*4)/(c+d*4), (a*4+b*5)/(c*4+d*5)))


def large_window(bans):
    queue = [(-4.6, "", "")]
    while queue:
        z, left, right = heappop(queue)
        if len(left) + len(right) >= 42:
            return -z, left, right
        for i in "123":
            a, b = (left+i, right) if len(left)<=len(right) else (left, right+i)
            if not any(s in a[::-1]+"3"+b for s in bans):
                heappush(queue, (-3-interval(a)[1]-interval(b)[1], a, b))
    raise ValueError("no window")


def reduce_bans(words):
    words = set(words)
    while True:
        words = {w for w in words if not any(y in w for y in words if w != y)}
        lg = Language([1, 2, 3], [digits(w) for w in sorted(words)])
        missing = {w[:i] for w in words for i in range(1, len(w))
                   if lg.scan(digits(w[:i])) is None}
        if not missing:
            return sorted(words), lg
        words |= missing | {w[::-1] for w in missing}


def choose(target, length):
    words, lg = reduce_bans(["1313", "3131", "21312"])
    for _ in range(100):
        high, u, v = large_window(words)
        if high <= target+1e-13:
            return high, words

        @lru_cache(None)
        def ext(w):
            return [float(lg.endpoint_outer(digits(w), m)[int(not m)]) for m in (True,False)]

        candidates = []
        for j in range(1, length-1):
            for k in range(1, length-j):
                a, b = u[:j], v[:k]
                w = a[::-1]+"3"+b
                x, X = ext(a)
                y, Y = ext(b)
                if x+y+3 > target+1e-12:
                    key = (0, len(w), abs(j-k), -x-y)
                elif len(w) == length:
                    key = (1, (target-3-x-y)/max(X+Y-x-y, 1e-15), abs(j-k))
                else:
                    continue
                candidates.append((key, w))
        _, w = min(candidates)
        words, lg = reduce_bans(words+[w, w[::-1]])
    return None


def estimates(words):
    c = Chart(tuple(words), 1, 1, "1", split=("11", "12", "21", "111"))
    ends = [((l+L)/(2*UNIT), (h+H)/(2*UNIT)) for l, L, h, H in c.ends]

    def ratio(i, t, digit):
        a, b = ends[i]
        u, v = ends[t]
        x, y = 1/(digit+v), 1/(digit+u)
        w = sum(c.shapes[i])/(2*UNIT)
        return ((y-x)/(b-a))*(1+w*a)*(1+w*b)/(1+w*x)/(1+w*y)

    edges = [[(t, ratio(i,t,d)) for d,t in enumerate(row,1) if t>=0]
             for i,row in enumerate(c.edges)]

    def growth(p):
        powers = [[(t, v**p) for t,v in row] for row in edges]
        a = [1]*c.n
        for _ in range(44):
            b = a
            a = [sum(a[t]*v for t,v in row) for row in powers]
        return sum(a)/sum(b)

    lo, hi = 0, 1
    for _ in range(23):
        m = (lo+hi)/2
        if growth(m)>1:
            lo = m
        else:
            hi = m
    return c.n, round(m,7), round(growth(0),6), round(growth(.5),5), round(growth(.5)**8,4)


def main():
    seen = set()
    for target in (4.3153, 4.313, 4.311, 4.31, 4.307, 4.305, 4.301, 4.300,
                   4.29, 4.28, 4.245, 4.207, 4.17, 4.09999):
        for length in (8, 9, 10):
            result = choose(target, length)
            if result is None:
                print("over limit")
                continue
            high, words = result
            if tuple(words) in seen:
                continue
            seen.add(tuple(words))
            print(target, length, round(high,10), *(w for w in words if w<=w[::-1]))
            print("cp"+str(len(seen)), *estimates(words))


if __name__ == "__main__":
    main()
