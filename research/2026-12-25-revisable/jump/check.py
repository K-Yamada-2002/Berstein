"""Uniform entry, nonlinearity, exits, and replay of earlier bounds on dimensions."""
from collections import deque
from fractions import Fraction as F
from hashlib import sha256
import json
from pathlib import Path
import runpy
import subprocess
import sys

HERE = Path(__file__).resolve().parent
FIBER = HERE.parents[1] / '2026-12-20-fiber'
LEVELS = HERE.parents[1] / '2026-12-20-levels'
sys.path.insert(0, str(FIBER))
from projection import chart_data
from escape import transitions

HUB = 159
LEFT = ('2112132121321321', '2122111221221321')
RIGHT = ('1111121331332122', '1112212123122122')
PADS = ('21122211111112', '11122111111211')
TOOLS = runpy.run_path(str(HERE.parent / 'density' / 'check.py'))
cf, mul, det, image, nonlinear = (TOOLS[t] for t in ('cf', 'mul', 'det', 'image', 'nonlinear'))


def replay(directory, name):
    result = subprocess.check_output([sys.executable, '-BS', str(directory / (name+'.py'))])
    assert (directory / (name+'.json')).read_bytes() == result
    return json.loads(result), sha256(result).hexdigest()


def reach(graph, x, y):
    now = {HUB}
    for _ in range(len(x)+len(y)):
        side, = {l for u in now for _, _, l in graph[u]}
        if side:
            d, x = x[0], x[1:]
        else:
            d, y = y[0], y[1:]
        now = {v for u in now for v, digit, _ in graph[u] if digit == d}
        assert len(now) == 1
    assert not x and not y and now == {HUB}


def escape(graph, side, pad):
    # Other side unrestricted. Stop as soon as the chosen side emits pad.
    now = {(HUB, 0)}
    for _ in range(3*len(pad)):
        nxt = set()
        for u, k in now:
            if k == len(pad):
                return True
            for v, d, b in graph[u]:
                if b != side:
                    nxt.add((v, k))
                elif d == pad[k]:
                    nxt.add((v, k+1))
        now = nxt
    return any(k == len(pad) for u, k in now)


def check():
    f, rules, chart, g, _ = chart_data()
    st, _, _ = transitions(f, rules, chart)
    T = st[HUB][-1]
    assert tuple(T) == (1, -9, -10, -10) and det(T) == -100
    pred = {u: [] for u in g}
    for u in g:
        for v, d, b in g[u]:
            pred[v].append(u)
    dist = {HUB: 0}
    pending = deque([HUB])
    while pending:
        i = pending.popleft()
        for j in pred[i]:
            if j not in dist:
                dist[j] = dist[i]+1
                pending.append(j)
    assert len(dist) == len(g) == 875 and max(dist.values()) == 44
    J = F(5, 19), F(19, 24)
    for x, y in zip(LEFT, RIGHT):
        reach(g, x, y)
        assert mul(T, cf(x)) == mul(cf(y), T)
        for w in (x, y):
            assert det(cf(w)) == 1
            a, b = image(w, J)
            assert J[0] < a < b < J[1]
    (a, b), (c, d) = sorted(image(w, J) for w in LEFT)
    assert b < c
    value = nonlinear(*map(cf, LEFT))
    assert value
    for flag, w in zip([True, False], PADS):
        assert len(w) == 14 and set(w) == set('12') and escape(g, flag, w)

    earlier, code = replay(FIBER, 'check')
    cp, other = replay(LEVELS, 'levels')
    delta = F(earlier['fiber']['upper']['bound'])
    s = F(cp['cp35']['lower']['bound'])
    assert delta == F('0.24449384479380') and s == F('0.65070510173131')
    assert 2*s-1 == F('0.30141020346262') and 2*s-1-delta == F('0.05691635866882')
    assert F(cp['cp35']['maximum']['upper']) + F(1, 2**22) < F('4.09999')
    return dict(hub=HUB, T=T, left=LEFT, right=RIGHT, exits=PADS,
                predecessors=len(dist), max_route=max(dist.values()), nonlinear=value,
                fiber_check=code, levels_check=other,
                slice_exponent=str(2*s-1), deficit=str(2*s-1-delta))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('enable assertions')
    print(json.dumps(check(), indent=2))
