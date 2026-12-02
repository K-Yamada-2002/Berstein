"""Prove what changed, and mark every adopted parent that might have lost a witness."""
from pathlib import Path
from itertools import product
from hashlib import sha256
import json,sys,numpy as np
old,new,mask,out=sys.argv[1:]
def load(stem):
 r=Path(stem+'.dat').read_text().splitlines()
 _,n,e,l,h,k,p,z=r[0].split();n,e,l,h,k,p,z=map(int,(n,e,l,h,k,p,z))
 j=1+k;M=json.loads(Path(stem+'.json').read_text());X=M['ext']
 assert len(X)==e and len(set(X))==e
 suite={(X[a],X[b],c)for a,b,c in (map(int,d.split())for d in r[j:j+p])};j+=p
 assert len(suite)==p
 g=r[j:j+h-l+2];j+=h-l+2
 S=[]
 for i in range(n):
  w=r[j];sign,rl,rh,key,u=map(int,r[j+1].split());ts=r[j+2:j+2+u];j+=u+2
  movements={}
  for a,x in enumerate(X):
   q=list(map(int,r[j+a].split()))
   if q[0]==-1:continue
   # Replace local endpoint IDs with the exact same interval boxes.
   movements[x]=(*q[:-2],ts[q[-2]],ts[q[-1]])
  j+=e; S.append((w,sign,rl,rh,ts[key],movements))
 assert j==len(r)
 return (n,l,h,k,M['geometry'],r[1:1+k],g,suite,S)
n,l,h,k,keys,t,g,p,S=load(old)
m,z,w,c,ky,tt,gg,pp,SS=load(new)
assert (n,l,h,k,keys,t,g)==(m,z,w,c,ky,tt,gg) and p<=pp
changed=[]
for i,(x,y) in enumerate(zip(S,SS)):
 assert x[:-1]==y[:-1]
 u,v=x[-1],y[-1]
 if any(a not in v for a in u):changed.append(i)
 for a in u.keys()&v.keys():
  assert u[a]==v[a],(i,a)
A=np.fromfile(mask,dtype='u1').reshape(n,n,h-l+1,k)
assert int(A.sum())==23754172
I=np.zeros(n,dtype=bool);I[changed]=True;B=A.copy()
B[~(I[:,None]|I[None,:])]=0
B.tofile(out+'.bin')
f=[i*n+j for i,j in product(range(n),repeat=2)if I[i] or I[j]]
print(json.dumps(dict(changed_sides=changed,affected_geometries=len(f),affected_adopted=int(B.sum()),full_adopted=int(A.sum()),unchanged_minimum=int(A.sum()-B.sum()),new_pairs=len(pp-p),geometry_indices=f)))
