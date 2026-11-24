from fractions import Fraction as Q
from hashlib import sha256
from pathlib import Path
import json, sys
def cf(w,t):
    for d in w[::-1]: t=1/(int(d)+t)
    return t
def hull(w):
    return sorted(cf(w,t) for t in (Q(1,4),Q(4,5)))
def greedy(w,lower):
    state=w[-2:]; out=""
    for j in range(70):
        ds=[d for d in "123" if not (state+d).endswith("313")]
        x=ds[-1] if lower==(j%2==0) else ds[0]
        out+=x
        state=(state+x)[-2:]
    return hull(out)
def pars(w):
    assert set(w)<={"1","2","3"} and len(w)>=4 and "313" not in w
    s=next(x for x in ("31","3","") if w.endswith(x))
    idx=m["keys"].index([list(map(int,s)),len(w)%2,list(map(int,w[-2:]))])
    rr=cf(w[::-1],Q(0))
    assert hull(w[-2:][::-1])[0]<=rr<=hull(w[-2:][::-1])[1]
    tlo=greedy(w,len(w)%2==0)
    thi=greedy(w,len(w)%2==1)
    return idx,sorted(cf(w,t) for t in tlo),sorted(cf(w,t) for t in thi),[rr.denominator*(1+rr*t) for t in tlo]
D,M,V,R=map(Path,sys.argv[1:])
m=json.loads(M.read_text());v=V.read_bytes();d=json.loads(R.read_text());tot=d["denominator"]
assert tot==10**14 and m["language"]=="313" and len(m["keys"])==18
for k,F in [("datHash",D),("metaHash",M),("maskHash",V)]: assert d[k]==sha256(F.read_bytes()).hexdigest()
last=Q(d["seam"],tot); prior=last
for row in d["chain"]:
    L,R=row["a"],row["b"]
    a,xl,xh,X=pars(L);b,yl,yh,Y=pars(R)
    g,k,t=row["g"],row["k"],row["type"]
    assert g==18*a+b and -140<=k<=140 and 0<=t<=31
    assert Q(51,50)**k<=(X[0]/Y[1])**2<=(X[1]/Y[0])**2<=Q(51,50)**(k+1)
    def at(g,k,t): return (g*281+k+140)*32+t
    offs=[at(g,k,t),at(b*18+a,-k-1,t)]
    assert offs==[row["normal"],row["reflected"]] and row["use"] in offs and v[row["use"]]==1
    A,B=(Q(0),Q(1)) if t==0 else (Q(t-1,32),Q(t+1,32))
    low=Q(3)+(1-A)*(xl[1]+yl[1])+A*(xh[1]+yh[1])
    high=Q(3)+(1-B)*(xl[0]+yl[0])+B*(xh[0]+yh[0])
    lo,hi=Q(row["l"],tot),Q(row["r"],tot)
    assert low<=lo<prior<=hi<=high
    w=L[::-1]+"3"+R
    poss={j+s for j in range(len(w)-2) if w[j:j+3]=="313" for s in (0,2)}-{len(L)}
    cap=max([Q(447213595499958,10**14)]+[Q(3)+hull(w[:j][::-1])[1]+hull(w[j+1:])[1] for j in poss])
    assert cap<lo
    prior=lo
assert prior==Q(d["edge"],tot)
print(json.dumps({"verified_shape_overlap_rows":len(d["chain"]),"condition":"full closure not verified","edge":d["edge"],"seam":d["seam"]}))
