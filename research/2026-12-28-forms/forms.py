"""Form margins from the three exact CF menus. Uses integer outward bounds."""
from fractions import Fraction as F
from math import floor, ceil
import argparse
import io
import subprocess
import tempfile
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
PRIOR = HERE.parent / "2026-12-28-mesh"
sys.path.insert(0, str(PRIOR))
import verify as v
from geometry import Chart, BANS, U, state, matrix, shape_image

BANS["tri"] = ("131", "2313", "3132")
Q = 200000
SAFE = F(1, 10000)
RADIUS = F(1, 10**16)
TRI = ("11/11", "11/112313", "11/1123132")
SPECS = {
    "tri": ((24, 4, 3, 12, 24), 2*10**13+1, 0, 10, 1300000, True),
    "extra": ((24, 4, 3, 12, 25), 4*10**13+1, 10, 18, 500000, False),
}
PINS = {
    "audit.py": "bcdd24acb72a9b8c94cd3376df0cd12b4e0e0c6bc9be40f972f1af6e1f5ea79c",
    "verify.py": "09ea746d21a7ed8e0d52aca0f2310b397c2a3a01717e5d68d054bcf2ecd4d6d1",
    "geometry.py": "ac2ae6ec416caa91d5b6bb44acc446e54562337fa705b52854b98372ccb3fd47",
    "replay.cpp": "a282c3d6af6513cf621acd8a1b59b0c06288623ba4cf75f2f79a1c2f26f4b8ac",
    "project.hpp": "165e9dafbdfbb5e1cef209f52abf8832f922a13a45f3f72d84870eeb2efa5826",
    "combine.hpp": "f330d940b678f3fa818f88cca1beebcfdff8f9b8c9b380bdfa7a7b082840d32b",
    "fine.json": "2d8439ece7740c88fda1d9c4f97ffc4df77d30ba41dc8fada4da8a3cdb4ffd2f",
    "one.json": "16e851d8bd4ff7a2aaf9ff1f54869b51625ac7492fffd9d002c5f38100c6c28a",
}


def image(w, interval):
    for d in reversed(w):
        interval = shape_image(interval, int(d))
    return interval


def menu(name):
    if name == "fine":
        return v.geometry.entries("five") + v.EXTRA
    if name == "tri":
        return list(TRI)
    assert name == "one"
    return v.geometry.entries("one")


def guard(name, stems, threshold, limit, inverse):
    eps = F(1, inverse)
    margin = F("4.312") * eps / 2
    assert 4 < threshold-eps < limit+eps < F("4.312")
    assert F(11,10)-Q*Q*margin > 1+SAFE
    assert Q*Q*RADIUS*5 < SAFE/2
    assert 2 * F(99,40) + RADIUS < 5
    assert F("4.312")**2/4 + (1+SAFE) < F(99,40)**2
    bans = BANS["five" if name == "fine" else name]
    g = Chart(bans, 48, 160, '2.5', 2)
    v.audit.extrema(g)
    out = [(l,h) for l,_,_,h in g.ends]
    reach = {}
    def add(i, w):
        a,b = reach.get(i,w)
        reach[i] = min(a,w[0]), max(b,w[1])

    checks = []
    tmin = threshold - eps
    for pair in stems:
        x, y = pair.split('/')
        for w, other in ((x,y),(y,x)):
            i, j = state(g,w), state(g,other)
            opp = image(other,out[j])
            add(i, image(w[::-1]+"3",opp))
            for k, digit in enumerate(w):
                if digit != "3":
                    continue
                _,b,c,d = matrix(w[:k])
                past = image(w[:k][::-1]+"3",opp)
                future = image(w[k+1:],out[i])
                upper = 3 + F(past[1]+future[1],U)
                fall = F((b-c)*U+d*(opp[0]-future[1]), b*U+d*(3*U+opp[0]))
                assert fall < 1
                value = max(tmin/upper, 1/(1-fall))
                checks.append((value-1-d*d*margin,value-1,d,k,w,other))
    for n in range(120):
        before = reach.copy()
        for i,rng in before.items():
            for d,j in enumerate(g.edges[i],1):
                if j >= 0:
                    add(j, shape_image(rng,d))
        if reach == before:
            break
    assert reach == before and len(reach) == g.n
    ceiling = max(3+F(h+out[j][1],U)
                  for i,(_,h) in reach.items()
                  for j in [g.edges[i][2]] if j>=0)
    assert 2+F(2*19,24) < ceiling < threshold
    tail = tmin/ceiling-1-Q*Q*margin
    worst = min(checks)
    assert min(tail,worst[0]) > SAFE
    return dict(menu=len(stems), start=str(threshold), stop=str(limit),
                inverse=inverse, states=len(reach), rounds=n+1,
                cases=len(checks), max_denominator=max(a[2] for a in checks),
                ceiling=str(ceiling), outer_slack=str(tail),
                worst=[str(x)for x in worst])



def source(key):
    params, inverse, first, stop, cap, wide = SPECS[key]
    name = "one" if key == "extra" else key
    stems = menu(name)
    buffer = io.StringIO()
    g, paths = v.geometry.write(buffer, name, params, inverse, stems)
    assert paths == stems and len(set(stems)) == len(stems)
    endpoints = v.audit.extrema(g)
    maps = 0
    for i,row in enumerate(g.edges):
        l,h = g.shapes[i]
        for d,j in enumerate(row,1):
            if j >= 0:
                a,b = g.shapes[j]
                assert a*(d*U+h) <= U*U <= b*(d*U+l)
        if row.count(-1) != 2:
            for word,j,n in v.audit.paths(g,i,2):
                v.audit.transform(g,endpoints,i,word,j,n)
                maps += 1
    data = buffer.getvalue().encode("ascii")
    points = [F(4217+i,1000) for i in range(first,stop+1)]
    windows = [[floor((a-3)*v.V),ceil((b-3)*v.V),cap] for a,b in zip(points,points[1:])]
    info = dict(params=list(params), inverse=inverse, wide=wide, entries=len(stems),
                states=g.n, transforms=maps, sha256=v.digest(data), windows=windows)
    return data,info


def parse(info, data):
    it = iter(data.decode("ascii").splitlines())
    def row(kind, n):
        cmd,*values = next(it).split()
        assert cmd == kind and len(values)==n
        return list(map(int,values))

    _,bits,_,_,end = info["params"]
    levels = [row("level",4) for i in range(end+2)]
    rows = []
    for w in info["windows"]:
        rows.append(dict(join=row("join",8), entries=row("entries",info["entries"]),
                         levels=row("levels",(end+2)*bits+1)))
    assert next(it,None) is None
    return dict(inputs=info, raw_sha256=v.digest(data), table=levels, rows=rows)


def audit(info, obj):
    assert info == obj["inputs"]
    _,bits,_,_,end = info["params"]
    H = (end+2)*bits
    assert [a for a,*_ in obj["table"]] == list(range(bits,H+1,bits))
    assert len(obj["rows"]) == len(info["windows"])
    reach = info["windows"][0][0]
    for row,(lo,hi,cap) in zip(obj["rows"],info["windows"]):
        a,b,h,n,c,t,p,s = row["join"]
        assert (a,b) == (lo,hi) and a <= reach and a < b <= h
        assert 0<n<=cap and c>0 and t>=0 and 0<p<=680000 and 0<=s<2**64
        reach = max(reach,h)
        for k,size in (("entries",info["entries"]),("levels",H+1)):
            assert len(row[k])==size and min(row[k])>=0 and sum(row[k])==n
    return reach


def project(exe, data, info):
    args = ["--wide-first"] if info["wide"] else []
    args.extend(str(x) for w in info["windows"] for x in w)
    proc = subprocess.run([str(exe),*args],input=data,stdout=subprocess.PIPE,check=True)
    result = parse(info,proc.stdout)
    audit(info,result)
    return result


def establish(exe, old=False):
    for path,digest in PINS.items():
        assert v.digest((PRIOR/path).read_bytes()) == digest
    previous = {}
    for name in ("fine","one"):
        content = v.source(name)
        obj = json.loads((PRIOR/(name+".json")).read_text())
        v.audit_fixed(name,content[1],obj)
        if old:
            assert v.compute(name,exe,content) == obj
        previous[name] = obj
    new = {}
    for key in SPECS:
        data,info = source(key)
        if exe is None:
            obj = json.loads((HERE/(key+".json")).read_text())
        else:
            obj = project(exe,data,info)
        audit(info,obj)
        new[key] = obj
    reports = {}
    start = F("4.1")
    for key,limit in (("fine","4.217"),("tri","4.227"),("extra","4.235"),("one","4.311783")):
        stop = F(limit)
        if key in new:
            obj = new[key]
            rows = [a["join"] for a in obj["rows"]]
        else:
            obj = previous[key]
            rows = obj["cover"]
        assert rows[0][0] <= floor((start-3)*v.V)
        assert rows[-1][2] >= ceil((stop-3)*v.V)
        assert all(a[2]>=b[0] for a,b in zip(rows,rows[1:]))
        name = "one" if key == "extra" else key
        reports[key] = guard(name,menu(name),start,stop,obj["inputs"]["inverse"])
        start = stop
    return dict(denominators=Q, margin=str(SAFE), radius=str(RADIUS), guards=reports),new


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("assertions required")
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--audit", action="store_true", help="check inputs, margins and receipts only")
    mode.add_argument("--all", action="store_true", help="also rebuild the previous two certificates")
    parser.add_argument("--out", type=Path, help="write fresh results to an empty directory")
    options = parser.parse_args()
    assert not (options.audit and options.out)
    with tempfile.TemporaryDirectory() as tmp:
        result, tables = establish(None if options.audit else v.build(tmp), options.all)
    if options.out:
        options.out.mkdir(parents=True,exist_ok=True)
        assert not any(options.out.iterdir())
    for name,value in [*tables.items(),("verification",result)]:
        if options.out:
            (options.out/(name+".json")).write_text(json.dumps(value,indent=2)+"\n")
        else:
            assert json.loads((HERE/(name+".json")).read_text()) == value
    print("Q",Q,"margin",SAFE,"radius",RADIUS)
    print("Receipt check only." if options.audit else
          "All four covers rebuilt." if options.all else "Both new covers rebuilt.")
