import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent.parent))
from fractions import Fraction as Q
from functools import cache
from bisect import bisect_left,bisect_right
from pathlib import Path
import sys,json
from lookup import read,cfmat
f,mask,depth,lo,hi,rr,dst=sys.argv[1:];depth=int(depth);lo,hi=Q(lo),Q(hi)
meta,L,H,A,G,S=read(f);n=len(S);B=H-L+1;T=len(A)
m=Path(mask).read_bytes();assert len(m)==n*n*B*T
R=[tuple(z.split('/')) for z in rr.split(',')]
bans=meta['forbidden'];P={w[:k]for w in bans for k in range(len(w))}
K={tuple(x):i for i,x in enumerate(meta['geometry'])}
N=len(meta["geometry"][0][-1]); J=(Q(5,19),Q(19,24))
assert all(J[0]<=1/(a+b)<=J[1] for a in (1,2,3) for b in J)
def good(w):return all(q not in w for q in bans)
def frame(w,X):
 a,b,c,d=cfmat(w)
 return sorted((a*x+b)/(c*x+d)for x in X)
@cache
def rb(w):return frame(w,J)
@cache
def phys(w):
 k=K.get((max((p for p in P if w.endswith(p)),key=len),len(w)%2,w[-N:]))
 if k is None:return None
 box,X,Y=S[k];_,_,c,d=cfmat(w)
 if not box[0]<=Q(c,d)<=box[1]:return None
 return k,frame(w,X),frame(w,Y),(1/(c*X[1]+d)**2,1/(c*X[0]+d)**2)
@cache
def words(w):
 out=[w]
 for p in out:
  if len(p)<len(w)+depth:out.extend(p+d for d in '123' if good(p+d))
 return out
grid=[b for a,b in G]
out=set()
for p,q in R:
 assert good(p) and good(q)
 groups={}
 for w in words(q):
  z=rb(w);groups.setdefault(len(w),[]).append((*z,w))
 groups={k:(v:=sorted(v0),[a for a,b,w in v],[b for a,b,w in v]) for k,v0 in groups.items()}
 assert all(b==sorted(b) for _,_,b in groups.values())
 for a in words(p):
  al,ar=rb(a);lp=phys(a)
  if lp is None:continue
  for g,Ls,Hs in groups.values():
   Lcut=bisect_left(Hs,lo-3-ar);Hcut=bisect_right(Ls,hi-3-al)
   for _,_,b in g[Lcut:Hcut]:
    if p==q and b<a:continue
    rp=phys(b)
    if rp is None:continue
    i,X,Y,U=lp;j,Z,W,V=rp
    X=tuple(3+x+z for x,z in zip(X,Z));Y=tuple(3+y+w for y,w in zip(Y,W))
    if X[0]>hi or Y[1]<lo:continue
    rat=(Q(1),Q(1)) if a==b else (V[0]/U[1],V[1]/U[0])
    k=bisect_right(grid,rat[0])-1
    candidates=[k]
    if k>0 and rat[0]==rat[1]==G[k][0]==G[k][1]:candidates.append(k-1)
    g0=i*n+j
    for k in candidates:
     if not 0<=k<B or rat[1]>G[k+1][0]:continue
     base=(g0*B+k)*T
     for t in range(T):
      x=X[1]*(1-A[t][0])+Y[1]*A[t][0]
      if x>lo: break
      if not m[base+t]:continue
      for t1 in range(t,min(T,t+4)):
       if not m[base+t1]:break
       y=X[0]*(1-A[t1][1])+Y[0]*A[t1][1]
       if y>=hi:
        out.add((lo,hi,a,b,g0,k+L,t,base+t,t1))
        break

rows=sorted(out);comps=[]
for a,b,*_ in rows:
 if comps and a<=comps[-1][1]:comps[-1][1]=max(b,comps[-1][1])
 else:comps.append([a,b])
Path(dst).write_text(json.dumps([[str(a),str(b),*rest]for a,b,*rest in rows],separators=(',',':'))+'\n')
print(json.dumps(dict(pieces=len(rows),components=len(comps),largest=[[float(a),float(b)]for a,b in sorted(comps,key=lambda r:r[0]-r[1])[:10]])))
