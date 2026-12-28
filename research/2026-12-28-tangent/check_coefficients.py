#!/usr/bin/env python3
"""Exact tests of the scaled identities on both parities at each state."""
from collections import deque
from contextlib import redirect_stdout
from fractions import Fraction as F
from pathlib import Path
import io
import json
import runpy
import sys

root = Path(__file__).resolve().parents[2]
sys.argv = ["check", str(root / "research/2026-11-24-near-4p1/necessary-complete.json")]
with redirect_stdout(io.StringIO()):
    sync = runpy.run_path(str(root / "theory/verified/check-synchronous-fiber.py"))
chart = sync["data"]
adj, rules = sync["transition"], sync["rules"]
assert len(adj) == 956
matrix, act = chart["matrix"], chart["act"]
mult, inv = chart["mult"], chart["inv"]
entries = []
for state, u, v in chart["ok"]:
    for right, j in sync["noleft"](state):
        for look in sorted(sync["words"](j, 3)):
            entries.append(((j, look), u, v + right))
assert len({(u, v, state[1]) for state, u, v in entries}) == len(entries)

seen = {}
queue = deque(entries)
while queue:
    i, u, v = queue.popleft()
    key = (i, len(u) % 2)
    if key in seen:
        continue
    seen[key] = (u, v)
    w, j = rules[i]
    for nxt in adj[i]:
        assert nxt[0] == j
        queue.append((nxt, u + i[1][0], v + w))
assert len(seen) == 2 * len(adj)

count = 0
signs = set()
for (state, parity), (u, v) in seen.items():
    assert sync["follow"](sync["graph"], 0, u, v) == state[0]
    U, V = matrix(u), matrix(v)
    a, b, c, d = inv(chart["V"][state[0]][2])
    p, zeta = F(U[2], U[3]), F(V[2], V[3])
    assert p == F(matrix(u[:-1])[3], U[3])
    t1 = mult(U, (a, b, c, d))
    t2 = mult((-10, 11, 0, 10), V)
    sign = 1 if t1 == t2 else -1
    signs.add(sign)
    assert t1 == tuple(sign*i for i in t2)
    assert F(1, 12) <= F(V[3], U[3]) <= 12
    for x, z in ((F(0), F(0)), (F(1), F(1)), (F(1, 4), F(2, 3))):
        den = (1+p*x)*(p*(a*z+b)+c*z+d)
        assert abs(den)/10 == (1+p*x)*F(V[3], U[3])*(1+zeta*z)
        psi = (x*(c*z+d)-a*z-b)/den
        assert (-1)**parity * psi / U[3]**2 == act(U, x)+act(V, z)-F(11, 10)
        count += 1

print(json.dumps({
    "accepted": len(chart["ok"]),
    "decorated_entries": len(entries),
    "state_parities": len(seen),
    "coefficient_pairs": count,
    "projective_signs": sorted(signs),
    "max_left_length": max(len(u) for u, v in seen.values()),
    "max_right_length": max(len(v) for u, v in seen.values())
}, indent=2))
