"""No minimization. Follow the longest suffix that is a proper prefix."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STATES = ("cp35","nine","low")


def words(name):
    if name=="cp35":
        path = ROOT/"2026-12-20-width/maxima.json"
        return tuple(json.loads(path.read_bytes())[name]["bans"])
    if name=="nine":
        path = ROOT/"2026-12-29-returns/reversals.json"
        return tuple(json.loads(path.read_bytes())["graphs"][name]["bans"])
    assert name=="low"
    return ("131","2132","2312","2313","3132")


class Tails:
    def __init__(self,name):
        bans = words(name)
        assert all(w and set(w)<=set("123") for w in bans)
        pref = {w[:k] for w in bans for k in range(len(w))}

        def step(w):
            if w.endswith(bans):
                return None
            return max((s for s in pref if w.endswith(s)),key=len)

        idx = sorted(pref)
        edges = {x:tuple(step(x+d) for d in "123") for x in idx}
        while True:
            keep = [x for x in idx if any(y in idx for y in edges[x])]
            if len(keep)==len(idx):
                break
            idx = keep
        self.n = len(idx)
        self.start = idx.index("3")
        self.edges = tuple(tuple(idx.index(y) if y in idx else -1 for y in edges[x])
                           for x in idx)
        self.memory = max(map(len,bans))


def turn(c,i,h):
    digits = [d for d,j in enumerate(c.edges[i],1) if j>=0]
    d = min(digits) if h else max(digits)
    return d,(c.edges[i][d-1],1-h)
