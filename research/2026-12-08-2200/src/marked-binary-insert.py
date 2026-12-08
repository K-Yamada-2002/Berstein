"""Find a 22-sealed binary subconstruction inside a directed marked window."""
from collections import deque
from functools import cache
from fractions import Fraction as F
import sys,json
A='123'
def tail(w,x):
 for d in reversed(w):x=1/(int(d)+x)
 return x
def compute(B,root,l,h,budget=300000):
 assert all('3' in b and '22' not in b for b in B)
 def legal(w):return not any(b in w for b in B)
 PS=sorted({w[:i] for w in B for i in range(len(w)) if legal(w[:i])},key=lambda w:(-len(w),w))
 @cache
 def state(w):return next(p for p in PS if w.endswith(p))
 T={s:{d:state(s+d) for d in A if legal(s+d)}for s in PS}
 while True:
  G={s for s in T if T[s]}
  if len(G)==len(T):break
  T={s:{d:t for d,t in T[s].items()if t in G}for s in G}
 @cache
 def extremum(s,high):
  w=''
  for q in range(58):
   d=(min if high^(q%2==1) else max)(T[s]);w+=d;s=T[s][d]
  return min(tail(w,F(0)),tail(w,F(1))),max(tail(w,F(0)),tail(w,F(1)))
 @cache
 def interval(w):
  q=state(w);a=extremum(q,bool(len(w)%2));b=extremum(q,not bool(len(w)%2))
  return min(tail(w,x) for x in a),max(tail(w,x) for x in b)
 def append(w):
  # Appending 22 at any legal boundary resets the old forbidden suffix.
  # If it fails, find a shortest non-failing path.
  Q=[(state(w),'')];visited={state(w)}
  for s,v in Q:
   if legal(s+'22'):return w+v+'22'
   for d,t in T[s].items():
    if t not in visited:visited.add(t);Q.append((t,v+d))
  return None
 q=deque([tuple(root)]);n=0;cut=0
 while q and n<budget:
  u,v=q.popleft();n+=1
  a,b=interval(u);c,d=interval(v);x,y=3+a+c,3+b+d
  if y<l or x>h:continue
  if l<x<=y<h:
   uu,vv=append(u),append(v)
   if uu and vv:
    assert legal(uu) and legal(vv)
    A0,A1=sorted(tail(uu,x) for x in (F(0),F(1)));B0,B1=sorted(tail(vv,x) for x in (F(0),F(1)))
    x,y=3+A0+B0,3+A1+B1
    if l<x<=y<h:return dict(found=True,visited=n,cylinders=[u,v],sealed=[uu,vv],interval=[str(x),str(y)])
  if len(u)==len(v)==26:cut+=1;continue
  if len(v)==26 or len(u)<26 and b-a>=d-c:q.extend((u+j,v)for j in T[state(u)])
  else:q.extend((u,v+j)for j in T[state(v)])
 return dict(found=False,visited=n,terminals=cut,queue=len(q))
if __name__=='__main__':
 a=json.load(open(sys.argv[1]));H=json.load(open(sys.argv[2]));g=F(H['exact_range'][1])
 D=10**14;g=F(-(-g.numerator*D//g.denominator),D)
 tests=[('near_own_cap',g+F('0.0000000001'),g+F('0.000000002')),
        ('below_B19',F('4.37347323'),F('4.373473232'))]
 for name,l,h in tests:
  assert F(H['exact_range'][1])<l<=h
  X=compute(a['bans'],a['root'],l,h)
  print(json.dumps(dict(bans=a['bans'],root=a['root'],trial=name,window=[str(l),str(h)],**X)),flush=True)
