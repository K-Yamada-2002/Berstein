"""Select explicit finite cylinders whose whole sum sits in a window;
enumerate return loops only through an exact integer matrix power."""
from fractions import Fraction as F
from itertools import product
from functools import cache
from collections import deque
import json,sys
A='123';N=10**10
def f(w,x):
 for d in reversed(w):x=1/(int(d)+x)
 return x
def compute(row,lo,hi,cert,kmax=18,limit=30000):
 b=row['bans'];W=max(map(len,b))-1
 assert F(row['exact_cap_bracket'][1])<lo
 def good(w):return all(z not in w for z in b)
 G={w:{} for a in product(A,repeat=W) if good(w:=''.join(a))}
 for s in G:G[s]={d:(s+d)[-W:] for d in A if good(s+d)}
 while True:
  L={s for s in G if G[s]}
  if len(L)==len(G):break
  G={s:{d:t for d,t in G[s].items() if t in L}for s in L}
 @cache
 def ext(s,want):
  w=''
  for i in range(50):
   d=(min if want^bool(i%2) else max)(G[s]);w+=d;s=G[s][d]
  return sorted([f(w,F(0)),f(w,F(1))])
 @cache
 def hull(w):
  s=w[-W:];a=ext(s,len(w)%2==1);z=ext(s,len(w)%2==0)
  return min(f(w,x) for x in a),max(f(w,x) for x in z)
 def next(w):return [w+d for d in G[w[-W:]]]
 q=deque([tuple(row['root'])]);visited=0;cutoff=0
 hit=None
 while q and visited<limit:
  x,y=q.popleft();visited+=1
  a,b=hull(x);c,d=hull(y);u,v=3+a+c,3+b+d
  if v<lo or u>hi:continue
  if lo<u<=v<hi:hit=(x,y,u,v);break
  if len(x)==len(y)==kmax:cutoff+=1;continue
  if len(y)==kmax or len(x)<kmax and b-a>=d-c:q.extend((w,y)for w in next(x))
  else:q.extend((x,w)for w in next(y))
 if hit is None:return dict(found=False,visited=visited,queue=len(q),depth=kmax,terminals=cutoff)
 x,y,u,v=hit
 C=cert['contexts'];B=cert['matrix'];basis=cert['unit']*200;Z=[[199*n for n in r]for r in B]
 def wrap(w):
  l=[(w[-W:],'')];seen={w[-W:]}
  for s,p in l:
   if s in C:
    j=C.index(s);q=[0]*len(C);q[j]=1
    for k in range(1,1025):
     q=[sum(q[a]*Z[a][v] for a in range(len(C))) for v in range(len(C))]
     if q[j]>basis**k:
      return dict(prefix=w+p,state=s,blocks=k,loop_length=k*cert['block'],
                  return_lower_1e9=str(q[j]*10**9//basis**k))
    continue
   for d,t in G[s].items():
    if t not in seen:seen.add(t);l.append((t,p+d))
  return None
 w,z=wrap(x),wrap(y)
 assert w is not None and z is not None,(row['rank'],x,y)
 return dict(found=True,visited=visited,profiles=[w,z],marked_entry=row['root'],box=[str(u),str(v)],cylinders=[x,y])
if __name__=='__main__':
 guesses=json.load(open(sys.argv[1]))['guards']
 C={r['rank']:r['certificate'] for r in map(json.loads,open(sys.argv[2]))}
 lo,hi=map(F,sys.argv[3:5])
 for r in guesses:
  z=compute(r,lo,hi,C[r['rank']])
  print(json.dumps(dict(rank=r['rank'],bans=r['bans'],**z)),flush=True)
