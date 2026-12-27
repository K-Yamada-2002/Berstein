"""Construct independent legal periodic-path witness in the all-active-run<=10
background, with exact rational finite cylinder lower height. It limits the
class of rank guard restrictions, not the spectral component itself."""
from pathlib import Path
from collections import defaultdict,deque
from fractions import Fraction as F
import sys,json
p=Path(sys.argv[1]).resolve()/'2026-12-25-unranked-four-guard';sys.path.insert(0,str(p));import check as c
adj=c.chart_data();K=10;root=(16,0);nodes=[root];ix={root:0};E=[]
for i,k in nodes:
 row=[]
 for d,j in enumerate(adj[i],1):
  if j<0:continue
  v=k+1 if c.MASKS.get(i,0)&(1<<d)else 0
  if v>K:continue
  z=(j,v)
  if z not in ix:ix[z]=len(nodes);nodes.append(z)
  row.append((d,ix[z]))
 E.append(row)
G=[[]for _ in nodes]
for i,row in enumerate(E):
 for d,j in row:G[j].append((d,i))
def paths(A):
 par={0:None};q=[0]
 for i in q:
  for d,j in A[i]:
   if j not in par:par[j]=(i,d);q.append(j)
 return par
a=paths(E);b=paths(G)
assert len(a)==len(nodes)
live=sorted(b);ren={v:i for i,v in enumerate(live)}
nodes=[nodes[v]for v in live];E=[[(d,ren[j])for d,j in E[v]if j in ren]for v in live]
G=[[]for _ in nodes]
for i,row in enumerate(E):
 for d,j in row:G[j].append((d,i))
a=paths(E);b=paths(G);assert len(a)==len(nodes)==len(b)
def route(par,i):
 w=''
 while par[i]is not None:
  i,d=par[i];w+=str(d)
 return w[::-1]
# Independent fixed-tail finite selection by exact dyadic monotone DP.
# The candidate height is checked with a different rational continued fraction formula.
N=180;A=1<<100
def choose(A0):
 lo=hi=[A//2]*len(nodes);mi=[];ma=[]
 for _ in range(N):
  l=[];h=[];mp=[];xp=[]
  for row in A0:
   x=min((A*A//(d*A+hi[j]),d,j)for d,j in row)
   y=max((A*A//(d*A+lo[j]),d,j)for d,j in row)
   l.append(x[0]);h.append(y[0]);mp.append(x[1:]);xp.append(y[1:])
  lo,hi=l,h;mi.append(mp);ma.append(xp)
 def trace(i):
  w='';M=True
  for k in reversed(range(N)):
   d,i=(ma if M else mi)[k][i];w+=str(d);M=not M
  return w,i
 return hi,trace
l,back=choose(G);r,fore=choose(E);_,i,j=max((3*A+l[i]+r[j],i,j)for i,row in enumerate(E)for d,j in row if d==3)
L,s=back(i);R,t=fore(j)
P=route(a,s)+L[::-1]+'3'+R+route(b,t)[::-1]
center=len(route(a,s))+N
assert P[center]=='3'
# Walk the actual old chart independently; exact run cap also at cyclic seam.
i=16;run=0;long=[];maxrun=0;begin=0
for k,d in enumerate(map(int,P)):
 active=bool(c.MASKS.get(i,0)&(1<<d))
 if active:
  if run==0:begin=k;start=i
  run+=1;maxrun=max(maxrun,run)
  if run==10:long.append([start,P[begin:k+1]])
 else:run=0
 assert run<=K
 i=adj[i][d-1];assert i>=0
assert i==16 and run==0 and not c.MASKS.get(16,0)
def frac(w):
 p,a,q,b=0,1,1,0
 for d in map(int,w):p,a,q,b=d*p+a,p,d*q+b,q
 u,v=F(p,q),F(p+a,q+b)
 return min(u,v),max(u,v)
h=3+frac(L)[0]+frac(R)[0]
# exact algebraic threshold comparison using integer floor sqrt of 10.
from math import isqrt
Bden=1927537420105401;D0=10**100;s=isqrt(10*D0*D0)
B_lo=F(8311159988035657*D0-339714260*(s+1),Bden*D0)
B_hi=F(8311159988035657*D0-339714260*s,Bden*D0)
assert B_lo-F(1,10**17)<h<B_hi
print(json.dumps(dict(period=P,center=center,center_lower=str(h),center_lower_decimal=c.decimal_bound(h,45),max_active_run=maxrun,active10_patterns=sorted(set((a,b)for a,b in long)),old_chart_state_count=len(adj),counter_states=len(nodes),old_B_minus_lower_upper=str(B_hi-h),lower_slack_1e17=str(h-(B_hi-F(1,10**17))),legal=True),indent=2))
