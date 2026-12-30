"""Additional checks of the root and the ordinary/supplement partition.

Only the standard library is used. The successful inverse-image judgements
themselves still require the ordinary and supplemental C++ replays.
"""
from fractions import Fraction as F
from hashlib import sha256
from itertools import islice
import json
from math import isqrt
from pathlib import Path

HERE = Path(__file__).resolve().parent
BIN, ROOT, Q = 419-26, 62405, 1 << 40


def evaluate(word, x=F(0)):
    for a in reversed(word):
        x = 1/(int(a)+x)
    return x


def entry(root):
    data = [list(map(int,s.split())) for s in (root/"chart").read_bytes().splitlines()]
    assert len(data)==45 and data[0]==[42,419,208,64,Q]
    assert (1*42+32)*2*419+BIN==ROOT
    with (root/"rows").open("rb") as inp:
        runs = list(map(int,next(islice(inp,ROOT,None)).split()))
    assert len(runs)%2==0 and (22,199) in set(zip(runs[::2],runs[1::2]))

    def side(i,w):
        lo,hi,a,b,c,d = [F(k,Q) for k in data[1+i][3:]]
        assert lo<evaluate(w[::-1])<hi and len(w)%2==0
        assert evaluate(w).denominator==13 and 0<a<=b<c<=d<1
        return tuple(evaluate(w,r) for r in (a,b,c,d))

    x,X,y,Y = side(1,"111111")
    u,U,v,V = side(32,"1231")
    # The two original multipliers may move independently. The ratio
    # as well as its reciprocal must obey the restart input bounds.
    low,high = F(2999,3000), F(3001,3000)
    assert F(999,1000)<low/high and high/low<F(1001,1000)
    rho = [F(data[-2][64*k],Q) for k in (BIN,BIN+1)]
    l = low*(v-U)/(high*(Y-x))
    h = high*(V-u)/(low*(y-X))
    assert 0<rho[0]<l<h<rho[1]<1
    # Coordinates 22,199 are fractions of the physical sum range.
    # Upper bound on its left end, lower bound on its right end.
    a = (186*(X+U)+22*(Y+V))/208
    b = (9*(x+u)+199*(y+v))/208
    assert 3+a<F("4.310830494285") and 3+b>F("4.31358774637525")
    assert 3+high*a<F("4.311268") and 3+low*b>F("4.313149")
    return dict(row=ROOT,ratio=[str(l),str(h)],bounds=[str(3+a),str(3+b)],
                moved=[str(3+high*a),str(3+low*b)])


def endpoint():
    # Input two periodic tails checked separately in the height verifier.
    scale = 10**90
    r = F(87886987,19977326)
    a,b = isqrt(10*scale*scale),isqrt(165*scale*scale)
    upper = r-F(a,547324*scale)-F(b,146*scale)
    lower = r-F(a+1,547324*scale)-F(b+1,146*scale)
    old = lambda t:F(189538541392331623,43960620846921441)-F(7214418020*t,43960620846921441*scale)
    def tight(lo,hi,places):
        unit=10**places
        n=int(lo*unit)
        assert n<lo*unit<hi*unit<n+1
        return f"{n//unit}.{n%unit:0{places}d}"
    inside=F("4.311350055452570359")
    assert F("4.311268")<inside-F(1,10**18)<lower<upper<inside<old(a+1)<old(a)<F("4.312")
    return dict(lower=tight(lower,upper,62),
                gain=tight(old(a+1)-upper,old(a)-lower,40),
                percent=tight((F("4.52")-upper)*5000/21,(F("4.52")-lower)*5000/21,32),
                rounded_percent=tight((F("4.52")-inside)*5000/21,(F("4.52")-inside)*5000/21+F(1,10**48),32))


def readlist(data):
    return [tuple(map(int,row.split())) for row in data.splitlines() if row.strip()]


def tagged(holes):
    # Independent of the C++ history numbering code. A negative progress
    # index means no history requirement, always on the first side.
    base = [0,13,28,43,57,71,85]
    lengths = [2,4,4,3,3,3,1]
    cuts = {}
    for i,z,k,j,n,a,b in readlist(holes):
        assert i!=ROOT and 0<=z<208 and k in (0,1) and 0<=j<7
        assert (j==k==0 and n==-1) or 0<=n<=lengths[j]
        assert 0<=a<b<=1024
        key = (i,z,k,base[j]+n,-2)
        assert key not in cuts
        cuts[key] = a,b
    return cuts


def account(raw,log,holes,alarms):
    """Read every explicit verified cell and the last diagnostic list."""
    data = json.loads(raw)
    assert log[-1]==b"unresolved atoms"
    final = {tuple(map(int,row.split()[1:])) for row in log[:-1] if row.startswith(b"unresolved ")}
    rejected = [tuple(map(int,row.split()[1:])) for row in log if row.startswith(b"fail ")]
    assert final==set(v[:2] for v in rejected)
    assert len(final)==data["unresolved"]
    cases = rejected.copy()
    counts = []
    for stage in reversed(data["passes"]):
        assert len(final)==stage["remaining"]
        total = len(cases)
        for i,z,*values in stage["verified"]:
            assert values and (i,z) not in final
            final.add((i,z))
            for side,n,j in values:
                cases.append((i,z,side,n,j))
        counts.append([len(stage["verified"]),len(cases)-total])
    assert len(final)==data["cells"] and len(set(cases))==len(cases)
    cuts = tagged(holes)
    assert len(cuts)==data["histories"] and {r for r in cases if r[-1]==-2}==set(cuts)
    flags = {r for r in cases if r[-1]!=-2}
    assert len(flags)==data["refused"]
    todo = {(" ".join(map(str,r))+"\n").encode() for r in flags}
    with alarms.open("rb") as f:
        next(f)
        rules=int(next(f))
        for _ in range(rules):
            next(f)
        assert int(next(f))==data["flags"]
        count=0
        for row in f:
            count+=1
            assert not row.startswith(b"62405 ")
            todo.discard(row)
    assert count==data["flags"] and not todo
    return rejected,cuts,dict(passes=counts[::-1],cells=len(final),flags=len(flags),
                              obligations=len(cases),pending=len(rejected))


def check_ordinary(raw,log,holes,alarms):
    pending,before,out=account(raw,log,holes,alarms)
    assert len(pending)==4285 and len(before)==5772
    assert out["cells"]==13678 and out["flags"]==21921
    return pending,before,out


def check_change(pending,before,selected,combined):
    after=tagged(selected)
    assert before.keys()<=after.keys() and len(after)==5829
    cells=set(readlist((HERE/"cells.txt").read_bytes()))
    assert len(cells)==265
    updates=set()
    for key,span in after.items():
        if before.get(key)==span:
            continue
        assert key[:2] in cells
        if key in before:
            a,b=before[key]
            assert span[0]<=a<b<=span[1]
        updates.add(key)
    assert len(updates)==72 and len(set(pending)&updates)==8
    rows=readlist(combined)
    assert set(rows)==updates|set(pending) and len(set(rows))==len(rows)==4349
    assert len({r[:2] for r in rows})==1747
    assert sum(7 if j in (5,8) else 1 for *_,j in rows)==18971
    pack=b"".join((" ".join(map(str,r))+"\n").encode() for r in sorted(rows))
    return sha256(pack).hexdigest()


if __name__=="__main__":
    import sys
    if not __debug__:
        raise SystemExit("enable assertions")
    cache,folder,alarms,holes=map(Path,sys.argv[1:])
    rec=json.loads((HERE/"scan.json").read_bytes())
    raw=(folder/"c.raw").read_bytes()
    assert sha256(raw).hexdigest()==rec["raw_sha256"]
    pending,before,out=check_ordinary(raw,(folder/"c.log").read_bytes().splitlines(),
                                      holes.read_bytes(),alarms)
    key=check_change(pending,before,(folder/"selected").read_bytes(),(folder/"combined").read_bytes())
    print(json.dumps(dict(entry=entry(cache),endpoint=endpoint(),partition=out,
                          sorted_input=key),indent=2))
