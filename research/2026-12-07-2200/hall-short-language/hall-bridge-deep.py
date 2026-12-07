"""True thickness upper bounds from a pair of certified gaps in an SCC.

For any state of a strongly connected graph the exhibited cylinder with
two gaps occurs after a finite prefix. Bound the relative lengths for
all continued-fraction shapes r=c/d in [0,1], so the witness is portable
through any additional prefix. No claim when no witness was found.
"""
from fractions import Fraction as F
import json,runpy,sys
M=runpy.run_path('hall-state-exhaust.py',run_name='hall_math')
D=M['N'];f,g,subgraphs,intervals=(M[k]for k in ('f','g','subgraphs','intervals'))
def cf(word,I):
 a,b=I
 for x in reversed(word):a,b=f(x,b),g(x,a)
 return a,b
def box(V,s,pre):
 L=(V[s][0],V[s][1]);U=(V[s][2],V[s][3])
 return (cf(pre,U),cf(pre,L)) if len(pre)%2 else (cf(pre,L),cf(pre,U))
def allgaps(A,V,s,maxdepth):
 todo=[(s,())];gaps=[]
 while todo:
  i,w=todo.pop()
  if len(w)>=maxdepth:continue
  children=[(t,w+(d,))for d,t in A[i]]
  X=sorted([(box(V,t,z),z) for t,z in children],key=lambda x:x[0])
  for (p,u),(q,v) in zip(X,X[1:]):
   assert p[1][1]<q[0][0]
   gaps.append((p[1],q[0],u,v))
  todo.extend(children)
 return gaps
def witness(E,N,maxdepth,threshold=F(1),radius=None):
 A=[[]for i in range(N)]
 for a,d,b in E:A[a].append((d,b))
 V=intervals(A)
 for i in range(N):
  if not A[i]:continue
  X=sorted(allgaps(A,V,i,maxdepth),key=lambda x:x[0])
  for p,(a,b,u,v) in enumerate(X):
   zlo,zhi=b[0]-a[1],b[1]-a[0]
   ix=range(len(X)) if radius is None else range(max(0,p-radius),min(len(X),p+radius+1))
   for r in ix:
    if p==r:continue
    c,d,x,y=X[r]
    tlo=d[0]-c[1]
    if r<p:
     assert d[1]<=a[0]
     if tlo<=zhi:continue
     n,m=(a[1]-d[0])*(D+b[1]),zlo*(D+d[0])
    else:
     assert b[1]<=c[0]
     if tlo*(D+a[0])*(D+b[0])<=zhi*(D+c[1])*(D+d[1]):continue
     n,m=c[1]-b[0],zlo
    if n*threshold.denominator<m*threshold.numerator:
     return dict(state=i,small=[u,v],large=[x,y],upper=str(F(n,m)),small_enclosure=[a,b],large_enclosure=[c,d])
 return None
if __name__=='__main__':
 for b in sys.argv[1:]:
  S,E,X=subgraphs(b.split(','));Y={};examples=[];bad=[];records=[]
  for q in sorted(X):
   n=witness(q,len(S),2) or witness(q,len(S),3)
   for depth in range(4,7):
    if n is not None:break
    n=witness(q,len(S),depth,radius=16)
   if n is None:
    bad.append(q);continue
   records.append(n|dict(graph=q))
   u=F(n['upper'])
   e=max(examples,key=lambda z:F(z['upper']))if examples else None
   if e is None or F(e['upper'])<u:examples=[n|dict(graph=q)]
  from pathlib import Path
  stem='mid-root-matrix/bridge-witnesses-'+b.replace(',','-')
  Path(stem+'.json').write_text(json.dumps(dict(states=S,certified=records,unresolved=bad)))
  print(json.dumps(dict(bans=b,states=S,count=len(X),proved_thickness_lt_one=len(X)-len(bad),hardest_witness=examples,unresolved=bad[:3])),flush=True)
