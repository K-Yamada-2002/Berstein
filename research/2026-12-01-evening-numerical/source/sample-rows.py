"""Risk-stratified matched sample; never substitute for all-row closure."""
from pathlib import Path
from random import Random
import sys,json
def decode(path):
    d=Path(path).read_text().splitlines();_,n,e,lo,hi,t,p,*_=d[0].split()
    n,e,lo,hi,t,p=map(int,(n,e,lo,hi,t,p))
    off=1+t+p+hi-lo+2;S=[]
    for i in range(n):
        width=int(d[off+1].split()[-1]);off+=2+width
        S.append(d[off:off+e]);off+=e
    assert off==len(d)
    return n,e,lo,hi,t,S
o,n0,seed,out=sys.argv[1:5]
n,e,l,h,t,S=decode(o);N,E,L,H,T,Z=decode(n0);assert (n,e,l,h,t)==(N,E,L,H,T)
d=[sum(y=='-1' and x!='-1' for x,y in zip(a,b))for a,b in zip(S,Z)]
r=Random(12012200);B=h-l+1;A=Path(seed).read_bytes()
rows=[];pick=bytearray(len(A))
for limb in (1,2,3):
    L0=L+20 if limb==1 else -40 if limb==2 else 52
    H0=-52 if limb==1 else 40 if limb==2 else H-20
    g=[(i*n+j,d[i]+d[j]) for i in range(n) for j in range(n) if d[i]+d[j]>0]
    g.sort(key=lambda x:-x[1]);g=g[:280]
    for cycle in range(90):
        for _ in range(10000):
            f,z=r.choice(g);k=r.randint(L0,H0);b=r.randrange(t)
            off=(f*B+k-L)*t+b
            if not A[off] or pick[off]:continue
            rows.append([f,k,b,z]);pick[off]=1
            break
        else:raise RuntimeError("no sample")
Path(out+'.bin').write_bytes(pick)
Path(out+'.json').write_text(json.dumps(rows)+'\n')
