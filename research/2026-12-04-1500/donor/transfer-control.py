from pathlib import Path
from collections import defaultdict
from json import loads,dumps
import sys
class Data:
 def __init__(self,f):
  self.m=loads(Path(f+'.json').read_text()); rows=Path(f+'.dat').read_text().splitlines()
  n,e,L,H,T,P=map(int,rows[0].split()[1:7]);self.n=n;self.L=L;self.H=H;self.T=T
  self.preamble=rows[1:1+T+P+H-L+2]
  self.shape=[];self.edge=[]
  j=1+T+P+H-L+2
  for i in range(n):
   k=j+2+int(rows[j+1].split()[-1]);self.shape.append(rows[j:k]);self.edge.append([tuple(map(int,z.split()))for z in rows[k:k+e]])
   j=k+e
  assert j==len(rows)
 def idx(self,g,k,t):return (g*(self.H-self.L+1)+k-self.L)*self.T+t
A=Data('base/candidate');B=Data(sys.argv[1])
oldbits=Path('base/adopted.bin').read_bytes()
assert A.m['ext']==B.m['ext'] and A.preamble==B.preamble and A.L==B.L and A.H==B.H and A.T==B.T
X={tuple(x):i for i,x in enumerate(A.m['copied_base_states'])}
pfx=sorted({w[:i]for w in A.m['additional_bans']for i in range(len(w))},key=lambda w:(-len(w),w))
N=[X[(a,next(p for p in pfx if q.endswith(p)))]for a,q in B.m['copied_base_states']]
P=defaultdict(list)
for i,a in enumerate(N):
 P[a].append(i)
 assert B.shape[i]==A.shape[a]
 for x,y in zip(B.edge[i],A.edge[a]):
  if x[0]>=0:
   assert x[1:]==y[1:] and N[x[0]]==y[0]
def pair(g,n):return g//n,g%n
def Aidx(g,k,t):return A.idx(g,k,t)
count=dict(base_paths=0,copied_rows=0,passing_rows=0,passing_base_paths=0,root_copies=0,root_pass=0)
roots=[]
for line in Path('donor/transcript.ndjson').read_text().splitlines():
 assert line.startswith('CERT ')
 g,k,t,path=loads(line[5:]); a,b=pair(g,A.n)
 assert oldbits[Aidx(g,k,t)]==1
 count['base_paths']+=1
 passed=False
 for i in P[a]:
  for j in P[b]:
   count['copied_rows']+=1; ok=True
   isroot=(g,k,t) in [(2067,-3,14),(2067,-3,15)]
   if isroot:count['root_copies']+=1
   for u,v,l,r,k0,k1 in path:
    old_l,old_r=A.edge[a][u][0],A.edge[b][v][0]
    new_l,new_r=B.edge[i][u][0],B.edge[j][v][0]
    if new_l<0 or new_r<0:ok=False;break
    assert (N[new_l],N[new_r])==(old_l,old_r)
    assert all(oldbits[Aidx(old_l*A.n+old_r,z,t0)] for z in range(k0,k1+1)for t0 in range(l,r))
   if isroot:roots.append([i,j,t,ok])
   if ok:
    count['passing_rows']+=1;passed=True
    if isroot:count['root_pass']+=1
 if passed:count['passing_base_paths']+=1
print(dumps(dict(source=A.n,destination=B.n,count=count,root_path_rows=roots)))
