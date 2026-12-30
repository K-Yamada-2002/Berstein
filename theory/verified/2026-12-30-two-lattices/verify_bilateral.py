from fractions import Fraction as F
from math import isqrt
from collections import defaultdict,deque
from pathlib import Path
import json
D=json.load(open('source/ordinary.json'));bans=D['bans'];labels=D['labels'];E=D['edges']
def step(s,d):
 w=s+str(d)
 if any(w.endswith(b)for b in bans):return None
 return max((p for p in labels if w.endswith(p)),key=len)
edges=[(s,d,t)for s in labels for d in(1,2,3) if (t:=step(s,d))is not None]
assert len(edges)==sum(t>=0 for row in E for t in row)
assert all((None if E[i][d-1]<0 else labels[E[i][d-1]])==step(s,d)for i,s in enumerate(labels)for d in(1,2,3))
forward=defaultdict(list);backward=defaultdict(list)
for s,d,t in edges:forward[s].append((d,t));backward[t].append((d,s))
for g in(forward,backward):assert all(g[s]for s in labels)
def maxcf(g,s):
 S=frozenset([s]);seen={};w=''
 while (S,len(w)%2)not in seen:
  seen[S,len(w)%2]=len(w)
  nxt=[(d,t)for q in S for d,t in g[q]]
  d=(min if len(w)%2==0 else max)(d for d,t in nxt);S=frozenset(t for e,t in nxt if e==d);w+=str(d)
 k=seen[S,len(w)%2];return w[:k],w[k:]
def enclosure(path,n=180):
 w,p=path;l,h=F(0),F(1)
 for d in reversed((w+p*(n//len(p)+1))[:n]):l,h=1/(int(d)+h),1/(int(d)+l)
 return l,h
def mat(w):
 a,b,c,d=1,0,0,1
 for q in map(int,w):a,b,c,d=b,a+q*b,d,c+q*d
 return a,b,c,d
def exact(path):
 w,p=path;a,b,c,d=mat(p);disc=(a-d)**2+4*b*c
 r=max(k for k in range(1,isqrt(disc)+1)if disc%(k*k)==0);s=disc//r**2
 u,v=F(a-d,2*c),F(r,2*c);a,b,c,d=mat(w);p,q=a*u+b,a*v;x,y=c*u+d,c*v
 denom=x*x-s*y*y;return (p*x-s*q*y)/denom,(q*x-p*y)/denom,s
unit=10**90;root=isqrt(1495*unit**2);boundlo=F(6*root,53*unit);boundhi=F(6*(root+1),53*unit)
rows=[];ties=[]
for i,d,j in edges:
 if d!=3:continue
 x=maxcf(backward,i);y=maxcf(forward,j);xl,xh=enclosure(x);yl,yh=enclosure(y)
 lo,hi=3+xl+yl,3+xh+yh
 if hi>=boundlo:
  p,q=exact(x),exact(y)
  assert p[2]==q[2]==1495 and 3+p[0]+q[0]==0 and p[1]+q[1]==F(6,53)
  ties.append((i,j,x,y,[list(map(str,p)),list(map(str,q))]))
 rows.append((i,j,x,y,float(lo),float(hi)))
assert ties
print(json.dumps(dict(edges=len(edges),digit3=len(rows),ties=ties,candidates=rows,cap=[str(boundlo),str(boundhi)]),indent=2))
