"""Independent finite-window bounds. No imported transition or endpoint tables."""
from fractions import Fraction as F
import json
from pathlib import Path


def check(bans):
    assert max(map(len, bans)) <= 60
    assert all('3' in w and w[::-1] in bans for w in bans)
    states = prefixes = {w[:k] for w in bans for k in range(len(w))}
    def step(w, d):
        q = w + str(d)
        if any(q.endswith(v) for v in bans):
            return None
        return max((v for v in prefixes if q.endswith(v)), key=len)
    E = {(w, d, step(w,d)) for w in states for d in (1, 2, 3)}
    while True:
        E = {(a,d,b) for a,d,b in E if a in states and b in states}
        S = {a for a,_,_ in E} & {b for _,_,b in E}
        if states == S:
            break
        states = S
    def follow(w, u):
        for d in u:
            w = step(w, d)
            assert w in S
        return w
    o = next(w for w in S if step(w, 2) == w)
    assert any(step(w,1) == w for w in S)
    assert {follow(o, '2'*70)} == {o}
    def test(edges):
        dist = {o: 0}
        for n in range(1, len(S)+1):
            dist.update({b:n for a,d,b in edges if a in dist and b not in dist})
        assert set(dist) == S
        lo,hi = {s:F(0) for s in S},{s:F(1) for s in S}
        for _ in range(32):
            lo,hi = ({s:min(1/(d+hi[b]) for a,d,b in edges if a==s) for s in S},
                     {s:max(1/(d+lo[b]) for a,d,b in edges if a==s) for s in S})
        return max(dist.values()),hi
    m, right = test(E)
    n, left = test({(b,d,a) for a,d,b in E})
    H = max(left[a]+d+right[b] for a,d,b in E)
    assert H+F(1,2**22) < F('4.09999')
    p, q = '12221'*12, '22112'*12
    i, j = follow(o,'12'+p), follow(o,'21'+q)
    assert follow(i, p[:10]) == follow(i,'1221122'*2+p) == i
    assert follow(j, q[:10]) == follow(j,'2212211'*2+q) == j
    return dict(bans=len(bans), memory=max(map(len,bans)), states=len(S), edges=len(E),
                origin=o, to_origin=n, from_origin=m, bases=[i,j], H32=str(H))


def run():
    path = Path(__file__).resolve().parents[2] / '2026-12-20-width' / 'maxima.json'
    cp = json.loads(path.read_text())['cp35']['bans']
    x = '121321 123121 131 21322 21323 22312 2313 3132 32312'.split()
    return dict(cp35=check(cp), x=check(x))


if __name__ == '__main__':
    print(json.dumps(run(), indent=2))
