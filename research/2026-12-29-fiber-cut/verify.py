
"""Check the two exponents, elimination of nonalternating binary runs and cusp bounds."""
import argparse
from fractions import Fraction as F
from hashlib import sha256
import json
import os
from pathlib import Path
from subprocess import check_call, check_output
from tempfile import TemporaryDirectory

import period
import inputs
from inputs import Chart, HERE, PLAN, branches

SAVED=HERE/"verification.json"


def build(tmp,name,sanitize):
    out=tmp/name
    flags=["-fsanitize=undefined","-fno-sanitize-recover=all"] if sanitize else []
    check_call([os.environ.get("CXX","c++"),"-std=c++17","-O3","-Wall","-Wextra",
                *flags,HERE/(name+".cpp"),"-o",out])
    return out


def test(command,data,settings):
    raw=check_output(command,input=data)
    rows=raw.decode("ascii").splitlines()
    meta={}
    start=0
    while rows[start].startswith(("geometry ","prune ")):
        k,*x=rows[start].split()
        meta.setdefault(k,[]).append(list(map(int,x)))
        start+=1
    steps=[list(map(int,row.split())) for row in rows[start:]]
    if command[0].name=="binary":
        assert steps[-1]==[13,150,0,0]
    else:
        assert steps[-1][3]<1000000 and steps[-1][1:3]==[0,0]
        assert len(meta["prune"])==2
    assert len(meta["geometry"])==1
    return dict(settings=settings,program=command[0].name,args=command[2:],
                input=sha256(data).hexdigest(),output=sha256(raw).hexdigest(),
                **meta,last=steps[-1],steps=steps)


def check(tmp,cache,alarms,sanitize):
    root=tmp
    if alarms is None:
        branches.old.prepare(root,cache)
        alarms=root/"alarms"
    else:
        assert cache is not None
        root=cache
    for name,d in PLAN.PINS.items():
        assert PLAN.filehash(root/name)==d
    chart=Chart(root)
    chart.past()
    active,skip,extra=inputs.restrictions(alarms)
    states=inputs.binary_states(chart,active)
    duration=inputs.binary_digits(chart)
    tail=period.lower_side(root,chart,skip)
    gaps=period.gaps(chart)
    system,omit=inputs.no131(chart,active,extra)
    assert len(omit)==2656
    binary=build(tmp,"binary",sanitize)
    cut=build(tmp,"cut",sanitize)
    data=inputs.instance(chart,F(1,2),2,1,0,binary=True,skip=skip)
    b=test([binary,root],data,[2,1,0])
    data=inputs.instance(chart,F(6,25),8,7,15)
    h=test([cut,root,"130","2","4","14","1","2","12"],data,["6/25",8,7,15])
    data=inputs.instance(chart,F(1,5),8,6,13,restricted=system,skip=omit)
    q=test([cut,root,"130","2","4","14","1","1","12"],data,["1/5",8,6,13])
    sources={f.name:PLAN.filehash(f) for f in sorted(HERE.iterdir())
             if f.suffix in {".cpp",".hpp",".py"}}
    return dict(ranks=PLAN.PINS,alarms=PLAN.filehash(alarms),sources=sources,
                reservations=PLAN.filehash(inputs.RESERVE),
                binary_states=states,duration=duration,binary_omitted=len(skip),
                alternatives=tail,gaps=gaps,binary=b,hazel=h,
                no131_states=len(system),no131_omitted=len(omit),no131=q)


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cached-ranks",type=Path)
    parser.add_argument("--alarms",type=Path)
    parser.add_argument("--sanitize",action="store_true")
    parser.add_argument("--check",action="store_true")
    opt=parser.parse_args()
    with TemporaryDirectory() as tmp:
        data=check(Path(tmp),opt.cached_ranks,opt.alarms,opt.sanitize)
    text=json.dumps(data,indent=2)+"\n"
    if opt.check:
        assert SAVED.read_text()==text
        print("All three checks agree. Guarded applications need the corresponding cover.")
    else:
        print(text,end="")
