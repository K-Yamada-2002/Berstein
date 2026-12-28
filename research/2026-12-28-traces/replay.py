"""Two supplemental finite projections and the rational approximation checks."""
import argparse
from fractions import Fraction as F
import io
import json
from math import ceil, floor
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

import edges as e
from edges import HERE,EPS,v
import forms


def inputs(key):
    assert key in ("local","mid")
    base,stop=map(F,e.CUTS[key])
    step = F(1,10000) if key=="local" else F(1,1000)
    count = int((stop-base)/step)
    params = (24,4,3,12,24)
    words = e.LOCAL if key=="local" else ["11/11"]
    budget = 1350000 if key=="local" else 1300000
    assert base+step*count==stop and EPS.numerator==1
    buffer=io.StringIO()
    g,pairs=v.geometry.write(buffer,key,params,EPS.denominator,words)
    assert pairs==words and len(set(words))==len(words)
    extrema=v.audit.extrema(g)
    maps=0
    for i,row in enumerate(g.edges):
        l,h=g.shapes[i]
        for d,j in enumerate(row,1):
            if j>=0:
                a,b=g.shapes[j]
                assert a*(d*e.U+h)<=e.U**2<=b*(d*e.U+l)
        if row.count(-1)!=2:
            for path,j,n in v.audit.paths(g,i,2):
                v.audit.transform(g,extrema,i,path,j,n)
                maps+=1
    data=buffer.getvalue().encode("ascii")
    windows=[[floor((base-3+step*i)*v.V),ceil((base-3+step*(i+1))*v.V),budget]
             for i in range(count)]
    info=dict(params=list(params),inverse=EPS.denominator,wide=True,entries=len(pairs),
              states=g.n,transforms=maps,sha256=v.digest(data),windows=windows)
    return data,info


def validate(key,info,obj):
    base,end=map(F,e.CUTS[key])
    reach=forms.audit(info,obj)
    assert obj["rows"][0]["join"][0]<=floor((base-3)*v.V)
    assert reach>=ceil((end-3)*v.V)
    return dict(inputs=info,raw_sha256=obj["raw_sha256"],
                advances=sum(r["join"][3] for r in obj["rows"]),
                joins=[r["join"] for r in obj["rows"]])


def arithmetic():
    guards,_=forms.establish(None)
    assert json.loads((e.MESH/"verification.json").read_text())==guards
    assert F(409,100)/10001>F(4,10000)
    for item in guards["guards"].values():
        assert F(item["start"])-EPS>F(409,100)
        assert item["inverse"]>0 and F(1,item["inverse"])<=EPS
        assert min(F(item["outer_slack"]),F(item["worst"][0]))>F(1,10000)
    lower=json.loads(subprocess.check_output([sys.executable,"-BS",HERE/"endpoint.py"]))
    return dict(endpoint=lower,geometry=e.result())


def compare(exe=None):
    answer=arithmetic()
    for key in ("mid","local"):
        data,info=inputs(key)
        obj=json.loads((HERE/(key+".json")).read_text())
        if exe is not None:
            assert forms.project(exe,data,info)==obj
        answer[key]=validate(key,info,obj)
    assert answer==json.loads((HERE/"verification.json").read_text())


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--audit",action="store_true",help="inputs, arithmetic and receipts only")
    options=parser.parse_args()
    with TemporaryDirectory() as tmp:
        compare(None if options.audit else v.build(tmp))
    print("All seam bounds and receipts agree.")
    print("No projection rerun." if options.audit else "Both new projections rebuilt.")
