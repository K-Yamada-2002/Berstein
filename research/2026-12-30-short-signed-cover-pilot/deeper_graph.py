"""Short ordinary languages: complete k-history graph, macro moves, rational tail/past hulls."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import sys,json
Q=10**12
def M(w):
 a,b,c,d=1,0,0,1
 for k in map(int,w):a,b,c,d=b,a+k*b,d,c+k*d
 return a,b,c,d
def val(m,x):
 a,b,c,d=m;return (a*x+b)/(c*x+d)
def tr(m):a,b,c,d=m;return a,c,b,d
def outer(a,b):return F(a*Q//1,Q),F(-((-b*Q)//1),Q)
def legal(w,bans):return all(b not in w for b in bans)
def build(bans,m,out,extra=0):
 k=max(map(len,bans))-1+extra
 S=['2'*k]+[w for p in product('123',repeat=k) if (w:=''.join(p))!='2'*k and legal(w,bans)]
 I={w:i for i,w in enumerate(S)}
 # Prune to all-2 reachable; graph strong connectivity checked directly.
 E=[[(I[(w+d)[-k:]],d) for d in '123' if legal(w+d,bans)] for w in S]
 seen={0};todo=[0]
 for i in todo:
  for j,_ in E[i]:
   if j not in seen:seen.add(j);todo.append(j)
 assert seen==set(range(len(S)))
 for i in range(len(S)):
  seen={i};todo=[i]
  for t in todo:
   for j,_ in E[t]:
    if j not in seen:seen.add(j);todo.append(j)
  assert 0 in seen
 # Invariant future hulls, iterated directed. Full [1/4,4/5] invariant.
 B=[(F(1,4),F(4,5))]*len(S)
 for _ in range(84):
  B=[outer(min(1/(int(d)+B[j][1]) for j,d in E[i]),max(1/(int(d)+B[j][0]) for j,d in E[i])) for i in range(len(S))]
 # R from full possible k digit past context; outward padding for rounding invariance.
 R=[outer(*sorted(val(tr(M(w)),x)for x in (F(1,4),F(4,5))))for w in S]
 R=[(a-F(8,Q),b+F(8,Q))for a,b in R]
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
   print('short_'+p,*[int(x*Q) for x in (*B[i],*R[i])],len(moves[i]),file=f)
   for j,w,A in moves[i]:
    assert all(B[i][0]<=val(A,x)<=B[i][1] for x in B[j]),(i,w,'future',B[i],B[j])
    assert all(R[j][0]<=val(tr(A),x)<=R[j][1] for x in R[i]),(i,w,'past')
    print(j,w,*A,file=f)
 print(json.dumps(dict(bans=bans,k=k,macro=m,states=len(S),moves=sum(map(len,moves)),root=S[0])))
if __name__=='__main__':
 source=Path(sys.argv[1]);n=int(sys.argv[2]);m=int(sys.argv[3])
 bans=json.loads(source.read_text())[n-1]['forbidden'];build(bans,m,sys.argv[4],int(sys.argv[5]) if len(sys.argv)>5 else 0)
