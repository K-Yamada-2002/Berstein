"""Two endpoints for the determinant-100 problem at 43/10. Pair order Y, X."""
from collections import Counter
import json
from common import (A43, B43, CAP, F, RULES, chart, check_core, equal,
                    g, interval, prior, report, same)

P = ("3111111121231131213211211213", "12231222112112213311122113")
T = ("31111111311213112112313311211132111231", "122312111232111223311312121331133")
R = ("2131132121111111331211211231", "12211211222132213112211133")
MP, MR = (6, -8, -5, -10), (10, -4, -5, 12)
W = "113112131121123"
Q = F(43, 10)
A_LO, A_HI = interval(A43)
B_LO, B_HI = interval(B43)
assert F("4.29993") < A_LO < A_HI < Q < B_LO < B_HI < CAP


def seed(t):
    """One marked prefix, supporting every paired future from its terminal vertex."""
    u, v = "12111111112221", "11213211321"
    m = g.norm(g.mul(g.inv(g.matrix(v)), g.mul((-10,13,0,10), g.matrix(u))))
    i = t.ids["2221", "321", m]
    assert i in t.main
    for s, w in enumerate((v, u)):
        nodes = {i}
        for k in w[::-1]:
            nodes = {j for d,j in g.expand(t.bwd,nodes,s) if d == k}
            assert nodes
        assert A_HI+F(1, g.matrix(w)[3]**2) < Q
    full = u[::-1]+"3"+v
    peak = max(g.window(full, j)[1] for j, d in enumerate(full) if d == "3" and j != len(u))
    assert peak < F("4.11")
    return dict(prefix=[v,u], matrix=m, vertex=i, upper=str(peak))


def lower(t):
    assert t.rules == RULES and len(t.parts) == 1 and len(t.fwd) == 4794
    count, hit = 0, []
    for i, row in t.fwd.items():
        for k, s, j in row:
            if k != "3":
                continue
            count += 1
            z = t.best(True,i,s,False), t.best(False,j,s,False)
            if interval(z)[1] < F("4.2999"):
                continue
            assert same(z, A43)
            hit.append((i,s,j))
    assert count == 1627 and Counter(s for i,s,j in hit) == {0:2, 1:2}
    return dict(t.stats, threes=count, hits=sorted(hit), seed=seed(t), endpoint=report(A43))


def loop(t, key, w):
    i = start = t.ids[key]
    assert i in t.main
    pos = [0,0]
    for _ in range(sum(map(len,w))):
        s = t.fwd[i][0][1]
        i, = (j for k,h,j in t.fwd[i] if s == h and w[s][pos[s]] == k)
        pos[s] += 1
    assert i == start and pos == list(map(len,w))
    return start


def crossing(t):
    for u, v, (y,x) in ((MP,MP,P), (MP,MR,T), (MR,MR,R)):
        assert g.norm(g.mul(u,g.matrix(x))) == g.norm(g.mul(g.matrix(y),v))
    roots = [loop(t, ("22113","11211213",MP), P), loop(t, ("33","1231",MR), R)]
    assert len(P[0]) == len(R[0]) == 28 and len(P[1]) == len(R[1]) == 26
    for w in P+R:
        a,b,c,d = g.matrix(w)
        assert a+d == 182886098 and a*d-b*c == 1
    for s, (p,v,r) in enumerate(zip(P,T,R)):
        z = p*4+v+r*4
        l = 4*len(p)
        hits = [(i-l,w) for i in range(len(z)) for w in RULES if z.startswith(w,i)]
        assert hits == ([(6,W)] if s == 0 else [])
        # Check every 3 from one period before to one period after T.
        for j in range(l-len(p), l+len(v)+len(r)):
            if z[j] != "3":
                continue
            a = (z[:j][::-1], p[::-1])
            b = (z[j+1:], r)
            if s == 0 and j-l == 13:
                assert all(equal(x,y) for x,y in zip((a,b),B43))
            else:
                assert interval((a,b))[1] < F("4.2996")
        # Farther away a radius-16 window is periodic.
        for word in (p,r):
            for j in range(len(word),2*len(word)):
                if (word*3)[j] == "3":
                    assert g.window((word*3)[j-16:j+17],16)[1] < F("4.2996")
    return dict(roots=roots, P=P, T=T, R=R, matrices=[MP,MR])


def identify(t, l, block, s, w):
    """Identify the positions, including the matrix relating the *other* stream."""
    assert w in (W, W[::-1]) and block[s] == w
    rev = w != W
    J = (0,-1,1,0)
    U, M = (tuple(z[::-1] for z in T), g.mul(J, g.mul(MR,J))) if rev else (T,MP)
    if s:
        U, M = U[::-1], g.inv(M)
    i, j = (x.index(y) for x,y in zip(U,block))
    assert all(x.count(y) == 1 for x,y in zip(U,block))
    mat = g.norm(g.mul(g.inv(g.matrix(U[0][:i])), g.mul(M, g.matrix(U[1][:j]))))
    assert mat == t.vertices[l][2]
    return [i,j]


def upper(t):
    assert len(t.rules) == 57 and len(t.fwd) == 3383 and len(t.parts) == 1
    counts, active = Counter(), []
    for w in sorted(RULES-t.rules):
        counts[w] = 0
        for l, u, r in prior.paths(t,w):
            counts[w] += 1
            if max(prior.forced(t,l,u,r)) > CAP:
                continue
            s, = (h for h in range(2) if u[h] == w)
            assert g.peak(w)[1] == 7
            a = t.tail(True,l,s,True,w[:7][::-1])
            b = t.tail(False,r,s,True,w[8:])
            assert all(equal(x,y) for x,y in zip((a,b), B43 if w == W else B43[::-1]))
            active.append([w,l,u,r,s,identify(t,l,u,s,w)])
    assert sum(counts.values()) == 34
    assert sorted((w,s) for w,l,u,r,s,_ in active) == sorted(
        (w,s) for w in (W,W[::-1]) for s in (0,1))
    return dict(t.stats, cases=dict(counts), critical=active, endpoint=report(B43))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    small, large, marked = chart(Q), chart(Q,cap=CAP), chart(Q,marked=True)
    check_core(small,marked)
    result = dict(lower=lower(small), upper=upper(large), crossing=crossing(small),
                  marked=marked.stats, product=prior.recover(small,large,limit=42000))
    print(json.dumps(result, indent=2, sort_keys=True))
