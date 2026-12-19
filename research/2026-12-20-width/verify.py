"""Regenerate exact inputs, check a fixed bitmap, its bindings and all guards."""
from __future__ import annotations

import argparse
from bisect import bisect_right
from fractions import Fraction as F
from hashlib import sha256
from math import isqrt
import json
import lzma
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

from chart import Chart, UNIT, cf_matrix, cf_outer, digits, ratio_cuts

HERE = Path(__file__).resolve().parent
GUARD = HERE.parent / "2026-12-04-finite-guard"
PY = sys.executable, "-B", "-S"


def run(*args, status=0):
    p = subprocess.run([str(s) for s in args], stdout=subprocess.PIPE, text=True)
    if p.returncode != status:
        raise RuntimeError((args, p.returncode, p.stdout[:500]))
    return p.stdout


def inward(x, up, digits=24):
    q = 10**digits
    n = -int((-x*q)//1) if up else int((x*q)//1)
    return f"{n//q}.{n%q:0{digits}d}"


class Binding:
    """Bind literal CF prefixes to a run, independently of the C++ reader."""

    def __init__(self, c, rows, slots=1):
        self.chart = c
        self.rows = rows
        assert type(slots) is int and 1 <= slots <= 32
        self.slots = slots
        self.cuts = ratio_cuts(c.width, slots, c.scale)
        assert len(rows) == c.n**2 * 2 * c.width

    def side(self, w):
        c = self.chart
        key = c.key(digits(w))
        assert key in c.index
        i = c.index[key]
        _, _, d, r = cf_matrix(digits(w))
        lo, hi = c.shapes[i]
        assert lo*d <= r*UNIT <= hi*d
        a, b = (c.lg.endpoint_outer(digits(w), low) for low in (True, False))
        width = b[0]-a[1], b[1]-a[0]
        assert 0 < width[0] <= width[1]
        return i, len(w) % 2, a, b, width

    def cell(self, i, p, j, q, lo, hi):
        t = bisect_right(self.cuts, UNIT*lo) - 1
        if lo == hi == 1:
            t -= 1  # right endpoint of the last closed bin
        assert 0 <= t < self.chart.width*self.slots and lo <= hi
        k,offset = divmod(t,self.slots)
        idx = (2*(i*self.chart.n + j)+(p ^ q))*self.chart.width + k
        row = list(map(int, self.rows[idx].split()))
        if self.slots==1:
            assert hi <= F(self.cuts[k+1], UNIT)
            return idx,k-self.chart.width,list(zip(row[::2],row[1::2]))
        first = pos = 0
        while first < self.slots:
            end,count = row[pos:pos+2]
            assert first < end <= self.slots and 0 <= count <= self.chart.grid
            pos += 2
            data = row[pos:pos+2*count]
            assert len(data)==2*count
            if first <= offset < end:
                assert hi <= F(self.cuts[k*self.slots+end], UNIT)
                return idx,[k-self.chart.width,first,end],list(zip(data[::2],data[1::2]))
            pos += 2*count
            first = end
        raise AssertionError("missing ratio subrow")

    def bands(self, w, v):
        c = self.chart
        x, y = self.side(w), self.side(v)
        if x[4][0] < y[4][0]:
            x, y = y, x
        i, p, m, M, u = x
        j, q, a, A, t = y
        lo,hi = (F(1),F(1)) if w == v else (t[0]/u[1],t[1]/u[0])
        idx, k, runs = self.cell(i,p,j,q,lo,hi)
        for left, right in runs:
            l, h = (c.grid-right,c.grid-left) if p else (left,right)
            low = 3 + ((c.grid-l)*(m[1]+a[1]) + l*(M[1]+A[1])) / c.grid
            high = 3 + ((c.grid-h)*(m[0]+a[0]) + h*(M[0]+A[0])) / c.grid
            assert low < high
            yield low, high, dict(pair=[w,v], cell=idx, bin=k, run=[left,right],
                                  guaranteed=[inward(low,True,31), inward(high,False,31)])

    def chain(self, pairs, start, end):
        assert start < end
        front = start
        result = []
        for pair in pairs:
            candidates = [(h, data) for l,h,data in self.bands(*pair) if l<=front<h]
            assert candidates, (pair, front)
            front, record = max(candidates, key=lambda t: t[0])
            result.append(record)
        assert front >= end
        return result


def periods(cfg):
    value = cfg["period"]
    if isinstance(value,str):
        value = [value,value]
    assert isinstance(value,list) and len(value)==2
    assert all(w and len(w)%2==0 and set(w)<=set("123") for w in value)
    return value


def background(cfg):
    """Check (a + sum b_i sqrt(s_i))/d for both eventually periodic arms."""
    a,*terms,d = cfg["algebraic"]
    assert d > 0 and len(terms) in (2,4)
    assert all(type(n) is int for n in cfg["algebraic"])
    fields = {s:F(b,d) for b,s in zip(terms[::2],terms[1::2])}
    assert 2*len(fields) == len(terms)
    assert all(s>1 and isqrt(s)**2<s and b for s,b in fields.items())
    rational = F(3)
    coefficients = dict.fromkeys(fields,F(0))
    for w,period in zip(cfg["stems"],periods(cfg)):
        p,u,q,v = cf_matrix(digits(period))
        # v*x*x + (q-u)*x - p = 0 has just one positive zero.
        disc = (q-u)**2 + 4*v*p
        (s,k), = [(s,isqrt(disc//s)) for s in fields if isqrt(disc//s)**2*s == disc]
        assert v and k>0
        h,j,m,n = cf_matrix(digits(w))
        x,y = 2*v*h + j*(u-q),j*k
        z,t = 2*v*m + n*(u-q),n*k
        norm = z*z-s*t*t
        rational += F(x*z-s*y*t,norm)
        coefficients[s] += F(y*z-x*t,norm)
    assert rational == F(a,d) and coefficients == fields
    return cfg["algebraic"]


def periodic(c, cfg):
    """Bracket the sharp background and check the continuing greedy choices."""
    cycles = periods(cfg)
    m = max(map(len, c.bans))-1
    r = cfg["radius"]
    assert r >= m
    stems = cfg["stems"]
    assert len(stems) == 2
    samples = [w+cycle*80 for w,cycle in zip(stems,cycles)]
    assert all(len(w)+len(p)+m+r < len(t) for w,t,p in zip(stems,samples,cycles))
    assert c.lg.scan(digits(samples[0][::-1]+"3"+samples[1])) is not None
    # From the retained radius, match through a full eventual cycle and
    # repeated state. The first mismatch in a finite inward arm is bounded
    # using raw legality even if that finite string has no infinite sequel.
    for w,t,period in zip(stems,samples,cycles):
        j = max(r,len(w)+m)
        for k in range(r, j+len(period)):
            available = [d for d in "123" if not any((t[:k]+d).endswith(b) for b in c.bans)]
            assert t[k] == (min(available) if k%2 == 0 else max(available))
        assert t[j-m:j] == t[j+len(period)-m:j+len(period)]
    ends = [cf_outer(digits(t)) for t in samples]
    h = F(cfg["lower"])
    assert h-F(1,10**18) < 3+sum(a for a,b in ends) <= 3+sum(b for a,b in ends) < h
    return samples


def guards(c, cfg, roots):
    samples = periodic(c, cfg)
    bans = ",".join(c.bans)
    assert {b[::-1] for b in c.bans} == set(c.bans)
    r = cfg["radius"]
    h = F(cfg["lower"])
    # An additional full finite check has a little extra slack, suitable
    # for the independent 60-bit arithmetic. The sharper claim uses greedy tails.
    safe = h + F(1,10**12)
    report = []
    for words in roots:
        for w in words:
            assert len(w) <= r and all(w[::-1] not in u for u in samples)
        pair = "/".join(words)
        args = str(safe), cfg["guard_radius"], pair, bans
        py = json.loads(run(*PY, GUARD/"finite-guard.py", *args))
        js = json.loads(run("node", GUARD/"check-directed.mjs", *args))
        for ans in (py, js):
            assert ans["passed"] and ans["root"] == list(words)
            assert ans["radius"] == args[1] and F(ans["threshold"]) == safe
            assert ans["bans"] == list(c.bans)
            assert {z["position"] for z in ans["near"]} == set(range(-args[1], args[1]+1))-{0}
        pads = py["padding"]
        assert set(pads["pads"]) == {w[:k] for w in c.bans for k in range(len(w))
                                      if not any(b in w[:k] for b in c.bans)}
        assert pads["pairs"] == len(pads["pads"])**2
        assert pads["separator"] == max(map(len, c.bans))
        assert all(set(b) != {"2"} for b in c.bans)
        # This run is deliberately below the actual maximum, so ordinary
        # survivors must be present. Verify every survivor and all near tests.
        below = h-F(1,10**18)
        sharp = json.loads(run(*PY, GUARD/"finite-guard.py", below, r, pair, bans, status=1))
        assert F(sharp["threshold"]) == below and sharp["root"] == list(words)
        assert sharp["radius"] == r and sharp["bans"] == list(c.bans)
        assert {z["position"] for z in sharp["near"] if z["passed"]} == set(range(-r,r+1))-{0}
        ordinary = sharp["bulk"]
        x,y = [u[:r] for u in samples]
        assert ordinary["unresolved_count"] == len({(x,y),(y,x)})
        assert {(a,b) for a,b,*_ in ordinary["unresolved"]} == {(x,y),(y,x)}
        report.append(dict(root=pair, near=2*r, ordinary=ordinary["cases"],
                           finite_radius=args[1], visits=[py["bulk"]["cases"],js["bulk"]["visits"]],
                           joins=pads["pairs"]))
    return report


def verify(name, binary, tmp):
    cfg = json.loads((HERE/(name+".json")).read_text())
    assert name == cfg["name"]
    c = Chart(tuple(cfg["bans"]), cfg["width"], cfg["grid"], cfg["scale"],
              split=tuple(cfg.get("split", ())), memory=cfg.get("memory",2),
              group=cfg.get("group",""))
    path, fixed = tmp/"chart", tmp/"rows"
    c.write(path, cfg["ratio_parts"])
    slots = cfg.get("slots",1)
    parts = cfg["ratio_parts"]
    assert type(slots) is int and 1<=slots<=32 and parts%slots==0
    assert ratio_cuts(c.width,parts,c.scale)[::parts//slots] == ratio_cuts(c.width,slots,c.scale)
    raw = (HERE/(name+".txt.xz")).read_bytes()
    assert sha256(raw).hexdigest() == cfg["sha256"]
    text = lzma.decompress(raw)
    fixed.write_bytes(text)
    bind = Binding(c, text.splitlines(),slots)
    lo, hi = cfg["lower"],cfg["upper"]
    main = bind.chain(cfg["roots"], F(lo)-F(1,10**18), F(hi))
    roots = list(cfg["roots"])
    extra = {}
    if name == "nine":
        import ridge
        roots.append(["12211","11132"])
        extra = ridge.verify(bind)
    if name == "iris":
        import fine
        extra = {"physical": fine.witness(bind)}
    rivals = guards(c, cfg, roots)
    closure = json.loads(run(binary,path,fixed,cfg["shape_parts"],cfg["depth"],slots))
    assert closure["failures"] == 0 and closure["atoms"] > 0
    return dict(lower=lo,upper=hi,algebraic=background(cfg),bans=list(c.bans),states=c.n,
                chart_sha256=sha256(path.read_bytes()).hexdigest(),
                rows_sha256=sha256(text).hexdigest(), closure=closure,
                entries=main,guards=rivals,**extra)


def main():
    if not __debug__:
        raise SystemExit("Enable Python assertions")
    p = argparse.ArgumentParser()
    p.add_argument("names", nargs="*", default=["nine", "short", "trim", "five", "spur", "mix", "hazel"])
    args = p.parse_args()
    with TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        binary = tmp/"check"
        run(os.environ.get("CXX","c++"),"-O3","-std=c++17",HERE/"verify.cpp","-o",binary)
        results = {n:verify(n,binary,tmp) for n in args.names}
        print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
