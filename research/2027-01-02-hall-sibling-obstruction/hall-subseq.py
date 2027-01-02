"""Exact optimistic bound for any subset and any binary grouping
of whole first-return cylinder hulls. Does not bound arbitrary
Cantor presentations (which may first split inside cylinders)."""
from fractions import Fraction as F
import json,sys
ls=open(sys.argv[1]).read().splitlines();scale=int(ls[0].split()[1]);_,a,b,*_=ls[1].split();a,b=F(int(a),scale),F(int(b),scale)
C=[]
for line in ls[2:]:
 _,w,A,B,Cm,D=line.split();A,B,Cm,D=map(int,(A,B,Cm,D))
 def f(x):return (A*x+B)/(Cm*x+D)
 l,h=sorted((f(a),f(b)));C.append((l,h,w))
C.sort()
assert all(C[i][1]<C[i+1][0]for i in range(len(C)-1))
N=len(C);dp=[[F(0)]*N for _ in C];parent={}
for i in range(N):dp[i][i]=F(10**6)
# Precompute each side bound: only one group endpoint and central gap.
L={};R={}
for k in range(N-1):
 for l in range(k+1,N):
  B,C0=C[k][1],C[l][0];g=C0-B
  for i in range(k+1):A=C[i][0];L[i,k,l]=(B-A)/g*(1+C0)/(1+A)
  for j in range(l,N):D=C[j][1];R[k,l,j]=(D-C0)/g
for w in range(2,N+1):
 for i in range(N-w+1):
  j=i+w-1
  val,k,l=max((min(dp[i][k],dp[l][j],L[i,k,l],R[k,l,j]),k,l)for k in range(i,j)for l in range(k+1,j+1))
  dp[i][j]=val;parent[i,j]=(k,l)
def words(i,j):
 if i==j:return C[i][2]
 k,l=parent[i,j];return [words(i,k),words(l,j)]
v,i,j=max((dp[i][j],i,j)for i in range(N)for j in range(i+1,N))
print(json.dumps(dict(scope='full outer tail hull; any subset of >=2 first returns; whole first-level cylinder binary splits; independently optimized left and right r in [0,1]',menu=N,max_upper=str(v),max_upper_float=float(v),best_tree=words(i,j),possible_group_pairs=sum(dp[i][j]>=1 for i in range(N)for j in range(i+1,N)),total_group_pairs=N*(N-1)//2),indent=2))
