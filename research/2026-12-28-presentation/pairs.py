"""Rational proof of the three-word obstruction. Run with assertion checks on."""
import itertools
import os
import sys
from functools import lru_cache
from fractions import Fraction as Q
from pathlib import Path
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
D = 10**10
LO, HI = Q(".263"), Q(".792")
BINS = [(263, 307), (358, 442), (558, 640), (640, 720), (720, 792)]


def grid():
    assert (3+6*LO)**2 < 21 < (3+2*HI)**2
    for d, (l, h) in enumerate([(558, 792), (358, 442), (263, 307)], 1):
        assert Q(l,1000) < 1/(d+HI) < 1/(d+LO) < Q(h,1000)
    # Derivative ratio is monotone separately in x and r.
    for l, h in BINS:
        mid = Q(l+h,2000)
        for r, x in itertools.product([Q(l,1000), Q(h,1000)], [LO, HI]):
            z = ((2+r)*(1+mid*x)/((2+mid)*(1+r*x)))**2
            assert Q(".979") <= Q(".999")*z <= Q("1.001")*z <= Q("1.021")
    assert Q("1.02")*Q("1.021")/Q(".979")/Q(".97") < Q("1.10")
    assert Q("1.02")*Q("1.021")/Q(".979")*Q("1.03") < Q("1.10")
    a = [1029]
    while a[-1]*103 < 350000:
        a.append(a[-1]*103//97)
    assert a[0]*97 <= 100000 and a[-1]*103 >= 350000
    assert all(p*103>=q*97 for p, q in zip(a,a[1:]))
    return [(l+h)//2 for l,h in BINS], a


def anchored():
    a,b = LO,HI
    for d in (1,3,1):
        a,b = 1/(d+b),1/(d+a)
    assert Q(".780") < a < b < Q(".792")
    for lo,hi in BINS+[(780,792)]:
        mid = Q(lo+hi,2000)
        for x,r in itertools.product([LO,HI],[Q(lo,1000),Q(hi,1000)]):
            z = ((2+r)*(1+mid*x)/((2+mid)*(1+r*x)))**2
            if lo==780:
                assert Q(".998") <= z <= Q("1.002")
            else:
                assert Q(".984") <= z <= Q("1.016")
    loss = Q("1.001")**2 / Q(".999")
    assert loss*Q("1.002")/(Q(".984")*Q(".978")) < Q("1.045")
    assert loss*Q("1.016")*Q("1.022")/Q(".998") < Q("1.045")
    jobs = []
    for d,r,start in [(3,285,225),(2,400,415),(1,599,915),(1,680,915),(1,756,915)]:
        for z in (LO,HI):
            assert Q("2.5")*((1+z/2)/(d+Q(".5")+z))**2 >= Q(start,1000)
        t = start*1000//978
        assert t*978 <= start*1000
        while True:
            jobs.append((786,r,t))
            if t*1022>=2500000:
                break
            t = t*1022//978
    return jobs


def pieces(r, scale, limit, bans, extra):
    @lru_cache(None)
    def hull(w, depth):
        if depth==0:
            return 263,1000,792,1000
        tails = []
        for i in (1,2,3):
            v = w+str(i)
            if not v.endswith(bans):
                tails.append((i,hull(v[-4:],depth-1)))
        # The largest digit gives the minimum. Each digit reverses order.
        lo,(x,y,_,_) = tails[0]
        hi,(_,_,u,v) = tails[-1]
        return v,hi*v+u,y,lo*y+x

    # X_r(x)=(1+r/2)^2 x/(1+r x), r and scale in thousandths.
    # Compose the complete maps at each endpoint before rounding.
    def visit(w, a, b, c, d):
        k,l,m,n = hull(w[-4:],extra)
        u,v = k*a+l*b,k*c+l*d
        x,y = m*a+n*b,m*c+n*d
        if u*y>x*v:
            u,v,x,y = x,y,u,v
        low, high = D*u//v, (D*x+y-1)//y
        if high-low <= limit:
            yield low,high
            return
        for i in (1, 2, 3):
            if (w+str(i)).endswith(bans):
                continue
            yield from visit(w+str(i), b, a+i*b, d, c+i*d)
    return sorted(visit("",scale*(2000+r)**2,0,4000000*r,4000000000))


def stage(binary, jobs, limit, factor, bans, extra):
    groups = sorted({(u,1000) for u,v,t in jobs} | {(v,t) for u,v,t in jobs})
    index = {k:i for i,k in enumerate(groups)}
    rows = [f"{len(groups)} {len(jobs)} {factor}"]
    for r,t in groups:
        words = bans if bans is not None else (() if r==786 else ("131",))
        parts = pieces(r,t,limit,words,extra)
        if sys.argv[1:]:
            from exact import independent
            assert parts == independent(r,t,limit,words,extra)
        rows.append(str(len(parts)))
        rows.extend(f"{l} {h}" for l,h in parts)
    for u,v,t in jobs:
        rows.append(f"{index[u,1000]} {index[v,t]} {t} {int(v==285)}")
    out = subprocess.check_output([binary],input="\n".join(rows)+"\n",text=True)
    data = [tuple(map(int,x.split())) for x in out.splitlines()]
    assert len(data)==len(jobs)
    rest = []
    for job,(nx,ny,count,rounds) in zip(jobs,data):
        assert nx>=1 and ny>=1 and 0<=count<=nx*ny and 1<=rounds<=60
        if count:
            rest.append(job)
    print(limit, "jobs", len(jobs), "initial pairs", sum(a*b for a,b,_,_ in data),
          "max rounds", max(x[-1] for x in data), "pending", len(rest), flush=True)
    return rest


def main():
    if not __debug__:
        raise RuntimeError("need enabled assertions")
    if sys.argv[1:] not in ([],["--direct"]):
        raise SystemExit("usage: pairs.py [--direct]")
    source = "direct.cpp" if sys.argv[1:] else "pairs.cpp"
    shapes, scales = grid()
    jobs = list(itertools.product(shapes,shapes,scales))
    with tempfile.TemporaryDirectory() as td:
        exe = str(Path(td)/"pairs")
        subprocess.run([os.getenv("CXX","c++"),"-Wall","-std=c++17","-O3",
                        HERE/source,"-o",exe],check=True)
        cases = [
            (jobs,1100,("131",),0,(400,800,1600,3200,6400)),
            (anchored(),1045,("1313","3131","21312"),8,(2350,3900,6500,9500)),
            (anchored(),1045,None,8,(700,1400,2800,5600))
        ]
        for jobs,factor,bans,extra,divisors in cases:
            print("forbidden", bans if bans else "none vs 131", "factor", factor, "shape pairs", len(jobs))
            for divisor in divisors:
                jobs = stage(exe, jobs, D//divisor, factor, bans, extra)
                if not jobs:
                    break
            if jobs:
                raise RuntimeError(f"inconclusive. First residual cases {jobs[:10]}")


if __name__ == "__main__":
    main()
