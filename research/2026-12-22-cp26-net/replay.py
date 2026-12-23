"""Exact finite cylinder-net replay, with a separate raw-language checker.
No search mask is an input. This proves proximity to L and M, not intervals.
Run at repository root with Python 3.10+, C++20 and Node.js.
"""
from pathlib import Path
from fractions import Fraction as F
import hashlib
import json
import os
import subprocess
import sys
from tempfile import TemporaryDirectory

here = Path(__file__).resolve().parent
repo = here.parents[1]
base = repo / "research/2026-12-20-width"
guard = repo / "research/2026-12-04-finite-guard"
sys.path.insert(0, str(base))
from chart import Chart

B = "11131112 11131113 1312 1313 21113111 2131 31113111 3131"
BAN = B.replace(" ", ",")
FINE = "--fine" in sys.argv
SUFFIX = "-9" if FINE else ""
EPS = "0.000000001" if FINE else "0.00000001"
Q = 1 << 60

def digest(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        while chunk := f.read(1 << 20):
            h.update(chunk)
    return h.hexdigest()

def read(name):
    path = here / name
    if path.exists():
        return json.loads(path.read_text())
    return [item for f in sorted(here.glob(path.stem+".part-*.json")) for item in json.loads(f.read_text())]

def run(args, *, status=0, env=None):
    p = subprocess.run(list(map(str,args)), text=True, capture_output=True, env=env)
    if p.returncode != status:
        raise RuntimeError((args, p.returncode, p.stdout[-1000:], p.stderr[-1000:]))
    return p.stdout

def guards(e, eps):
    assert F(e["guard"]) < F(e["lo"])-F(eps)
    for cmd in ([sys.executable,"-B","-S",guard/"finite-guard.py"],
                ["node",guard/"check-directed.mjs"]):
        result = json.loads(run([*cmd,e["guard"],24,"/".join(e["pair"]),BAN]))
        assert result["passed"] and result["root"]==e["pair"]
        assert F(result["threshold"])==F(e["guard"]) and result["radius"]==24
        assert result["bans"]==B.split()

def replay_net(work,e,eps,expected,gaps=None,exclusion_path=None):
    guards(e,eps)
    assert F(e["lo_dec"] if "lo_dec" in e else e["lo"]) == F(e["lo"])
    assert F(e["hi_dec"] if "hi_dec" in e else e["hi"]) == F(e["hi"])
    lr,rr=e["pair"];li,ri=e["state"]
    lo,hi=e.get("lo_dec",e["lo"]),e.get("hi_dec",e["hi"])
    args=[li,lr,ri,rr,lo,hi,eps]
    trace=work/"trace.tsv"
    env=os.environ.copy();env["LEAVES"]=str(trace)
    out=run([work/"net",work/"chart",*args,800000000,180],
            status=2 if gaps is not None else 0,env=env)
    assert out.startswith("complete 1 ")
    assert digest(trace)==expected["sha256"]
    replay=run([work/"net_replay",work/"chart",B,*args,trace,
                *([gaps] if gaps is not None else [])])
    if gaps is not None:
        assert out.splitlines()[1:]==gaps.read_text().splitlines()
        exclusion=run([work/"net_exclude",work/"chart",B,li,lr,ri,rr,gaps])
        assert exclusion==(exclusion_path or here/("cp26-root7-exclusion"+SUFFIX+".log")).read_text()
    trace.unlink()
    return replay.splitlines()[-1]

def main():
    chain=read("cp26-net-chain.json");rec=read("chain-receipt"+SUFFIX+".json")
    fills=read("gap-fill-receipt"+SUFFIX+".json");witnesses=read("gap-witness-receipt"+SUFFIX+".json")
    gapfile=here/("cp26-root7-gaps"+SUFFIX+".tsv")
    gaps=[tuple(map(int,l.split())) for l in gapfile.read_text().splitlines()]
    assert len(chain)==10 and len(rec)==10 and len(gaps)==len(fills)==len(witnesses)==(78 if FINE else 33)
    front=F("4.242642")
    for e in chain:
        assert F(e["lo"])==front and F(e["hi"])>front
        front=F(e["hi"])
    assert front==F("4.27")
    with TemporaryDirectory() as temp:
        work=Path(temp)
        c=Chart(tuple(B.split()),32,96,"2.42",memory=1,group="23+12")
        c.write(work/"chart",64)
        assert digest(work/"chart")== (here/"chart.sha256").read_text().strip()
        cc=os.environ.get("CXX","c++")
        for name in ["net","net_replay","net_exclude"]:
            run([cc,"-O3","-std=c++20",here/(name+".cpp"),"-o",work/name])
        def check_state(e):
            for w,st in zip(e["pair"],e["state"]):
                assert c.index[c.key(tuple(map(int,w)))]==st
        for i,(e,r) in enumerate(zip(chain,rec)):
            assert i==r["entry"];check_state(e)
            print("chain",i,replay_net(work,e,EPS,r,gapfile if i==7 else None),flush=True)
        for i,(a,b) in enumerate(gaps):
            e=fills[i];assert e["gap"]==i and e["passed"]
            assert F(e["lo"])<=F(a,Q)<F(b,Q)<=F(e["hi"])
            check_state(e);print("fill",i,replay_net(work,e,EPS,e),flush=True)
        for i,(a,b) in enumerate(gaps):
            e=witnesses[i];assert e["gap"]==i and e["passed"]
            shift=(b-a)//4;lo=F(a+shift,Q);hi=F(b-shift,Q)
            eps=F(e["eps"])
            assert lo<F(e["lo"])-eps<=F(e["hi"])+eps<hi
            check_state(e);print("witness",i,replay_net(work,e,e["eps"],e),flush=True)
    print(f"10 chain entries, {len(gaps)} complements filled, {len(gaps)} excluded subgaps with guarded witnesses.")

if __name__=="__main__":
    main()
