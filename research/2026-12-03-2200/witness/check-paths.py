"""Pure rational replay of proposed ordered overlap paths.
Search and tags are not trusted here beyond the separately audited graph semantics.
"""
from pathlib import Path
from fractions import Fraction as F
from itertools import product
import argparse,json
D=1<<48
def box(X):
 V=list(X)
 return min(V),max(V)
def mul(A,B):return box(a*b for a,b in product(A,B))
def read(filename):
 t=iter(Path(filename).read_text().split())
 assert next(t)=='FREIMAN_DYADIC_GRAPH_V1'
 N,E,L,H,T,P,K=map(int,[next(t)for _ in range(7)])
 read=lambda:int(next(t))
 iv=lambda:(F(read(),D),F(read(),D))
 bands=[iv()for _ in range(T)]
 assert bands[0][0]==0 and bands[-1][1]==1 and all(a<b for a,b in bands)
 assert all(a[1]==b[0]for a,b in zip(bands,bands[1:]))
 pairs=set((read(),read(),read())for _ in range(P))
 grid=[iv()for _ in range(H-L+2)]
 states=[]
 for s in range(N):
  iv();par=read();shape=iv();a=read();R=read()
  X=[iv()for _ in range(R)];entries=[]
  for _ in range(E):
   v=read()
   entries.append(None if v<0 else (v,read(),read(),iv(),iv(),iv(),read(),read()))
  assert entries[0][0]==s and entries[0][-2]==a
  states.append((par,shape,a,X,entries))
 assert next(t,None) is None
 return N,E,L,H,bands,pairs,grid,states

def side_lower(S,a,t,b,u):
 sign,r,k,X,C=S
 coeff={}
 for j,w in zip((*C[a][-2:],*C[b][-2:]),(1-t,t,u-1,-u)):
  coeff[j]=coeff.get(j,0)+(-w if sign else w)
 A=[(i,v)for i,v in coeff.items()if v>0]
 B=[(i,-v)for i,v in coeff.items()if v<0]
 assert len(A)<=2 and len(B)<=2 and sum(y for x,y in A)==sum(y for x,y in B)
 def frac(i):
  if i==k:return (1,1)
  return box((1+q*a)/(1+q*x)for q,a,x in product(r,X[k],X[i]))
 def lo(i,j):
  if i==j:return F(0)
  return mul((X[i][0]-X[j][1],X[i][1]-X[j][0]),mul(frac(i),frac(j)))[0]
 best=[]
 for ordering in (B,B[::-1]):
  x=[list(o)for o in A];y=[list(o)for o in ordering];i=j=0;s=0
  while i<len(x)and j<len(y):
   w=min(x[i][1],y[j][1]);s+=w*lo(x[i][0],y[j][0])
   x[i][1]-=w;y[j][1]-=w
   if not x[i][1]:i+=1
   if not y[j][1]:j+=1
  assert i==len(x)and j==len(y)
  best.append(s)
 return max(best)
class Check:
 def __init__(self,data,mask):
  self.N,self.E,self.L,self.H,self.band,self.pairs,self.grid,self.states=read(data)
  self.M=Path(mask).read_bytes();self.T=len(self.band);self.B=self.H-self.L+1
  assert len(self.M)==self.N*self.N*self.B*self.T and max(self.M)<=1
  self.knots=[q for q,p in self.band]+[F(1)]
 def row(self,r,q):
  g,k,t,paths=r
  N,E,L,H,T,B=self.N,self.E,self.L,self.H,self.T,self.B
  assert 0<=g<N*N and L<=k<=H and 0<=t<T and paths
  i,j=divmod(g,N);A=self.states[i];C=self.states[j]
  row=(g*B+k-L)*T+t
  assert self.M[row]==1
  R=self.grid[k-L][0],self.grid[k-L+1][1]
  lo=0;ge_tests=0;bits=0
  def ge(z,w):
   nonlocal ge_tests
   u,v,h=z;x,y,s=w
   p=side_lower(A,u,self.knots[h],x,self.knots[s]);j=side_lower(C,v,self.knots[h],y,self.knots[s])
   ge_tests+=1
   return p+(R[0] if j>=0 else R[1])*j>=0
  intervals=[]
  for x,y,a,b,f,l in paths:
   assert 0<=x<E and 0<=y<E and (x or y)and 0<=a<b<=T and L<=f<=l<=H
   u,v=A[-1][x],C[-1][y]
   assert u and v
   s0,s1=(g//N,g%N)
   assert (x,y,0) in self.pairs or ((x,y,1)in self.pairs and u[1] and v[1])
   if u[2] and u[2]==v[2]:
    assert f<=k<=l
   else:
    assert R[0]*v[3][0]/u[3][1]>=self.grid[f-L][1]
    assert R[1]*v[3][1]/u[3][0]<=self.grid[l-L+1][0]
   dest=u[0]*N+v[0]
   for d in range(f,l+1):
    off=(dest*B+d-L)*T
    assert all(self.M[off+i] for i in range(a,b))
    bits+=b-a
   intervals.append(((x,y,a),(x,y,b)))
  assert ge((0,0,t),intervals[0][0])
  assert ge(intervals[-1][1],(0,0,t+1))
  # Common parent knots also imply both inequalities; test directly.
  for (a,b),(c,d)in zip(intervals,intervals[1:]):
   assert ge(b,c) and ge(d,a)
  return row,len(intervals),ge_tests,bits
def main():
 p=argparse.ArgumentParser()
 p.add_argument('graph');p.add_argument('bitmap');p.add_argument('rows');p.add_argument('--full',action='store_true');p.add_argument('--mutate',action='store_true')
 a=p.parse_args();q=Check(a.graph,a.bitmap);total=[0,0,0];n=0
 seen=bytearray(len(q.M))
 for l in open(a.rows):
  data=json.loads(l)
  if a.mutate and n==0:
   data[3][0][2]=data[3][0][3]
  k,*res=q.row(data,a)
  assert not seen[k];seen[k]=1;n+=1
  total=[a+b for a,b in zip(total,res)]
 if a.full:assert seen==q.M
 print(json.dumps(dict(rows=n,path_vertices=total[0],endpoint_checks=total[1],mask_bits=total[2],full=a.full)))
if __name__=='__main__':main()
