"""Uniform relative proximity at 2+sqrt(5). Independent shell arithmetic."""
import argparse
from fractions import Fraction as F
from functools import lru_cache
import io
import json
from math import ceil, floor, isqrt
import os
from pathlib import Path
import subprocess
import tempfile

import audit
import geometry as geom
import verify

HERE, V = verify.HERE, geom.V
Q = 1 << 144
T = isqrt(5*Q**2)
S0, S1 = F(T-Q,2*Q), F(T+1-Q,2*Q)
G0 = 3+2*S0
FIRST, LAST = 2, 38
DEN = 2*10**11+1
PARTS = (
    (F(".125"), F(".25"), 3200000000000, 3),
    (F(".064"), F(".125"), 6400000000000, 2),
    (F(".036"), F(".064"), 11200000000000, 2),
)
CAP = 485000
PARAMS = verify.SPECS["one"][0]


def stems():
    words = (HERE/"shell-stems.txt").read_text().splitlines()
    assert words[0] == "-" and len(words) == len(set(words))
    assert all(w and set(w) <= set("123") for w in words[1:])
    return ["", *words[1:]]


def graph(words):
    """Use virtual digits 11 for the continuation state only."""
    data = io.StringIO()
    g, pairs = geom.write(data, "one", PARAMS, PARTS[0][2],
                          ["11"+w+"/11" for w in words])
    body = data.getvalue().splitlines()[:-len(pairs)]
    trail = []
    for z in [*words, ""]:
        state = geom.state(g, "11"+z)
        assert "131" not in ("11"+z)[-3:]
        trail.append((state, ("11"+z)[-2:]))
    assert trail[0] == trail[-1]
    for w,(i,_) in zip(words,trail):
        body.append(f"{w or '-'} {i} - {trail[0][0]}")
    # A 3 beyond the stem sees only ordinary windows. A cut there
    # can also be followed by 222, in either direction.
    trail = list(dict.fromkeys(trail))
    for i, x in trail:
        for d, j in enumerate(g.edges[i],1):
            if j < 0:
                continue
            t = x+str(d)
            assert t != "131"
            nxt = (j,t[-2:])
            if nxt not in trail:
                trail.append(nxt)
    assert all("131" not in x+"222"+y[::-1] for _,x in trail for _,y in trail)
    return ("\n".join(body)+"\n").encode("ascii")


@lru_cache(None)
def rival(w, n):
    """Absolute noncentral bound using the first n inward ones."""
    values = [F(165907,39346)]
    for j,d in enumerate(w):
        if d == "3":
            inward = w[:j][::-1]+"1"*n
            outward = w[j+1:]
            values.append(3+audit.range_cf(inward)[1]+audit.range_cf(outward)[1])
    return max(values)


def parameter(n):
    # The reverse denominator ratio of 1^n is F_{1^n}(0).
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a+b
    r = F(a,b)
    assert r == geom.cf("1"*n,F(0))
    k = round(V*r)
    q = F(k,V)
    if n < LAST:
        error = abs(q-r)
    else:
        # Every greater exponent gives the image of [0,1] by this word.
        u = geom.cf("1"*n, F(1))
        error = max(abs(q-r), abs(q-u))
        assert min(r,u) <= S0 < S1 <= max(r,u)
    return q, error


def job(words, lo, hi, B, n):
    q, err = parameter(n)
    assert 0 < q < 1
    # z is positive.  The model represents negative displacements -z.
    def target(s, z):
        return 2*s/(1+q*s)-z/(1+q*s)**2
    a, b = floor(V*target(S0,hi)), ceil(V*target(S1,lo))
    assert 0 < a < b < 2*V
    # |d_r ((x-s)(1+r*s)/(1+r*x))| <= (x-s)^2 on J.
    width = max(S1-geom.J[0],geom.J[1]-S0)
    error = (1+q*S1)**2/B + 2*width**2*err
    assert error*DEN <= lo
    # For n = LAST use the absolute bound for all later signs too.
    bound = G0 - (hi+error)*S1**(2*n) if n%2 == 0 or n == LAST else G0
    mask = "".join("1" if rival(w,n)<bound else "0" for w in words)
    assert mask[0]=="1"
    return (n, int(q*V), a, b, CAP, mask), error/lo, bound


def arithmetic():
    assert S0**2+S0 < 1 < S1**2+S1 and 0 < S0 < S1 < 1
    assert FIRST == 2 and LAST >= 4
    for left,right in zip(PARTS,PARTS[1:]):
        assert left[0] == right[1]
    assert [x[3] for x in PARTS] == [3,2,2]
    # Two chains of overlapping shells, according to parity.
    lo, hi = PARTS[-1][0], PARTS[0][1]
    assert lo < hi*S0**4
    # Absolute proximity from the one-ban mesh outside these two chains.
    one_b = verify.SPECS["one"][1]
    assert F(DEN,one_b) < min(PARTS[1][1]*S0**4,hi*S0**6)
    assert G0-PARTS[1][1]*S1**4 > verify.CUT
    assert 3+2*S1+hi*S1**6 < verify.END


def prepare():
    arithmetic()
    verified = verify.source("one")
    verify.audit_fixed("one", verified[1], json.loads((HERE/"one.json").read_text()))
    assert verified[1]["guard"]["ceiling"] == "165907/39346"
    words = stems()
    grid = graph(words)
    batches = io.StringIO()
    print(len(PARTS), file=batches)
    specs, errors, guards = [], [], []
    for lo,hi,B,start in PARTS:
        print(B,LAST-start+1, file=batches)
        _, bits, _, _, end = PARAMS
        for d in range((end+2)*bits+1):
            z = geom.scaled_power(F(V,4*B)**(2*bits)*4**d,bits)
            h,l = divmod(z,1<<60)
            assert 0 <= h < 1<<63
            print(h,l,file=batches)
        rows = []
        for n in range(start,LAST+1):
            row, e, bound = job(words, lo, hi, B, n)
            print(*row,file=batches)
            rows.append(row)
            errors.append(e)
            guards.append(min(bound-rival(w,n) for w,c in zip(words,row[-1]) if c=="1"))
        specs.append(rows)
    config = batches.getvalue().encode("ascii")
    report = dict(graph=verify.digest(grid), jobs=verify.digest(config),
                  first=FIRST, last=LAST, rel_denominator=DEN,
                  max_relative_upper=str(max(errors)), min_guard_slack=str(min(guards)),
                  parts=[[str(l),str(h),b,n] for l,h,b,n in PARTS],
                  cases=sum(map(len,specs)), stems=len(words), params=list(PARAMS))
    return grid, config, specs, report


def receipt(prep, data):
    grid, config, specs, report = prep
    it = iter(data.decode("ascii").splitlines())

    def row(what, length):
        tag,*a = next(it).split()
        assert tag == what and len(a) == length
        return list(map(int,a))

    table = [row("level",4) for _ in range(PARAMS[-1]+2)]
    assert table == json.loads((HERE/"one.json").read_text())["table"]
    parts = []
    totals = [0]*report["stems"]
    details = []
    for jobs in specs:
        advances, visits, trials, nodes = 0,0,0,0
        for n,r,a,b,budget,mask in jobs:
            start,end,reach,k,vis,tries,pool,h = row("join",8)
            assert (a,b)==(start,end) and reach>=end and 0<k<=budget
            assert 0 < pool <= 680000 and vis>0 and tries>=0
            active = [j for j,c in enumerate(mask) if c=="1"]
            used = row("entries",len(active))
            counts = row("levels",table[-1][0]+1)
            assert sum(used)==k==sum(counts) and min(used)>=0 and min(counts)>=0
            for j,v in zip(active,used):
                totals[j]+=v
            advances+=k
            visits+=vis
            trials+=tries
            nodes=max(nodes,pool)
            details.append([n,a,b,reach,k,h])
        parts.append(dict(cases=len(jobs),advances=advances,visits=visits,
                          trials=trials,peak_nodes=nodes))
    assert next(it,None) is None
    return dict(inputs=report, sha256=verify.digest(data), advances=sum(totals),
                entries=totals, stats=parts, windows=details)


def check(prep, obj):
    grid, config, specs, report = prep
    assert obj["inputs"] == report
    assert len(obj["windows"]) == report["cases"]
    assert sum(obj["entries"]) == obj["advances"] == sum(q[4] for q in obj["windows"])
    it = iter(obj["windows"])
    assert len(specs)==len(obj["stats"])
    for jobs, stats in zip(specs,obj["stats"]):
        count = 0
        assert len(jobs)==stats["cases"]
        for n,q,a,b,budget,mask in jobs:
            m,x,y,z,k,h = next(it)
            assert (m,x,y)==(n,a,b) and y<=z and 0<k<=budget
            count += k
        assert count == stats["advances"]


def run(prep):
    with tempfile.TemporaryDirectory() as folder:
        root = Path(folder)
        exe = root/"shell"
        subprocess.run([os.environ.get("CXX","c++"), "-std=c++17", "-O3",
                        "-Wall", "-Wextra", str(HERE/"shell.cpp"), "-o", str(exe)], check=True)
        path = root/"graph"
        path.write_bytes(prep[0])
        p = subprocess.run([str(exe),str(path)], input=prep[1],
                           stdout=subprocess.PIPE, check=True)
        return receipt(prep,p.stdout)


def main():
    assert __debug__, "Enable assertions"
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--audit",action="store_true",help="omit the C++ induction and projection")
    args = p.parse_args()
    prep = prepare()
    obj = json.loads((HERE/"shell.json").read_text())
    check(prep, obj)
    if not args.audit:
        assert run(prep) == obj
    print("shell input audit" if args.audit else "shell full replay",
          obj["inputs"]["cases"],obj["advances"],obj["sha256"])


if __name__=="__main__":
    main()
