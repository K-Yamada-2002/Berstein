"""Auxiliary old-hull graph: new suffix restriction, old exact geometry.
The old hulls are enclosing intervals, not asserted to be the new true
convex hulls. Every new edge maps to an old edge (including explicit
zero-digit 23 restrictions). Old hull nesting is inherited. Local
closure is still replayed on the new transition graph.
"""
from pathlib import Path
from fractions import Fraction as F
import json,sys
p=Path(sys.argv[1]).resolve();out=Path(sys.argv[2]).resolve();out.mkdir(parents=True,exist_ok=True)
def read(path):
 lines=Path(path).read_text().splitlines();N,W,D,T,Q=map(int,lines[0].split());st=[list(map(int,l.split()))for l in lines[1:N+1]];cuts=list(map(int,lines[N+1].split()));P=list(map(int,lines[N+2].split()));assert len(lines)==N+3 and len(P)==N
 partial={j for j in P if j>=0};ordinary=N-len(partial);assert partial==set(range(ordinary,N));return st,P,cuts,(N,W,D,T,Q),ordinary
O,OP,cuts0,h0,no=read(p/'old.chart');E,P,cuts1,h1,ne=read(p/'chart');assert cuts0==cuts1 and h0[1:]==h1[1:];Q=h0[-1];M=json.load(open(p/'map.json'));m=[]
for i in range(ne):
 j=list(map(int,M[str(i)]));assert len(j)==1 and j[0]<no;m.append(j[0])
new=[];part=[-1]*ne
for i,j in enumerate(m):
 e=E[i];o=O[j];assert o[3]<=e[3]<e[4]<=o[4]
 for k,t in enumerate(e[:3]):
  if t>=0:assert t<ne and m[t]==o[k],(i,j,k,t,o[k],m[t])
 new.append(e[:5]+o[5:])
keys={};parents={}
for i in range(ne):
 if P[i]<0:continue
 j=m[i];oldp=OP[j];assert oldp>=no
 edges=tuple(E[P[i]][:3]);assert edges[0]<0 and min(edges[1:])>=0
 assert all(t<0 or m[t]==O[oldp][k]for k,t in enumerate(edges))
 key=(oldp,edges)
 if key not in keys:
  keys[key]=len(new);m.append(oldp);new.append(list(edges)+E[i][3:5]+O[oldp][5:]);part.append(-1);parents[keys[key]]=[]
 k=keys[key];part[i]=k;parents[k].append(i);new[k][3]=min(new[k][3],E[i][3]);new[k][4]=max(new[k][4],E[i][4]);assert O[oldp][3]<=new[k][3]<new[k][4]<=O[oldp][4]
N=len(new);assert N==len(m)==len(part);checks=0
for i,s in enumerate(new):
 assert s[5:]==O[m[i]][5:];assert O[m[i]][3]<=s[3]<s[4]<=O[m[i]][4]
 l,h=F(s[3],Q),F(s[4],Q)
 for d,t in enumerate(s[:3],1):
  if t>=0:
   assert O[m[i]][d-1]==m[t];z=new[t];assert F(z[3],Q)<=1/(d+h)<=1/(d+l)<=F(z[4],Q);checks+=1
 if part[i]>=0:
  j=part[i];assert OP[m[i]]==m[j] and part[j]<0 and new[j][3]<=s[3]<s[4]<=new[j][4];checks+=1
W,D,T=h0[1:4]
with(open(out/'chart','w'))as f:
 print(N,W,D,T,Q,file=f)
 for s in new:print(*s,file=f)
 print(*cuts0,file=f);print(*part,file=f)
(out/'geometry').write_text(str(N)+'\n'+''.join(''.join('1'if x>=0 else'0'for x in O[j][:3])+'\n'for j in m));(out/'empty.rows').write_bytes(b'\n'*(2*N*N*W))
oldrows=(p/'old.rows').read_text().splitlines();assert len(oldrows)==2*len(O)**2*W
atoms=0
with(open(out/'rows','w'))as f:
 for i in range(N):
  for j in range(N):
   for s in range(2):
    for k in range(W):
     l=oldrows[(2*(m[i]*len(O)+m[j])+s)*W+k];f.write(l+'\n');v=list(map(int,l.split()));atoms+=sum(b-a for a,b in zip(v[::2],v[1::2]))
binding=json.load(open(p/'binding.json'));i,j=binding['states'];k=binding['ratio_bin'];a=binding['atom'];r=(2*(i*N+j))*W+k
assert m[i]==16 and m[j]==7 and new[i][5:]==E[i][5:] and new[j][5:]==E[j][5:];l=oldrows[(2*(m[i]*len(O)+m[j]))*W+k];v=list(map(int,l.split()));assert any(x<=a<y for x,y in zip(v[::2],v[1::2]));binding['N']=N;binding['row']=r;binding['scope']='conditional root under old auxiliary hulls; not proved'
(out/'binding.json').write_text(json.dumps(binding,indent=2)+'\n');(out/'map.json').write_text(json.dumps({'old_map':m,'partial_parents':parents,'ordinary':ne},indent=2)+'\n')
print(json.dumps({'ordinary':ne,'old_ordinary':no,'partial':N-ne,'N':N,'mapped_edges_and_restrictions':checks,'rows':2*N*N*W,'copied_atoms':atoms,'row':r,'atom':a,'root_old_row':(2*(m[i]*len(O)+m[j]))*W+k,'guard':binding['guard'],'scope':'candidate table; not certified'}))
