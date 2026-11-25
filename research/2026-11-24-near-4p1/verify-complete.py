"""Exact finite characterization of centered 4.1 witnesses.

Run from this directory with Python 3. No exported adjacency is trusted.
"""
import importlib.util
import json
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
import sys

spec = importlib.util.spec_from_file_location("fiber", "verify-fiber.py")
fiber = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fiber)

def local_check(E):
    J = fiber.J
    cap = F(41,10)
    rad = 7

    @lru_cache(None)
    def image(w):
        return sorted(fiber.app(fiber.Mat(w), x) for x in J)

    def H(w, side):
        k = len(w)//2
        assert w[k] == "3"
        return 3 + image(w[:k][::-1])[side] + image(w[k+1:])[side]

    worst = F(0)
    # Derive projected length-15 factors with centered 3. Start at every
    # live vertex and allow arbitrary output on the other stream.
    for isleft in (0,1):
        @lru_cache(None)
        def after(i):
            seen = {i}
            stack = [i]
            while stack:
                u = stack.pop()
                for v,_,s in E[u]:
                    if s != isleft and v not in seen:
                        seen.add(v)
                        stack.append(v)
            return frozenset(seen)

        @lru_cache(None)
        def extend(S):
            out = defaultdict(set)
            for i in S:
                for j,d,s in E[i]:
                    if s == isleft:
                        out[d].update(after(j))
            return {d:frozenset(A) for d,A in out.items()}

        prefixes = {"":frozenset(E)}
        for i in range(2*rad+1):
            prefixes = {w+d:X for w,S in prefixes.items()
                        for d,X in extend(S).items() if i!=rad or d=="3"}
        worst = max(worst, max(H(w,1) for w in prefixes))
        assert len(prefixes) == 1605
    assert worst < F(4099131,10**6)

    # Exact compiled paths are fair by the denominator lemma. Stop each
    # path only after both arms emit at least 14 digits; no live path is
    # omitted. Bound the noncentral 3s at distances 1 through 7 inclusive.
    pending = [(0,"","")]
    seeds = set()
    while pending:
        i,u,v = pending.pop()
        if min(len(u),len(v))>=2*rad:
            seeds.add((i,u,v))
            continue
        for j,d,s in E[i]:
            pending.append((j,u+d if s else u,v if s else v+d))
        assert len(pending)+len(seeds)<10000
    accepted = set()
    rejected = 0
    for i,u,v in seeds:
        w = u[:2*rad][::-1] + "3" + v[:2*rad]
        A = [w[c-rad:c+rad+1] for c in range(rad,3*rad+1)
            if c!=2*rad and w[c]=="3"]
        if any(H(a,0)>cap for a in A):
            rejected += 1
        else:
            assert all(H(a,1)<F(4099131,10**6) for a in A), "unclassified seam"
            accepted.add((i,u,v))
    assert len(accepted)==202 and rejected==4 and len(seeds)==206
    print(json.dumps(dict(bulk_windows_per_side=1605, bulk_upper=float(worst),
          accepted=len(accepted),rejected=rejected,unknown=0)))
    chosen = {i for i,_,_ in accepted}
    R = set(chosen)
    stack = list(R)
    while stack:
        for j,_,_ in E[stack.pop()]:
            if j not in R:
                R.add(j)
                stack.append(j)
    assert len(R)==875 and len(chosen)==127
    return {i:E[i] for i in R}

if __name__ == "__main__":
    rules = json.load(open("necessary-complete.json"))
    assert len(rules)==39 and set(rules)=={w[::-1] for w in rules}
    E = fiber.chart(rules)
    G = local_check(E)
    if sys.argv[1:]!=["--classification-only"]:
        assert not sys.argv[1:]
        assert fiber.pressure(G,'lower',117,500,24,32)
        assert fiber.pressure(G,'upper',1,4,24,32)
