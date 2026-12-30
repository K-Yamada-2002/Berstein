"""Independent checks from the two exported witness files. No verifier imports."""
from collections import deque
from fractions import Fraction
import json
from pathlib import Path
import sys


def check(ok, *where):
    if not ok:
        raise ArithmeticError(where)


def minimum(w):
    a, b, c, d = 1, 0, 0, 1
    for x in w:
        a, b, c, d = b, a+int(x)*b, d, c+int(x)*d
    return min(Fraction(a*n+b*10000, c*n+d*10000) for n in (3660, 7321))


def outer(words, edges, t):
    # For each ban, test its possible centers afresh.
    for w in words:
        check(w and set(w) <= {"1", "2"})
        check(any(minimum(w[:i][::-1])+minimum(w[i+1:])+2 > t
                  for i in range(len(w)) if w[i] == '2'), w)
    # Build a trie with failure links. A transition to a terminal or
    # a suffix terminal is an exclusion. No minimized graph is computed.
    trie = {""}
    for w in words:
        trie.update(w[:k+1] for k in range(len(w)))
    end = set(words)
    fall = {"": ""}
    advance = {}
    for w in sorted(trie, key=len):
        if w:
            p = w[:-1]
            check(p not in end)
            fall[w] = (advance[fall[p], w[-1]] if p else "")
            if fall[w] in end:
                end.add(w)
        for d in "12":
            advance[w, d] = w+d if w+d in trie else advance[fall[w], d] if w else ""

    # Remove sinks and sources one vertex at a time.
    verts = trie - end
    rev = {w: [] for w in verts}
    fwd = {w: [] for w in verts}
    for w in verts:
        for d in "12":
            p = advance[w, d]
            if p in verts:
                rev[p].append(w)
                fwd[w].append(p)
    q = deque(w for w in verts if not fwd[w] or not rev[w])
    while q:
        w = q.popleft()
        if w not in verts:
            continue
        verts.remove(w)
        for ins, outs in (rev, fwd), (fwd, rev):
            for v in ins[w]:
                outs[v].remove(w)
                if not outs[v]:
                    q.append(v)
    # Explicitly construct a label-preserving map of the entire remainder.
    seen = {min(verts): 0}
    q.append(min(verts))
    while q:
        w = q.popleft()
        for j, d in zip(edges[seen[w]], "12"):
            z = advance[w, d]
            if z not in verts:
                continue
            check(j >= 0)
            if z not in seen:
                seen[z] = j
                q.append(z)
            check(j == seen[z])
    check(verts == set(seen) and len(set(seen.values())) == len(edges))
    return {"mapped": len(verts)}


def inner(edges, t):
    # Extremal finite words by alternating lexicographic order on paths.
    backward = [[] for _ in edges]
    forward = [[] for _ in edges]
    for i, row in enumerate(edges):
        for d, j in enumerate(row, 1):
            if j >= 0:
                backward[j].append((d, i))
                forward[i].append((d, j))

    def highs(graph):
        a = [0]*len(edges)
        for k in range(88):
            a = [max((((d-1) ^ (k % 2)) << k)+a[j] for d, j in row) for row in graph]
        # Most significant bit prefers 1 at odd positions, 2 at even.
        # Append 1 as a real tail after the even number of digits.
        table = {}
        for key in set(a):
            u, v = 1, 1
            x = key
            check(0 <= x < 2**88)
            for k in range(88):
                u, v = v, (1+((x & 1) ^ (k % 2)))*v+u
                x >>= 1
            table[key] = Fraction(u, v)
        return [table[k] for k in a]

    left = highs(backward)
    right = highs(forward)
    high = max(2+left[i]+right[j] for i, (_, j) in enumerate(edges) if j >= 0)
    check(3 < t and high < t)
    return {"upper": str(high)}


def matrix(h, m, n, scale):
    # g_0 = 2/(h-z), (h-z)g_{k+1} = (h-4-z)g_k.
    rows = []
    prior = [0]*(n+1)
    for k in range(m+1):
        row = []
        for j in range(n+1):
            rhs = (2*scale if j == 0 and k == 0 else 0)
            rhs += (h-4)*prior[j]
            if j:
                rhs += row[-1]-prior[j-1]
            check(rhs % h == 0)
            row.append(rhs//h)
        rows.append(row)
        prior = row
    return rows


def taylor(edges, f, sign):
    m, n = 29, 84
    scale = 15**(n+m+1)
    mats = [matrix(h, m, n, scale) for h in (3, 5)]
    minimum_slack = None
    for idx, pair in enumerate(edges):
        v = f[idx]
        check(v[0] << m > sum(abs(v[j]) << (m-j) for j in range(1, m+1)))
        coeff = [-scale*z for z in v]+[0]*(n-m)
        tail = 0
        for rows, to in zip(mats, pair):
            if to == -1:
                continue
            for k, (a, row) in enumerate(zip(f[to], rows)):
                tail += abs(a) << k
                for j, b in enumerate(row):
                    coeff[j] += a*b
        slack = sign*(coeff[0] << n) - sum(abs(coeff[j]) << (n-j) for j in range(1, n+1))
        # On |z|=3/2, |g_k| <= 2*2^k. For |z|<=1/2
        # the omitted tail is bounded by sum(|a_k|*2^k)/3^n.
        slack = slack * 3**n - (tail*scale << n)
        check(slack > 0, idx, slack)
        minimum_slack = slack if minimum_slack is None else min(slack, minimum_slack)
    return minimum_slack


def main(path):
    result = {}
    for i, fn in enumerate(("outer", "inner")):
        words, g, v = json.loads((Path(path)/(fn+".witness")).read_bytes())
        check(len(v) == len(g) > 0)
        for row, coeff in zip(g, v):
            check(len(row) == 2 and all(type(x) is int and -1 <= x < len(g) for x in row))
            check(len(coeff) == 30 and all(type(a) is int for a in coeff))
        t = Fraction(3334384607852650644304+i, 10**21)
        out = inner(g, t) if i else outer(words, g, t)
        out["states"] = len(g)
        out["taylor_slack"] = taylor(g, v, 2*i-1)
        result[fn] = out
        print(fn, "checked", file=sys.stderr, flush=True)
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main(sys.argv[1])
