#!/usr/bin/env python3
"""Tenfold local mesh; exact finite-denominator form margin."""
from fractions import Fraction as F
from math import floor,ceil
from pathlib import Path
import argparse,io,json,subprocess,sys,tempfile,hashlib,os
HERE=Path(__file__).resolve().parent
MESH=HERE.parent/"2026-12-28-mesh"
sys.path.insert(0,str(MESH))
import verify as v
B=2*10**14+1
PARAMS=(24,4,3,12,28)
LOW=F("4.31");HIGH=F("4.311783")
QMAX=1_430_000
RADIUS=F(1,10**18)
SAFE=F(1,10000)
BUDGET=5_000_000
SOURCE_SHA="855c69accf60110a801ce7116908342fbe362a056acc18f9f519515b783dfe9d"
OLD_PIN="d5e72329918810d1e5167b3db1b202c044108632"
def sha(data):return hashlib.sha256(data).hexdigest()
def source():
    for path,digest in v.FIXED.items():
        assert sha((MESH.parent/path).read_bytes())==digest
    old_data,old_info=v.source("one")
    old_obj=json.loads((MESH/"one.json").read_text())
    v.audit_fixed("one",old_info,old_obj)
    # This reruns the original exact guards, all suffix transitions,
    # all exceptional competitor comparisons, and independent fractional
    # geometry/extrema calculations in main's audit.py.
    menu=v.geometry.entries("one")
    assert len(menu)==len(set(menu))
    guard=v.audit.audit("one",menu)
    assert guard==old_info["guard"]
    file=io.StringIO()
    g,pairs=v.geometry.write(file,"one",PARAMS,B,menu)
    assert pairs==menu and len(pairs)==guard["entries"] and g.n==guard["states"]
    data=file.getvalue().encode("ascii")
    assert sha(data)==SOURCE_SHA
    denom=[]
    for pair in pairs:
        for stem in pair.split("/"):
            for j,digit in enumerate(stem):
                if digit=="3":
                    aa,bb,cc,dd=v.geometry.matrix(stem[:j])
                    assert dd>0 and 0<=bb<=dd
                    denom.append(dd)
    assert max(denom)==41475
    # Exact bound for all large-denominator competitors by the uniform
    # ceiling; exceptional stem rivals need the sharper denominator.
    eps=F(1,B);delta=F("4.312")*eps/2
    H=F(guard["ceiling"]);gap=F(guard["margin"])
    bulk=(LOW-eps)/H-1-QMAX**2*delta
    exceptional=1/(1-gap/F("4.8"))-1-max(denom)**2*delta
    far=F("0.1")-QMAX**2*delta
    assert 0<gap<F("4.8")
    assert min(bulk,exceptional,far)>SAFE
    assert F(4)<LOW-eps<HIGH+eps<F("4.312")
    # Legendre for |form|<=1.1: sqrt(T)+sqrt(T-1.1/q²)>2.2
    # since T>4 and sqrt(4-1.1)>1.7.
    assert F("1.7")**2<F(4)-F("1.1")
    # arc perturbation of z: if failure at z', |p/q-z'|<99/40
    # then |F(z)-F(z')|<=5 QMAX² radius.
    assert F("4.312")**2/4+1+SAFE<F(99,40)**2
    assert 2*F(99,40)+RADIUS<5
    assert 5*QMAX**2*RADIUS<SAFE/2
    meta=dict(params=list(PARAMS),inverse=B,main=OLD_PIN,guard=guard,
              source_sha256=sha(data),max_stem_denominator=max(denom),
              stem_cases=len(denom),qmax=QMAX,margin=str(SAFE),radius=str(RADIUS),
              bulk_slack=str(bulk),exceptional_slack=str(exceptional),far_slack=str(far),
              interval=[str(LOW),str(HIGH)])
    return data,meta
def args():
    return [str(floor((LOW-3)*v.V)),str(ceil((HIGH-3)*v.V)),str(BUDGET)]
def parse(raw,info):
    it=iter(raw.decode("ascii").splitlines())
    def row(tag,n):
        k,*item=next(it).split()
        assert k==tag and len(item)==n
        return list(map(int,item))
    stride,bits,span,keep,last=PARAMS
    table=[row("level",4) for k in range(last+2)]
    assert [x[0] for x in table]==list(range(bits,(last+2)*bits+1,bits))
    assert all(min(r[1:])>=0 for r in table)
    join=row("join",8)
    lo,hi,reached,count,visits,trials,pool,checksum=join
    assert (lo,hi)==tuple(map(int,args()[:2])) and reached>=hi and lo<hi
    assert 0<count<=BUDGET and visits>0 and trials>=0 and 0<pool<=680000
    entries=row("entries",info["guard"]["entries"]);levels=row("levels",(last+2)*bits+1)
    assert min(entries)>=0 and sum(entries)==min(sum(entries),count)==count
    assert min(levels)>=0 and sum(levels)==count
    assert next(it,None) is None
    return dict(inputs=info,stdout_sha256=sha(raw),table=table,join=join,entries=entries,levels=levels)
def controls(raw,info):
    lines=raw.decode().splitlines()
    join=lines[-3].split()
    assert join[0]=="join"
    for k,val in [(3,int(join[2])-1),(4,BUDGET+1),(1,int(join[1])+1)]:
        bad=lines.copy();word=join.copy();word[k]=str(val);bad[-3]=" ".join(word)
        try:parse(("\n".join(bad)+"\n").encode(),info)
        except AssertionError:pass
        else:raise AssertionError("negative mutation accepted")
def main():
    assert __debug__
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--recorded",action="store_true")
    parser.add_argument("--ubsan",action="store_true")
    parser.add_argument("--out",type=Path)
    n=parser.parse_args()
    data,info=source()
    if n.recorded:
        raw=(HERE/"first-replay.raw").read_bytes()
        assert not n.ubsan
    else:
        with tempfile.TemporaryDirectory() as tmp:
            exe=Path(tmp)/"replay"
            san=["-fsanitize=undefined","-fno-sanitize-recover=all"] if n.ubsan else []
            subprocess.run([os.environ.get("CXX","c++"),"-std=c++17","-O3","-Wall","-Wextra",*san,
                  str(MESH/"replay.cpp"),"-o",str(exe)],check=True)
            raw=subprocess.run([str(exe),*args()],input=data,stdout=subprocess.PIPE,check=True).stdout
    controls(raw,info)
    receipt=parse(raw,info)
    if n.out is not None:
        n.out.write_text(json.dumps(receipt,indent=2)+"\n")
    else:
        assert json.loads((HERE/"receipt.json").read_text())==receipt
        assert raw==(HERE/"first-replay.raw").read_bytes()
        print("Exact receipt, form margins, three negative controls passed.")
if __name__=="__main__":main()
