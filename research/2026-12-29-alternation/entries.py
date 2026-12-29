"""An ordinary interval at the three marked thresholds and period phases."""
import argparse
import sys
from scope import HERE, F, json, matrix, prefix_check, A, B
import levels
import circles
import bridges
import short
import chain

ART = HERE.parent/"2026-12-28-projective"
sys.path.insert(0,str(ART))
import roots
import cover


def interiors(replay=False):
    t = cover.Table()
    record = json.loads((ART / "result.json").read_text())["table"]
    assert t.digest=={k:record[k] for k in ("chart","masks")}
    if replay:
        assert cover.replay(t)==record
    assert roots.background()=="6 sqrt(1495)/53"
    assert 36*1495 < (F("4.483")*53)**2
    assert t.labels[3]=="2" and t.edges[3][1]==3
    for i,e in enumerate(t.edges):
        assert t.branch(i,"2" if e[1]==3 else "12")[1]==3
    x,y = "1213213","1312313"
    (a,b), = [(l,h) for l,h,row,p,q in roots.intervals(t,x,y)
              if (row,p,q)==(1418,1,21)]
    cap,costs = roots.competitors(t,x,y)
    assert cap<F("4.483") < a < F("4.521744") < F("4.5217505") < b
    return dict(x=x,y=y,row=1418,band=[1,21],interval=[str(a),str(b)],
                competitors=len(costs), periodic=costs.count(0),
                other_bound=str(cap), table=t.digest)


def phases():
    core = B[0][::-1]+"3"+levels.U*2+A[0]
    r,l = A[1],B[1][::-1]
    assert len(r)==len(l)==12 and len(core)==44
    assert [k for k in range(12) if (r+r)[k:k+12]==l]==[2]
    assert all(r[i:]+r[:i]!=r for i in range(1,12))
    for word in [r,l]:
        a,b,c,d = matrix(word)
        assert a*d-b*c==1 and a+d==5330
    assert 2665**2-1==12**2*49321
    return dict(core=core, left=l, right=r, offset=2, residue=(len(core)+2)%12)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--table", action="store_true")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    data = dict(prefix=prefix_check(), levels=levels.verify(),
                circles=circles.compare(), phases=phases(),
                short=short.check(), long=bridges.check(), chain=chain.check(),
                interior=interiors(args.table))
    text = json.dumps(data, indent=2)+"\n"
    if args.check:
        assert text==(HERE/"checks.json").read_text()
        print("verified", "including closure" if args.table else "using the projective table")
    else:
        print(text,end="")


if __name__=="__main__":
    main()
