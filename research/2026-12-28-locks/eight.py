"""Sharp uniform position of a first change from an exact 41/10 arm."""
import contextlib
from functools import lru_cache
import io
import json
from pathlib import Path
import runpy
import sys

from cycles import D, hull, improve
from sharp import height

ROOT = Path(__file__).resolve().parents[2]
VERIFIED = ROOT / "theory/verified"
OLD = (4099131*D+999999)//1000000
NEW = 409999*D//100000
K = 9


def recover():
    entry = VERIFIED / "check-full-fiber.py"
    bans = ROOT / "research/2026-11-24-near-4p1/necessary-complete.json"
    old = sys.argv
    try:
        with contextlib.redirect_stdout(io.StringIO()) as output:
            sys.argv = [str(entry),str(bans)]
            values = runpy.run_path(str(entry))
    finally:
        sys.argv = old
    receipt = (VERIFIED / "full-fiber-independent.json").read_text()
    assert json.loads(output.getvalue()) == json.loads(receipt)
    return values


@lru_cache(None)
def can_switch(w, d, t, center=-1):
    assert len(w) == K
    lo, hi = hull(w)
    if OLD + hi-lo >= NEW:
        return False
    for e in improve(d,t):
        for u in (e+"3",e+"133"):
            # No restrictions on the ternary exterior.
            if any(a=="3" and
                   3*D + hull((w+u[:j])[::-1])[1] + hull(u[j+1:])[1] >= NEW
                   for j,a in enumerate(u)):
                continue
            for j,a in enumerate(w):
                if j==center or a != "3" or (K-j+t)%2:
                    continue
                v = w[j+1:]
                new = hull(v+u)[1]
                if min(3*D + hull(w[:j][::-1])[1] + new,
                       OLD + new - hull(v+d)[0]) >= NEW:
                    break
            else:
                return True
    return False


def start(seeds):
    assert len(seeds) == 202
    for _, a, b in seeds:
        for x,y in [(a,b),(b,a)]:
            for n in range(1,K+1):
                for sign in (0,1):
                    z = y[::-1]+"3"+x
                    r = len(y)
                    stop = n+8-(1-(n+sign)%2)
                    assert any(can_switch(z[r+j-K:r+j],x[j-1],(j+sign)%2,K-j)
                               for j in range(n,min(stop,15)))


def bulk(G, step, side):
    words = {"":frozenset(G)}
    for _ in range(K):
        words = {w+d:v for w,u in words.items() for d in "123"
                 if (v:=step(G,side,u,d))}
    assert len(words)==1185
    for t in (0,1):
        rows = words
        counts = []
        for n in range(7+t):
            rows = {w+d:v for w,u in rows.items() for d in "123"
                    if (v:=step(G,side,u,d)) and not can_switch(w[-K:],d,(t+n)%2)}
            counts.append(len(rows))
        print("stream", int(side), "parity", t, "survivors", *counts)
        assert not rows


def sharp(core):
    # The same word is reachable starting at either parity, arbitrarily far out.
    visit = [(0,0)]
    seen = set(visit)
    for i,t in visit:
        for j in core[i]:
            if j>=0 and (j,1-t) not in seen:
                seen.add((j,1-t))
                visit.append((j,1-t))
    assert len(seen)==288
    w = "1111112321321132"
    state = 82
    for d in w:
        state = core[state][int(d)-1]
        assert state>=0
    assert state==16
    total = 0
    for j in range(K,len(w)):
        for e in improve(w[j],j%2):
            z = w[:j]+e
            assert any(v=="3" and 500*height(z,i,0)>2053 for i,v in enumerate(z))
            total += 1
    print("blocked changes across final seven",total)


def main():
    data = recover()
    start(data["ok"])
    for side in (True,False):
        bulk(data["G"], data["nextword"], side)
    sharp(data["core_rows"])


if __name__=="__main__":
    main()
