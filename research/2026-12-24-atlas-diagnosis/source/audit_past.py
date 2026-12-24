"""Independent forward rational past-mask audit (not reverse witness inversion).
All interval images and shorter exact root paths, with menu restrictions.
Merging intervals only enlarges safety by dropping no point."""
from pathlib import Path
from fractions import Fraction as F
import json,sys
raw=list(map(int,Path(sys.argv[1]).read_text().split()));N,W,D,T,Q=raw[:5];S=[raw[5+9*i:5+9*(i+1)]for i in range(N)];e=raw[5+9*N+W*T+1:];assert len(e)==2*N;M=list(zip(e[:N],e[N:]));H=[(F(s[3],Q),F(s[4],Q))for s in S]
R=json.loads(Path(sys.argv[2]).read_text());P=[json.loads(l)for l in Path(sys.argv[3]).read_text().splitlines()];K=max(min(x for x in p['first_excluded_past_depth']if x is not None)for p in P)
def merge(xs):
 out=[]
 for a,b in sorted(xs):
  if out and a<=out[-1][1]:out[-1]=(out[-1][0],max(out[-1][1],b))
  else:out.append((a,b))
 return out

def zero(xs):
 z=[list(x)for x in xs]
 for i,es in enumerate(M):
  for j in es:
   if j>=0:z[j]+=xs[i]
 return [merge(x)for x in z]

def step(xs):
 y=[[]for _ in S]
 for i,es in enumerate(S):
  for d,j in enumerate(es[:3],1):
   if j>=0:
    for a,b in xs[i]:
     lo,hi=1/(d+b),1/(d+a);assert H[j][0]<=lo<=hi<=H[j][1];y[j].append((lo,hi))
 return zero(y)

A=zero([[h]for h in H]);E=[[]for _ in S]
for i,w in zip(map(int,sys.argv[4:6]),R['pair']):
 x=F(0)
 for d in w:x=1/(int(d)+x)
 E[i].append((x,x))
E=zero(E);early=[list(x)for x in E];records=[];all_support={}
for n in range(1,K+1):
 A=step(A);Z=[merge(a+b)for a,b in zip(A,early)];all_support[n]=Z
 E=step(E);early=[merge(a+b)for a,b in zip(early,E)]
 for p in P:
  for i,r,k in zip(p['state'],map(F,p['shapes']),p['first_excluded_past_depth']):
   if k!=n:continue
   assert all(not(a<=r<=b)for a,b in Z[i]),(p,i,r,k)
   l=max([H[i][0]]+[b for a,b in Z[i]if b<r]);h=min([H[i][1]]+[a for a,b in Z[i]if a>r]);assert l<=r<=h and l<h
   records.append(dict(row=p['row'],atom=p['atom'],state=i,depth=k,shape=str(r),past_gap=[str(l),str(h)],gap_width=str(h-l)))
assert all(any(x['row']==p['row']and x['atom']==p['atom']for x in records)for p in P)
print(json.dumps(dict(checked_rows=len(P),checked_shape_witnesses=len(records),max_depth=K,counts=[sum(map(len,all_support[n]))for n in sorted(all_support)],checks=records),indent=2))
