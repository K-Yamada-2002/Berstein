"""Exact finite normalized rational fibre of C({1,2}) + C({1,2})."""
from fractions import Fraction as F
from itertools import product
from collections import defaultdict,deque
import sys,json
t=F(sys.argv[1])-3;u,v=t.numerator,t.denominator
j=(F(1,3),F(3,4));D='12'
corners=[(x.numerator,x.denominator,y.numerator,y.denominator)for x,y in product(j,repeat=2)]
q0=(0,v,v,-u)
def step(t,i,d):
 a,b,c,e=t
 w=(c,e,a+d*c,b+d*e) if i==0 else (b,a+d*b,e,c+d*e)
 return w if next(x for x in w if x)>0 else tuple(-x for x in w)
def ok(t):
 if max(map(abs,t))>6*v:return False
 a,b,c,d=t
 y=[a*x*z+b*x*w+c*y*z+d*y*w for x,y,z,w in corners]
 return min(y)<=0<=max(y)
states=[q0]; seen={q0}; edge={}
for t in states:
 R=[]
 for i,d in product(range(2),map(int,D)):
  z=step(t,i,d)
  if not ok(z):continue
  R.append((i,d,z))
  if z not in seen:seen.add(z);states.append(z)
 edge[t]=R
from collections import Counter
rev=defaultdict(list)
for x,e in edge.items():
 for _,_,y in e:rev[y].append(x)
dgr={x:len(e)for x,e in edge.items()};Q=[x for x,d in dgr.items()if not d]
for s in Q:
 for z in rev[s]:
  dgr[z]-=1
  if dgr[z]==0:Q.append(z)
live=set(x for x,n in dgr.items()if n)
def back_paths(start,finish,wanted):
 Q=deque([(start,False,"","")]); S={(start,False)}
 while Q:
  x,used,L,R=Q.popleft()
  for i,d,y in edge[x]:
   if y not in live:continue
   if not i and not used and d!=wanted:continue
   key=(y,used or i==0)
   if key in S:continue
   S.add(key)
   a,b=(L+str(d),R) if i==0 else (L,R+str(d))
   if key==(finish,True) and b:return a,b
   Q.append((*key,a,b))
def init_paths():
 Q=[q0]; W={q0:("","")}
 for x in Q:
  for i,d,y in edge[x]:
   if y not in live or y in W:continue
   r,s=W[x]
   W[y]=(r+str(d),s)if i==0 else (r,s+str(d))
   Q.append(y)
 return W
IC=init_paths();out=[]
for n,x in enumerate(IC):
 if x not in live:continue
 A=back_paths(x,x,1)
 if A is None:continue
 B=back_paths(x,x,2)
 if B is None:continue
 out.append((max(map(len,A+B)),sum(map(len,A+B)),IC[x],A,B,x))
out.sort()
print(json.dumps(dict(height=sys.argv[1],n=len(out),witnesses=out[:6])))
raise SystemExit
def closure(S):
 seen=set(S);w=list(S)
 for x in w:
  for i,d,y in edge[x]:
   if i==1 and y in live and y not in seen:seen.add(y);w.append(y)
 return frozenset(seen)
out=dict(height=sys.argv[1],states=len(states),live=len(live),edges=sum(map(len,edge.values())))
start=closure({q0}&live);seen={start:0};W=[start];dfa=[]
for q in W:
 row=[]
 for d in map(int,D):
  r=closure({z for y in q for i,c,z in edge[y] if i==0 and c==d and z in live})
  if not r:row.append(None);continue
  if r not in seen:seen[r]=len(seen);W.append(r)
  row.append(seen[r])
 dfa.append(row)
 if len(W)>20000:raise RuntimeError("projection cap")
out['left_graph']=dfa
out['branching']=[i for i,r in enumerate(dfa)if all(z is not None for z in r)]
# A reachable branching vertex on a cycle already yields infinitely many left strings.
def back_to(x):
 todo=[z for z in dfa[x] if z is not None]; seen=set(todo)
 for y in todo:
  if y==x:return True
  for z in dfa[y]:
   if z is not None and z not in seen:seen.add(z);todo.append(z)
 return False
cycles=[x for x in out['branching']if back_to(x)]
out['branching_on_cycle']=cycles
if not cycles:
 paths=[(0,'',{})];found=[]
 for q,w,on in paths:
  if q in on:
   i=on[q];found.append((w[:i],w[i:]));continue
  for d,z in enumerate(dfa[q],1):
   if z is not None:paths.append((z,w+str(d),on|{q:len(w)}))
  if len(paths)>10000:break
 out['lasso_left']=found[:50]
 out['lasso_count']=len(found)
 out['paths_truncated']=len(paths)>10000
print(json.dumps(out))
