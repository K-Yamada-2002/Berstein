"""Generate candidate closed-cell support of physically reachable shape ratios.
K digit transitions in literal chart (zero menu restrictions need no extra digit).
The independent verifier audits paths and root shape separately."""
from fractions import Fraction as F
from pathlib import Path
import json,sys
chart,root,S,K=Path(sys.argv[1]),Path(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]);raw=list(map(int,chart.read_text().split()));N,W,D,T,Q=raw[:5]
states=[raw[5+9*i:5+9*(i+1)]for i in range(N)];extra=raw[5+9*N+W*T+1:];assert len(extra)==2*N
menus=list(zip(extra[:N],extra[N:]));hulls=[(F(x[3],Q),F(x[4],Q))for x in states]
r=json.loads(root.read_text());id=r['row'];g=id//W//2;i,j=divmod(g,N)
# root pair order from verified physical width (provided as separate states).
ri,rj=map(int,sys.argv[5:7]);assert sorted((i,j))==sorted((ri,rj))
S0=[set()for _ in range(N)];path_count=0;entry_count=0
cuts=[[F(x[3]+(x[4]-x[3])*k//S,Q)for k in range(S+1)]for x in states]
def cap(i,a,b):
 assert hulls[i][0]<=a<=b<=hulls[i][1]
 for t in range(S):
  if cuts[i][t]<=b and a<=cuts[i][t+1]:S0[i].add(t)
 for t in menus[i]:
  if t>=0:
   assert hulls[t][0]<=a<=b<=hulls[t][1]
   for k in range(S):
    if cuts[t][k]<=b and a<=cuts[t][k+1]:S0[t].add(k)
def step(x,d):a,b=x;return 1/(d+b),1/(d+a)
def walk(i,x,n,entry):
 global path_count,entry_count
 if n==0:
  cap(i,*x)
  if entry:entry_count+=1
  else:path_count+=1
  return
 for d,t in enumerate(states[i][:3],1):
  if t>=0:walk(t,step(x,d),n-1,entry)
for i,x in enumerate(hulls):walk(i,x,K,False)
for i,w in zip((ri,rj),r['pair']):
 z=F(0)
 for d in w:z=1/(int(d)+z)
 for k in range(K):walk(i,(z,z),k,True)
assert all(S0)
with open(sys.argv[7],'w') as f:
 print(N,S,file=f)
 for mask in S0:print(''.join('1'if k in mask else '0'for k in range(S)),file=f)
print(json.dumps(dict(N=N,S=S,K=K,paths=path_count,early_paths=entry_count,marked=sum(map(len,S0)),total=N*S,unmarked=N*S-sum(map(len,S0)),root_states=[ri,rj],root=r),indent=2))
