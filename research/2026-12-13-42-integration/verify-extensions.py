"""Replay improved projection parameters using the same finite-level verifier."""
import argparse
import json
import os
from pathlib import Path
import runpy
import shutil
import subprocess
import sys
import tempfile

HERE=Path(__file__).resolve().parent
BANDS=HERE.parent/"2026-12-13-moving-bands"
ANGULAR=HERE.parent/"2026-12-13-angular-slices"
sys.path.insert(0,str(ANGULAR))
import returns as r
m=runpy.run_path(str(BANDS/"verify.py"))
P=r.P
cases=(
    (2*10**14, 5000, 236420980436,236440180436),
    (10**11, 20000, 233624230669,280000000000),
)


def wider_returns():
    low,high,w=cases[1][2],cases[1][3],cases[1][1]
    old_window=r.WINDOWS[11]
    try:
        r.WINDOWS[11]=(low,high,w)
        r.initial_checks()
        proof=[]
        for n,radius in [(26,r.Q(2304,10**26)),(27,r.Q(935,10**25))]:
            gains=[]
            for word in (HERE/f"wider{n}.txt").read_text().splitlines():
                a,b,c,d=r.read_word(word,r.box(0),r.terminals(11),True)
                c,d=a+2*c,b+2*d
                gains.append((((r.B0*c+d)/r.DEN1)**2,((r.B1*c+d)/r.DEN0)**2))
            assert len(gains)==n
            for (a,b),(c,d) in zip(gains,gains[1:]):
                assert b<c and high*a>=low*d
            assert low*r.R1*gains[0][1]<=high*gains[-1][0]
            assert radius*r.UNIT*gains[0][1]<=high
            # Minimum number for coverage by bands of this logarithmic width.
            assert high**25<r.R0*low**25 and high**26>r.R1*low**26
            proof.append(dict(pairs=n,radius=str(radius)))
        return proof
    finally:
        r.WINDOWS[11]=old_window


def verify(levels):
    assert sys.byteorder=="little"
    route=r.verify()
    wider=wider_returns()
    graph=m["geometry"]()
    rival=m["guards"]()["11/11"]
    assert r.Q(rival)==r.Q("4.19761")
    subprocess.run(["patch","-s","-o","coupled.cpp",BANDS/"project.cpp"],
                   input=(ANGULAR/"coupled.patch").read_bytes(),check=True)
    source=Path("coupled.cpp").read_text()
    for before,after in (("B<=100000000000000LL","B<=200000000000000LL"),
                         ("count>1850000","count>4000000"),
                         ("pool.size()>1300000","pool.size()>2400000")):
        assert source.count(before)==1
        source=source.replace(before,after)
    Path("stronger.cpp").write_text(source)
    run=m["run"]
    cc=os.environ.get("CXX","c++")
    for name in ("check","find","stronger"):
        src=Path("stronger.cpp") if name=="stronger" else BANDS/(name+".cpp")
        run(cc,"-O3","-std=c++17","-I",m["SRC"],"-I",BANDS,src,"-o",name)
    if levels is None:
        count=len(m["integers"]("./find","graph.dat","cuts2","54","levels"))
        assert count>=52 and Path("levels").stat().st_size==(count+1)*26**2*155*8
    else:
        shutil.copyfile(levels,"levels")
    digest=m["digest"]("levels")
    fixed=json.loads(run("./check","graph.dat","cuts2","levels"))
    assert fixed["failures"]==0 and fixed["rows"]>0
    proofs=[]
    for B,w,L,H in cases:
        assert 0<L<H<=r.UNIT//1000 and 0<w<=r.UNIT//100000
        assert 0<P-w<P+w<r.UNIT//2
        Path("angles").write_text(f"{P-w} {P+w}\n")
        z=m["integers"]("./stronger","graph.dat","levels",str(B),"angles","0",str(L),str(H))
        assert [v[0] for v in z]==[1,-1]
        assert all(len(v)==7 and 0<v[1]<=4*10**6 and 0<=v[3]<=v[4]<=52 for v in z)
        proofs.append(dict(B=B,angle=[P-w,P+w],window=[L,H],runs=z))
    assert m["digest"]("levels")==digest
    return dict(graph=graph,noncentral=rival,table_sha256=digest,
                fixed_check=fixed,returns=route,wide_return=wider,projections=proofs)


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    os.environ.pop("PYTHONOPTIMIZE",None)
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--levels",type=Path)
    opt=cli.parse_args()
    if opt.levels is not None:
        opt.levels=opt.levels.resolve(strict=True)
    with tempfile.TemporaryDirectory() as work:
        os.chdir(work)
        print(json.dumps(verify(opt.levels),indent=2))
