"""Global last-window exclusion using the symmetric two-peak comparison."""
from pathlib import Path
from fractions import Fraction as F
from collections import Counter
import json,sys
# Independently checks every absolute/local necessary rule via markov-limit.py's
# standard initialization; DFS below is a different completion criterion.
s=Path(__file__).with_name('markov-limit.py').read_text();s=s[:s.index("todo=[('',s")]
base={};exec(s,base)
q=base['q'];U=q.ceiling;T=q.point
A,E,G,box,bound,calc,finish=map(base.get,['A','E','G','box','bound','calc','finish'])
C=base['C0'];target=('1332311111323112311132211132','213331')
Ybox=base['enclose_ray'](target)
assert base['finish']
P='32233'
def ge(w,s,d):
 I,Z=bound(w,s,d,False)
 return Z==target or I[0]>=Ybox[1]
def forced(x,s,y,u):
 if x.startswith(P) and (ge(x[5:],s,0) or ge(y,u,1)):
  return 1
 if y.startswith(P) and (ge(y[5:],u,1) or ge(x,s,0)):
  return 2
 return 0
todo=[('',s,'',u)for s,d,u in E if d=='3'];stats=Counter();fail=[];witnesses=[]
while todo:
 x,s,y,u=todo.pop();stats['nodes']+=1
 l,L=calc(x,s,y,u,False);h,H=calc(x,s,y,u,True)
 if l[0]>U or h[1]<T:stats['outside']+=1;continue
 if any(x.startswith(a) and y.startswith(b)for a,b in C):stats['root_prune']+=1;continue
 k=forced(x,s,y,u)
 if k:
  stats['balanced']+=1
  if len(witnesses)<12:witnesses.append([x,s,y,u,k])
  continue
 if stats['nodes']>q.budget or len(x)==len(y)==q.depth:
  stats['unresolved']+=1
  if len(fail)<16:fail.append([x,s,y,u,str(l[0]),str(h[1])])
  continue
 if len(y)==q.depth or (len(x)<q.depth and box(x)[1]-box(x)[0]>=box(y)[1]-box(y)[0]):
  todo.extend((x+d,z,y,u) for d in A for z in sorted(G[0,s,d]))
 else:
  todo.extend((x,s,y+d,z)for d in A for z in sorted(G[1,u,d]))
print(json.dumps(dict(range=[str(T),str(U)],target=target,stats=dict(stats),closed=not fail,fail=fail,witnesses=witnesses),indent=2))
