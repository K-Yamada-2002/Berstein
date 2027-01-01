from pressure import *
import scipy.sparse as sp
import scipy.sparse.linalg as la
import numpy as np
from pathlib import Path
import sys
raw,E=load(Path(sys.argv[1]));B,CE=compress(E);Q=10**12;N=len(B)
# Use only floating point to discover vector; exact inequalities determine acceptance.
for x in sys.argv[3:]:
 s=F(x);p,q=s.numerator,s.denominator
 edges=[[(j,l,r,weight(D(l),p,q,Q))for j,l,r in row]for row in CE]
 if any(z==0 for row in edges for j,l,r,z in row): print(x,'zero-weight branch',flush=True);continue
 ri=[];ci=[];val=[]
 for i,row in enumerate(edges):
  for j,l,r,z in row:ri.append(i);ci.append(j);val.append(z/Q)
 A=sp.csr_matrix((val,(ri,ci)),shape=(N,N));I=sp.eye(N,format='csr')
 try:e,V=la.eigs(A+I,k=1,which='LM',tol=1e-11,maxiter=3000,v0=np.ones(N));v=np.abs(V[:,0].real);rho=e[0].real-1
 except Exception as e: print(x,'failed',type(e).__name__,flush=True);continue
 if min(v)==0:print(x,'zero vector',flush=True);continue
 v=v/max(v);ints=[max(1,round(float(x)*10**18))for x in v]
 margins=[sum(z*ints[j]for j,l,r,z in row)-Q*ints[i]for i,row in enumerate(edges)]
 print(x,'raw',len(E),'compressed',N,'rho approximation',rho,'min exact margin',min(margins),'min vector',min(ints),flush=True)
 if min(margins)>0:
  out=dict(core=Path(sys.argv[1]).name,s=str(s),Q=Q,nodes=B,vector=ints,edges=edges)
  Path(sys.argv[2]+'-'+str(s).replace('/','_')+'.json').write_text(json.dumps(out,separators=(',',':'))+'\n')
