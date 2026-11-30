"""Trim only atoms that the same exact physical endpoint guard does not need."""
from fractions import Fraction as F
import json,sys
from pathlib import Path
from lookup import read,cfmat
base,maskfile,inchain,out=sys.argv[1:]
M,L,H,atoms,grid,fr=read(base)
P=json.loads(Path(inchain).read_text());m=Path(maskfile).read_bytes(); n=len(fr); B=H-L+1
outmask=bytearray(len(m))
def stats(p,S):
    r,lo,hi=fr[S];a,b,c,d=cfmat(p)
    assert r[0]<=F(c,d)<=r[1]
    f=lambda x:(a*x+b)/(c*x+d)
    return sorted(map(f,lo)),sorted(map(f,hi))
for u in P['chain']:
    x,y,p,q,g,k,t,i,e=u
    x,y=F(x),F(y)
    a,b=stats(p,g//n);c,d=stats(q,g%n)
    X=[3+i+j for i,j in zip(a,c)]; Y=[3+i+j for i,j in zip(b,d)]
    interp=lambda a,b,z:a*(1-z)+b*z
    left=max(w for w in range(t,e+1) if interp(X[1],Y[1],atoms[w][0])<=x)
    right=min(w for w in range(t,e+1) if interp(X[0],Y[0],atoms[w][1])>=y)
    assert t<=left<=right<=e and i==(g*B+k-L)*len(atoms)+t
    u[6:]=[left,i+left-t,right]
    for j in range(i+left-t,i+right-t+1):
        assert m[j]==1
        outmask[j]=1
    print(json.dumps(dict(root=[p,q],g=g,k=k,first=left,last=right,scope=[str(x),str(y)])))
Path(out+".chain.json").write_text(json.dumps(P,indent=2)+"\n")
Path(out+".demand.bin").write_bytes(outmask)
