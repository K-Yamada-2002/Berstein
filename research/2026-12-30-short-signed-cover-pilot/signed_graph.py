"""Explicit signed nearest-integer history graph, integer hulls and macro products."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import sys,json
Q=10**12
DS=dict(A=(2,1),B=(3,1),C=(3,-1),D=(4,1),E=(4,-1))
J=(F('.224'),F('.45'));P=(F('-.382'),F('.619'))
def M(w):
 a,b,c,d=1,0,0,1
 for t in w:
  k,e=DS[t];a,b,c,d=e*b,a+k*b,e*d,c+k*d
 return a,b,c,d
def val(m,x):
 a,b,c,d=m;assert c*x+d>0;return (a*x+b)/(c*x+d)
def tr(m):a,b,c,d=m;return a,c,b,d
def outer(a,b):return F(a*Q//1,Q),F(-((-b*Q)//1),Q)
def legal(w,bans):return all(b not in w for b in bans)
def build(bans,m,out):
 k=max(map(len,bans))-1
 S=['A'*k]+[w for p in product(DS,repeat=k) if (w:=''.join(p))!='A'*k and legal(w,bans)]
 I={w:i for i,w in enumerate(S)}
 E=[[(I[(w+d)[-k:] if k else ''],d) for d in DS if legal(w+d,bans)] for w in S]
 seen={0};todo=[0]
 for i in todo:
  for j,_ in E[i]:
   if j not in seen:seen.add(j);todo.append(j)
 # only keep SCC reached from and returning to all-2
 back=[[]for _ in S]
 for i,edges in enumerate(E):
  for j,d in edges:back[j].append((i,d))
 revseen={0};todo=[0]
 for i in todo:
  for j,_ in back[i]:
   if j not in revseen:revseen.add(j);todo.append(j)
 live=seen&revseen
 inv={j:i for i,j in enumerate(sorted(live))}
 S=[S[i] for i in sorted(live)]
 E=[[(inv[j],d) for j,d in E[i] if j in live]for i in sorted(live)]
 back=[[]for _ in S]
 for i,edges in enumerate(E):
  for j,d in edges:back[j].append((i,d))
 FWD=[J]*len(S);REV=[P]*len(S)
 for _ in range(84):
  def upd(old,edges,transpose):
   ans=[]
   for row in edges:
    r=[val(tr(M(d))if transpose else M(d),x) for j,d in row for x in old[j]]
    ans.append(outer(min(r),max(r)))
   return ans
  FWD=upd(FWD,E,False);REV=upd(REV,back,True)
 moves=[]
 for i in range(len(S)):
  this=[];stack=[(i,'')]
  while stack:
   j,w=stack.pop()
   if w:this.append((j,w,M(w)))
   if len(w)<m:
    for t,d in E[j]:stack.append((t,w+d))
  moves.append(sorted(this,key=lambda x:(len(x[1]),x[1])))
 with open(out,'w') as f:
  print(len(S),Q,file=f)
  for i,p in enumerate(S):
   print('signed_'+(p or 'empty'),*[int(x*Q) for x in (*FWD[i],*REV[i])],len(moves[i]),file=f)
   for j,w,A in moves[i]:
    assert abs(A[0]*A[3]-A[1]*A[2])==1
    assert all(FWD[i][0]<=val(A,x)<=FWD[i][1] for x in FWD[j]),(i,w,'future',FWD[i],FWD[j])
    assert all(REV[j][0]<=val(tr(A),x)<=REV[j][1] for x in REV[i]),(i,w,'past')
    print(j,w,*A,file=f)
 print(json.dumps(dict(bans=bans,k=k,macro=m,states=len(S),moves=sum(map(len,moves)),root=S[0])))
if __name__=='__main__':
 source=Path(sys.argv[1]);n=int(sys.argv[2]);m=int(sys.argv[3])
 bans=json.loads(source.read_text())[n-1]['forbidden'];build(bans,m,sys.argv[4])
