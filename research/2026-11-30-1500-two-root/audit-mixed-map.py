"""Independent structural comparison of a mixed input to individually audited charts."""
from pathlib import Path
import json,sys
from collections import Counter
def parse(name):
 m=json.loads(Path(name+'.json').read_text())
 I=iter(Path(name+'.dat').read_text().split())
 assert next(I)=='FREIMAN_DYADIC_GRAPH_V1'
 t=lambda: int(next(I))
 read=lambda n:tuple(t() for _ in range(n))
 S,E,L,H,T,P,rt=read(7)
 bands=tuple(read(2) for _ in range(T))
 moves=[read(3) for _ in range(P)]
 assert len(moves)==len(set(moves))
 grid=tuple(read(2) for _ in range(H-L+2))
 states=[];edges=[]
 for s in range(S):
  wd=read(2);par,rlo,rhi,anc,n=read(5); tails=tuple(read(2) for _ in range(n))
  states.append((wd,par,rlo,rhi,anc,tails))
  X=[]
  for j in range(E):
   u=t()
   X.append(None if u==-1 else (u,*read(10)))
  edges.append(X)
 assert next(I,None) is None and len(m['ext'])==E and len(m['geometry'])==S
 return m,states,edges,grid,bands,moves,(L,H)
A,B,MM=map(parse,sys.argv[1:4])
M,s,e,g,b,p,lims=MM
assert all(Q[4]==b for Q in [A,B])
assert all(Q[6][0]>=lims[0] and Q[6][1]<=lims[1] and g[Q[6][0]-lims[0]:Q[6][1]-lims[0]+2]==Q[3] for Q in (A,B))
assert M['languages']==[A[0]['forbidden'],B[0]['forbidden']]
assert M['geometry']==A[0]['geometry']+B[0]['geometry']
q,Mext=M['state_block'],M['ext']
assert q==[0,len(A[1]),len(A[1])+len(B[1])] and len(set(Mext))==len(Mext)
assert s==A[1]+B[1]
allMoves=set();valid=0;clipped_tags=0
for off,pure in [(0,A),(q[1],B)]:
 m0,s0,e0,_,_,p0,_=pure; es=m0['ext']; eix={v:i for i,v in enumerate(es)}
 allMoves|={(Mext.index(es[i]),Mext.index(es[j]),k) for i,j,k in p0}
 for x in range(len(s0)):
  for pos,label in enumerate(Mext):
   i=eix.get(label); got=e[off+x][pos]; wanted=None if i is None else e0[x][i]
   if wanted is None:
    assert got is None
   else:
    assert got is not None and got==(off+wanted[0],wanted[1],0,*wanted[3:])
    assert off<=got[0]<off+len(s0)
    valid+=1;clipped_tags+=wanted[2]!=0
assert set(p)==allMoves
if len(sys.argv)>4:
 data=Path(sys.argv[4]).read_bytes()
 L,H=lims; C=(H-L+1)*len(b)
 assert len(data)==len(s)**2*C
 for left in range(len(s)):
  for right in range(len(s)):
   v=data[(left*len(s)+right)*C:(left*len(s)+right+1)*C]
   assert set(v)<={0,1}
   if not (left<q[1]<=right): assert not any(v)
print(json.dumps(dict(states=len(s),mapped_edges=valid,disabled_tags=clipped_tags,paired_extension_rules=len(p),closed_family_replayed=False)))
