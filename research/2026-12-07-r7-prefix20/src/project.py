from pathlib import Path
import numpy as np,sys,json
from hashlib import sha256
P,Q,mask,output,changed=map(Path,sys.argv[1:])
def read(s):
 p=s.with_suffix('.dat').read_text().splitlines()
 j=json.loads(s.with_suffix('.json').read_text())
 n,e,L,H,T,m=map(int,p[0].split()[1:7]);k=1+T+m+H-L+2;data=[]
 for i in range(n):
  c=k+2+int(p[k+1].split()[-1]);data.append((p[k:c],p[c:c+e]));k=c+e
 assert k==len(p) and len(j['copied_base_states'])==n
 return j,data,n,e,H-L+1,T
a,x,n,e,K,T=read(P);b,y,m,f,k,t=read(Q)
assert(e,K,T)==(f,k,t) and a['base_graph_sha256']==b['base_graph_sha256'] and a['ext']==b['ext']
A=a['additional_bans']; B=b['additional_bans']
newP={v[:i]for v in B for i in range(len(v))}
oldP={v[:i]for v in A for i in range(len(v)) if all(u not in v[:i] for u in B)}
assert oldP<=newP and all(any(w in v for w in B)for v in A)
old={tuple(p):i for i,p in enumerate(a['copied_base_states'])}
I=[old[i,max((w for w in oldP if q.endswith(w)),key=len)]for i,q in b['copied_base_states']]
C=[];d=0
for j,i in enumerate(I):
 q,r=x[i];u,v=y[j]
 assert q==u
 for j0,(row,oldrow) in enumerate(zip(v,r)):
  if j0==0:assert row.split()[1:]==oldrow.split()[1:];continue
  if row=='-1':
   if oldrow!='-1': C.append(j);d+=1
  else:
   q1,*a1=row.split();q2,*a2=oldrow.split()
   assert a1==a2 and I[int(q1)]==int(q2),(j,j0,row,oldrow)
D=np.memmap(mask,dtype=np.uint8,mode='r',shape=(n,n,K,T))
F=np.memmap(output,dtype=np.uint8,mode='w+',shape=(m,m,K,T))
c=0
for j,i in enumerate(I):
 F[j,:,:,:]=D[i,I,:,:];c+=int(np.count_nonzero(F[j,:,:,:]))
F.flush()
changed.write_text(''.join(f'{j}\n' for j in sorted(set(C))))
print(json.dumps(dict(states=m,old_states=n,removed_edges=d,changed_sides=sorted(set(C)),projected=c,parents=I),indent=2))
