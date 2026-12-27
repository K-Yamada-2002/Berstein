from pathlib import Path
from fractions import Fraction as F
import json,hashlib,sys
a=Path(sys.argv[1]).resolve();p=Path(sys.argv[2]).resolve();defn=json.load(open(p/'map.json'));m=defn['old_map'];ne=defn['ordinary']
def read(path):
 f=Path(path).read_text().splitlines();N,W,D,T,Q=map(int,f[0].split());a=[list(map(int,l.split()))for l in f[1:N+1]];c=list(map(int,f[N+1].split()));z=list(map(int,f[N+2].split()));return (N,W,D,T,Q),a,c,z
hc,O,cut0,Z=read(a/'old.chart');hn,A,cut1,P=read(p/'chart');he,E,cut2,EP=read(a/'chart');N,W,D,T,Q=hn;assert hc[1:]==hn[1:]==he[1:] and cut0==cut1==cut2 and len(m)==N
geom=(p/'geometry').read_text().splitlines();assert int(geom[0])==N
edges=restr=ghosts=0
for i,s in enumerate(A):
 o=O[m[i]];assert s[5:]==o[5:];assert o[3]<=s[3]<s[4]<=o[4]
 assert geom[i+1]==''.join('1'if x>=0 else'0'for x in o[:3]);ghosts+=sum(x<0<=y for x,y in zip(s[:3],o[:3]))
 if i<ne:assert s[:5]==E[i][:5]
 l,h=F(s[3],Q),F(s[4],Q)
 for d,t in enumerate(s[:3],1):
  if t>=0:
   assert m[t]==o[d-1] and F(A[t][3],Q)<=F(1,d+h)<=F(1,d+l)<=F(A[t][4],Q);edges+=1
 if P[i]>=0:
  t=P[i];assert m[t]==Z[m[i]] and i<ne<=t and P[t]<0
  assert A[t][3]<=s[3]<s[4]<=A[t][4];assert A[t][:3]==E[EP[i]][:3]
  restr+=1
# Source exact row copies at same resolution. Distinguish unproved rows
# from merely candidate old masks. Old endpoint geometry can be reused only
# as an enclosing hull; missing old digit branches remain forbidden.
old=(a/'old.rows').read_text().splitlines();assert len(old)==2*hc[0]**2*W
atoms=0;rows=0
with (p/'rows').open()as f:
 for i in range(N):
  for j in range(N):
   for s in range(2):
    for k in range(W):
     l=f.readline();assert l and l.strip()==old[(2*(m[i]*hc[0]+m[j])+s)*W+k].strip();v=list(map(int,l.split()));assert len(v)%2==0
     assert all(a<b for a,b in zip(v[::2],v[1::2])) and all(v[t]<v[t+1]for t in range(len(v)-1)) and (not v or 0<=v[0]<v[-1]<=D)
     atoms+=sum(b-a for a,b in zip(v[::2],v[1::2]));rows+=1
 assert f.readline()==''
q=json.load(open(p/'binding.json'));i,j=q['states'];assert A[i][5:]==E[i][5:] and A[j][5:]==E[j][5:]
print(json.dumps({'states':N,'mapped_positive_edges':edges,'mapped_zero_restrictions':restr,'ghost_geometry_digits':ghosts,'exact_copied_rows':rows,'copied_atoms':atoms,'root_same_hulls':True,'status':'PASS conditional geometry and table copy; no closure claim'}))
