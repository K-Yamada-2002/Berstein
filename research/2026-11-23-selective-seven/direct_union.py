"""Check concrete 1211 / 3 / 1311 band union; no claim of mask closure."""
from fractions import Fraction as Q
from hashlib import sha256
from pathlib import Path
from sys import argv,flags
import json
assert not flags.optimize
dat,meta,mask=map(Path,argv[1:])
assert sha256(dat.read_bytes()).hexdigest()=="94c82399b9ac687f9c05264cee5f43214bdb4b0fa9c4261887ae9328b70c8830"
m=json.loads(meta.read_text())
bad=("31313","13131","31213","1212131","1312121")
assert m["language"]==",".join(bad) and m["base"]=="51/50" and m["grid"]==32
assert (m["low"],m["high"],len(m["keys"]))==(-140,140,44)
P={w[:k] for w in bad for k in range(len(w))}
def ok(w):return not any(s in w for s in bad)
def stat(w):return max((s for s in P if w.endswith(s)),key=len)
def key(w):return [list(map(int,stat(w))),len(w)%2,list(map(int,w[-2:]))]
def cf(w,t):
    for d in reversed(w):t=1/(int(d)+t)
    return t
def extreme(w,minimum):
    a=w;side=""
    for j in range(64):
        d=[d for d in "123" if ok(a+d)]
        assert "2" in d
        d=d[-1] if minimum==(j%2==0) else d[0]
        side+=d;a=(a+d)[-6:]
    enclosure=sorted(cf(side,t) for t in (Q(0),Q(1)))
    return enclosure,sorted(cf(w,t) for t in enclosure)
def arm(w):
    index=m["keys"].index(key(w))
    p=cf(w[::-1],Q(0))
    prototype="".join(map(str,m["prototypes"][index]))
    assert stat(prototype)==stat(w)
    a,b=sorted(cf(w[-max(2,len(stat(w))):][::-1],r) for r in (Q(1,4),Q(4,5)))
    assert a<=p<=b and len(w)%2==0
    extremal,l=extreme(w,True)
    _,u=extreme(w,False)
    return index,l,u,[p.denominator*(1+p*r) for r in extremal]
a,al,ah,A=arm("1211"); b,bl,bh,B=arm("1311")
g=a*44+b; mirror=b*44+a;k=-26
assert g==990 and m["root"]==(g*281+k+140)
assert Q(51,50)**k<(A[0]/B[1])**2<=(A[1]/B[0])**2<Q(51,50)**(k+1)
v=mask.read_bytes();assert len(v)==44*44*281*32 and set(v)<={0,1}
i=((g*281+k+140)*32); j=((mirror*281-k-1+140)*32)
used=[t for t in range(32) if v[i+t] or v[j+t]]
spans=sorted((t-1,t+1) if t else (0,32) for t in used)
merged=[]
for l,h in spans:
    if merged and l<=merged[-1][1]: merged[-1][1]=max(merged[-1][1],h)
    else: merged.append([l,h])
def endpoint(t,upper):
    return 3+sum((32-t)*low[upper]+t*high[upper] for low,high in ((al,ah),(bl,bh)))/32
def dec(n):
    return f"{n//10**8}.{n%10**8:08d}"
cap=Q(450527928,10**8) # strictly above sharp_noncentral.py bound
out=[]
for l,h in merged:
    lo,hi=(10**8*max(cap,endpoint(l,True))).__ceil__(),(10**8*endpoint(h,False)).__floor__()
    if lo<hi:
        out.append([dec(lo),dec(hi)])
print(json.dumps({"used_types":used,"exact_joined_band_knots":merged,"conditional_inward_intervals":out,"mask_sha256":sha256(v).hexdigest(),"requires_separate_closure_audit":True}))
