"""Independent extra window from the PR's mesh to the old certified interval.
Uses the same finite-mesh verifier, with new exact input-window validation.
No dependency on the proposed new rank/history extension.
"""
import argparse, json, hashlib
from fractions import Fraction as F
from math import floor, ceil
from pathlib import Path
from subprocess import run, PIPE
from tempfile import TemporaryDirectory
import verify

HERE=Path(__file__).resolve().parent
LOW,HIGH=F("4.311783"),F("4.311802")
OLD=F("4.311801590503168319")
B=2*10**13+1
V=verify.V

def parse(data,src):
    assert LOW<OLD<HIGH and src["inverse"]==B
    lines=data.decode("ascii").splitlines()
    r=json.loads((HERE/"one.json").read_text())
    assert src==r["inputs"]
    levels=[list(map(int,l.split()[1:])) for l in lines[:-3]]
    assert all(l.startswith("level ") for l in lines[:-3])
    assert levels==r["table"]
    rec=lines[-3].split()
    assert rec[0]=="join" and len(rec)==9
    lo,hi,reached,n,visits,trials,pool,checksum=map(int,rec[1:])
    assert (lo,hi)==(floor((LOW-3)*V),ceil((HIGH-3)*V))
    assert reached>=hi and n<=1000000 and n>0 and visits>0 and trials>=0 and 0<pool<=680000
    def counts(line,tag,len0):
        key,*data=line.split();v=list(map(int,data))
        assert key==tag and len(v)==len0 and min(v)>=0 and sum(v)==n
        return v
    ent=counts(lines[-2],"entries",r["inputs"]["guard"]["entries"])
    lev=counts(lines[-1],"levels",len(r["levels"]))
    assert r["cover"][-1][2]>=lo
    return dict(inputs=src,lower=str(LOW),upper=str(HIGH),inverse=B,
                old_verified_lower=str(OLD),old_main="b922bc5e1be9303d075ba8d838f1e4eaf8cde0d9",
                cover=[lo,hi,reached,n,visits,trials,pool,checksum],
                entries=ent,levels=lev,stdout_sha256=hashlib.sha256(data).hexdigest())
def main():
    assert __debug__
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--recorded-stdout",type=Path)
    ns=p.parse_args()
    data,src=verify.source("one")
    if ns.recorded_stdout:
        out=ns.recorded_stdout.read_bytes()
    else:
        with TemporaryDirectory() as tmp:
            exe=verify.build(tmp)
            args=[str(exe),str(floor((LOW-3)*V)),str(ceil((HIGH-3)*V)),"1000000"]
            out=run(args,input=data,stdout=PIPE,check=True).stdout
    print(json.dumps(parse(out,src),indent=2))
if __name__=="__main__":main()
