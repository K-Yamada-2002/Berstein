"""Rebuild the graph, verify moving rows and bind them to actual CF prefixes."""
from __future__ import annotations

import argparse
from functools import lru_cache
from fractions import Fraction as F
from hashlib import sha256
import json
import lzma
import os
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "2026-12-20-width"))
from chart import Chart, UNIT, cf_matrix, digits
from verify import Binding, background, guards, inward, run
from span import connect, TOP
sys.path.pop(0)


class Chords(Binding):
    """Each run has two points, expressed in the two reference shapes."""

    @lru_cache(None)
    def axis(self, w, i, k):
        # At the reference shape r use T(x)=x/(1+rx). Interpolate T, undo it
        # and apply the complete prefix. Every step before the prefix is
        # increasing in both endpoints.
        h, j, m, n = cf_matrix(digits(w))
        c = self.chart
        r = F(sum(c.shapes[i])//2, UNIT)
        ml, mh, Ml, Mh = c.ends[i]
        assert 0 <= k <= c.grid

        def at(a,b):
            x,y = F(a,UNIT),F(b,UNIT)
            v = ((c.grid-k)*x/(1+r*x) + k*y/(1+r*y))/c.grid
            assert 0 <= r*v < 1
            q = v/(1-r*v)
            return (h+j*q)/(m+n*q)

        return tuple(sorted([at(ml,Ml), at(mh,Mh)]))

    def bands(self,w,v):
        c = self.chart
        x,y = self.side(w),self.side(v)
        a,b = w,v
        if x[4][0]<y[4][0]:
            x,y,a,b = y,x,v,w
        i,p,_,_,u = x
        j,q,_,_,t = y
        cell,k,points = self.cell(i,p,j,q,t[0]/u[1],t[1]/u[0])
        assert len(points)%2 == 0

        def bound(z,up):
            e,f = z
            if p ^ q:
                f = c.grid-f
            return 3 + self.axis(a,i,e)[up] + self.axis(b,j,f)[up]

        for left,right in zip(points[::2],points[1::2]):
            l,h = (right,left) if p else (left,right)
            low,high = bound(l,True),bound(h,False)
            if low<high:
                yield low,high,dict(pair=[w,v],cell=cell,bin=k,run=[left,right],
                                    guaranteed=[inward(low,True,31),inward(high,False,31)])


def verify(name,binary,tmp):
    cfg = json.loads((HERE/(name+".json")).read_text())
    assert name == cfg["name"]
    c = Chart(tuple(cfg["bans"]),cfg["width"],cfg["grid"],cfg["scale"],
              split=tuple(cfg.get("split",())))
    graph,fixed = tmp/"graph",tmp/"chords"
    c.write(graph,1)
    raw = (HERE/(name+".txt.xz")).read_bytes()
    assert sha256(raw).hexdigest() == cfg["sha256"]
    text = lzma.decompress(raw)
    fixed.write_bytes(text)
    bind = Chords(c,text.splitlines())
    lo,hi = cfg["lower"],cfg["upper"]
    entries = bind.chain(cfg["roots"],F(lo)-F(1,10**18),F(hi))
    rivals = guards(c,cfg,cfg["roots"])
    exact = background(cfg)
    result = json.loads(run(binary,graph,fixed,cfg["shape_parts"],cfg["ratio_parts"],cfg["depth"]))
    assert result["failures"] == 0 and result["cells"] > 0
    data = (HERE/(name+"-span.txt")).read_bytes()
    pairs = [s.split("/") for s in data.decode("ascii").splitlines()]
    assert all(len(p)==2 and all(w and set(w)<=set("123") for w in p) for p in pairs)
    continuation = connect(bind,pairs,F(hi),TOP,cfg["guard_radius"])
    return dict(lower=lo,initial_upper=hi,upper="4.52",algebraic=exact,bans=list(c.bans),states=c.n,
                chart_sha256=sha256(graph.read_bytes()).hexdigest(),
                rows_sha256=sha256(text).hexdigest(),closure=result,entries=entries,guards=rivals,
                pairs_sha256=sha256(data).hexdigest(),continuation=continuation)


def main():
    if not __debug__:
        raise SystemExit("Enable assertions")
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("names",nargs="*",default=["plum"])
    args = p.parse_args()
    with TemporaryDirectory() as d:
        tmp = Path(d)
        binary = tmp/"check"
        run(os.environ.get("CXX","c++"),"-std=c++17","-O3",HERE/"verify.cpp","-o",binary)
        results = {name:verify(name,binary,tmp) for name in args.names}
        print(json.dumps(results,indent=2))


if __name__ == "__main__":
    main()
