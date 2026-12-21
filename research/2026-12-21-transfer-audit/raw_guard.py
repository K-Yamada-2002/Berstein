"""Independent exhaustive upper bound on marked cp35 heights, without greedy extrema."""
from fractions import Fraction as F
from hashlib import sha256
import json
from pathlib import Path
from sys import argv
spec=json.loads(Path("research/2026-12-20-width/maxima.json").read_text())
name=argv[1] if len(argv)>1 else "cp35"
q=F(argv[2]) if len(argv)>2 else F("4.09999")
if name == "cp35-discrete":
    data=json.loads((Path(__file__).parent/"thin-second.json").read_text())
    omit={v for w,state in data.items() if state["result"] == "safe" for v in (w,w[::-1])}
    assert len(omit)==12
    bans=tuple(w for w in spec["cp35"]["bans"] if w not in omit)
elif name in ("short13","short17"):
    bans=tuple(json.loads((Path(__file__).parent/"dim-short.json").read_text())[name]["bans"])
else:
    bans=tuple(spec[name]["bans"])
assert set(bans)=={x[::-1] for x in bans}
assert 2+2*F(4,5)<q
Q=q-3
maxlen=max(map(len,bans))
counts={}; leaves={}; tops={}; survivors=[]
def adddigit(m,k):
    a,b,c,d=m
    return b,a+k*b,d,c+k*d
def endpoints(m):
    a,b,c,d=m
    return ((b,d),(a+b,c+d)) if b*(c+d)<(a+b)*d else ((a+b,c+d),(b,d))
def walk(L,R,M,N,tail):
    sz=len(L)+len(R)
    counts[sz]=counts.get(sz,0)+1
    (l,h)=endpoints(M)
    (s,t)=endpoints(N)
    an,ad=h
    bn,bd=t
    sn,sd=an*bd+bn*ad,ad*bd
    if sn*Q.denominator<sd*Q.numerator:
        leaves[sz]=leaves.get(sz,0)+1
        tops[sz]=max(tops.get(sz,F()),F(sn,sd)+3)
        return
    if sz==40:
        survivors.append((L,R))
        return
    if len(L)<=len(R):
        for k in (1,2,3):
            p=str(k)+tail[:maxlen-1]
            if not any(p.startswith(w) for w in bans):
                walk(L+str(k),R,adddigit(M,k),N,str(k)+tail)
    else:
        for k in (1,2,3):
            p=tail[-(maxlen-1):]+str(k)
            if not any(p.endswith(w) for w in bans):
                walk(L,R+str(k),M,adddigit(N,k),tail+str(k))
walk("","",(1,0,0,1),(1,0,0,1),"3")
print(json.dumps(dict(name=name,cutoff=str(q),visited=sum(counts.values()),depth=counts,leaves=leaves,max_upper=str(max(tops.values())),survivors=survivors,language_sha256=sha256(("\n".join(bans)+"\n").encode()).hexdigest()),indent=2))
assert not survivors
