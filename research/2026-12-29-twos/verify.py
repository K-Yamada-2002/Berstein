"""Replay the run-of-2 test. The input cover is a separate hypothesis."""
from hashlib import sha256
import argparse
import json
import os
from pathlib import Path
from subprocess import check_call, check_output
from tempfile import TemporaryDirectory
from branches import HERE, PLAN, CONFIG, instance, needed, old, window
from constants import Chart

SAVED = HERE/"verification.json"


def check(root,cache,alarms,sanitize):
    earlier = window.inputs()
    receipt = json.loads(window.SAVED.read_text())
    assert json.loads(json.dumps(window.receipt(receipt["coverage"]))) == receipt
    digest = PLAN.filehash(window.SAVED)
    assert digest=="9496f4754bca6536d746be725ff43a40096bc55dc9a87e19a6041ab6be70de4b"
    if alarms is None:
        trial = old.prepare(root,cache)
        for k,v in trial.items():
            assert json.loads(json.dumps(v))==earlier["trial"][k]
        alarms = root/"alarms"
    else:
        assert cache is not None
        root = cache
    for name,d in PLAN.PINS.items():
        assert PLAN.filehash(root/name)==d
    chart = Chart(root)
    chart.past()
    active,bad = needed(alarms)
    assert len(bad)==268
    out = {}
    flags = ["-fsanitize=undefined","-fno-sanitize-recover=all"] if sanitize else []
    with TemporaryDirectory() as tmp:
        program = Path(tmp)/"track"
        check_call([os.environ.get("CXX","c++"),"-std=c++17","-O3","-Wall","-Wextra",
                    *flags,HERE/"track.cpp","-o",program])
        for key in CONFIG:
            data,info = instance(key,chart,active,bad)
            result = json.loads(check_output([program,root],input=data))
            n = result["budget"]
            assert len(result["steps"])==n+2
            assert result["steps"][-1]==[0,0,0,0] and result["seed_checks"]==318
            left,right,_ = CONFIG[key]
            size = left+1+2+n+2+right
            assert size==dict(window=21,eleven=16,pair=15)[key]
            out[key] = dict(input_sha256=sha256(data).hexdigest(),**info,**result,run=size)
    return dict(window_receipt=digest,ranks=PLAN.PINS,alarms=PLAN.filehash(alarms),
                omitted=len(bad),seed=chart.seed(),tests=out,
                sources={n:PLAN.filehash(HERE/n) for n in
                         ("track.cpp","branches.py","constants.py","verify.py")})


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cached-ranks",type=Path)
    parser.add_argument("--alarms",type=Path,help="also read the chart and rows from --cached-ranks")
    parser.add_argument("--sanitize",action="store_true")
    parser.add_argument("--check",action="store_true")
    opt = parser.parse_args()
    with TemporaryDirectory() as folder:
        data = check(Path(folder),opt.cached_ranks,opt.alarms,opt.sanitize)
    text = json.dumps(data,indent=2)+"\n"
    if opt.check:
        assert text==SAVED.read_text()
        print("Three run tests agree. An application requires its corresponding projection cover.")
    else:
        print(text,end="")
