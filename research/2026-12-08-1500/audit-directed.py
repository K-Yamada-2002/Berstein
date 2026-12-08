"""Independently check a generated ternary geometry's V1 data (not mask closure)."""
from collections import Counter
from functools import cache
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm
from pathlib import Path
import sys,json
J=(F('0.2637'),F('0.7914'))
S='123'
U=2**48
def box(x,a=False):
 p,q=F(int(next(x)),U),F(int(next(x)),U)
 assert p<=q and (not a or p>0)
 return p,q
def enclose(a,b):
 assert a[0]<=b[0]<=b[1]<=a[1],(a,b)
def cf(w,z):
 for d in reversed(w):z=1/(int(d)+z)
 return z
def hull(w,A=J):return tuple(sorted(cf(w,z) for z in A))
def product_box(A,B):
 t=[a*b for a in A for b in B]
 return min(t),max(t)
def divide(A,B):
 assert B[0]>0
 return product_box(A,(1/B[1],1/B[0]))
def affine(a,b,V):
 return a+b*V[0],a+b*V[1]
def minus(A,B):return A[0]-B[1],A[1]-B[0]
def mm(A,B):
 a,b,c,d=A;e,f,g,h=B
 return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h
def mm_inv(m):
 a,b,c,d=m
 return d,-b,-c,a
@cache
def matrix(w):
 # Prepend digits rather than using the generator's append recurrence.
 a,b,c,d=1,0,0,1
 for z in reversed(w):a,b,c,d=c,d,a+int(z)*c,b+int(z)*d
 return a,b,c,d
def eq(x,y):
 a,b=x;c,d=y;k=max(len(a),len(c))+lcm(len(b),len(d))
 return (a+b*k)[:k]==(c+d*k)[:k]
@cache
def approx(x):
 a,b=x;return hull((a+b*120)[:112])
def const_key(c,d,x):
 if c==0:return F(d)
 A=mm((c,d,0,1),matrix(x[0]))
 a,b,e,f=mm(mm(A,matrix(x[1])),mm_inv(A))
 pol=(e,f-a,-b)
 g=gcd(*pol)*(-1 if e<0 else 1)
 assert e!=0
 alpha=affine(d,c,approx(x))
 x=F(-pol[1],2*pol[0])
 assert alpha[1]<x or alpha[0]>x
 return tuple(z//g for z in pol),alpha[0]>x
def audit(file,metadata,chain=None):
 m=json.loads(Path(metadata).read_text());I=iter(Path(file).read_text().split())
 assert next(I)=='FREIMAN_DYADIC_GRAPH_V1'
 keys=list(map(tuple,m['geometry']))
 words=m['prototypes'];X=m['ext'];bans=m['forbidden']
 assert len(X)==len(set(X)) and X[0]==''
 P={b[:k] for b in bans for k in range(len(b))}
 assert set(S)==set(''.join(X)) and bans and all(b and set(b)<=set(S) for b in bans)
 depth=m['depth'];spine=m['spine'];grid=m['grid'];N=m['width'];pitch=F(m['pitch'])
 mem=len(keys[0][2]);H=max(mem,max(map(len,P)))
 def ctx(w):return max((p for p in P if w.endswith(p)),key=len)
 def avoids(w):return all(b not in w for b in bans)
 def has_long_path(p):
  states={p}
  for _ in P:
   states={ctx(s+d) for s in states for d in S if avoids(s+d)}
  return bool(states)
 live={p for p in P if avoids(p) and has_long_path(p)}
 assert live==set(m["live_contexts"])
 def good(w):return avoids(w) and ctx(w) in live
 def key(w):return ctx(w),len(w)%2,w[-mem:]
 Ikeys={k:i for i,k in enumerate(keys)}
 assert len(Ikeys)==len(keys)
 all_keys={}
 fresh={key(''):''}
 # With the nonempty final context live, every prefix is live too.
 # Iterate lengths through H+1, independently of the generator's
 # unbounded queue. Longer words have an equivalent final suffix of
 # length H or H+1 with the same parity and automaton state.
 for n in range(1,H+2):
  T={}
  for w in fresh.values():
   for digit in S:
    z=w+digit
    if good(z):T[key(z)]=z
  fresh=T
  if n>=mem:all_keys.update(T)
 fold=m.get('fold',False)
 if fold:
  assert {s for s in live if len([d for d in S if good(s+d)])==1}=={'13'}
  assert [d for d in S if good('13'+d)]==['3'] and ctx('133')==''
  assert set(keys)=={k for k in all_keys if k[0]!='13'}
 else:assert set(keys)==set(all_keys)
 assert all(avoids(s) for s in P)
 assert all(J[0]<=cf(d,t)<=J[1] for d,t in product(S,J))
 @cache
 def periodic(s,lower):
  pos={};w=''
  while (s,lower) not in pos:
   pos[s,lower]=len(w)
   choices=[d for d in S if good(s+d)]
   z=(max if lower else min)(choices)
   w+=z;s=ctx(s+z);lower=not lower
  k=pos[s,lower]
  return w[:k],w[k:]
 def base_shape(k):
  s,p,e=k
  return hull((s if len(s)>len(e) else e)[::-1])
 shapes={k:base_shape(k) for k in all_keys}
 seeds={}
 for w in m.get('seed_words',[]):
  k=key(w)
  if k not in shapes:continue
  _,_,a,b=matrix(w);r=F(a,b)
  if shapes[k][0]<=r<=shapes[k][1]:seeds.setdefault(k,[]).append((r,r))
 for _ in range(m.get('shape_steps',0)):
  child={k:seeds.get(k,[])[:] for k in all_keys}
  for k,w in all_keys.items():
   for d in S:
    if good(k[0]+d):child[key(w+d)].append(hull(d,shapes[k]))
  new={k:(min(v[0] for v in a),max(v[1] for v in a)) if a else base_shape(k)
       for k,a in child.items()}
  for k in all_keys:enclose(shapes[k],new[k])
  shapes=new
 def state_shape(k):return shapes[k]

 def ends(s,par,u):
  a,b=(periodic(ctx(s+u),q) for q in (not (par+len(u))%2,(par+len(u))%2!=0))
  return (u+a[0],a[1]),(u+b[0],b[1])
 sn,en,first,last,tn,pn,root=map(int,(next(I) for _ in range(7)))
 assert (sn,en,tn,root)==(len(keys),len(X),grid,0)
 doubled=m.get('grid_mode')=='exact_double'
 assert (first,last)==((-2*N,2*N+1) if doubled else (-N,N))
 assert [box(I) for _ in range(tn)]==[(F(i,grid),F(i+1,grid)) for i in range(grid)]
 B=set()
 for _ in range(pn):
  i,j,flag=map(int,(next(I) for _ in range(3)))
  assert 0<=i<en and 0<=j<en and (i or j) and flag in (0,1) and (i,j,flag) not in B
  B.add((i,j,flag))
 expected=set()
 for i,j in product(range(en),repeat=2):
  a,b=X[i],X[j];u,v=len(a),len(b)
  if 0<u+v<=depth or 0<u==v<=spine:expected.add((i,j,int(u+v>depth)))
  if 2<=u<=4 and 2<=v<=4 and u+v<=7:
   x,y=sorted((matrix(a)[3],matrix(b)[3]))
   if 2*y<=3*x:expected.add((i,j,0))
 assert B==expected
 def fine(i):
  e,r=divmod(i,2)
  return pitch**e*((1+pitch)/2 if r else 1)
 for k in range(first,last+2):enclose(box(I,True),((fine(k) if doubled else pitch**k),)*2)
 if doubled:
  f=iter(Path(file+'.ratio-grid').read_text().split());bins=int(next(f));assert bins==last-first+1
  for a,b in product((0,1),repeat=2):
   lo=F(0);hi=F(0)
   for d in range(-bins,bins+1):
    r=box(f,True)
    assert hi<r[0]
    lo,hi=r
    enclose(r,(fine(a+d)/fine(a+b),)*2)
  assert next(f,None) is None
 tags={};counts=Counter()
 for k,p in zip(keys,words):
  assert key(p)==k and good(p)
  wiv=box(I,True);s,sign,_=k
  assert int(next(I))==sign
  Ri=state_shape(k);enclose(box(I),Ri)
  ix,n=int(next(I)),int(next(I));T=[box(I) for _ in range(n)];assigned={}
  a,b=ends(s,sign,'');x,y=approx(a),approx(b)
  for r in Ri:
   XX=minus(x,y) if sign else minus(y,x)
   enclose(wiv,divide(product_box(XX,affine(1,r,x)),affine(1,r,y)))
  planned=m.get('actual_moves'); actuals=planned[Ikeys[k]] if planned is not None else [v if good(s+v) else None for v in X]
  for v,actual in zip(X,actuals,strict=True):
   id=int(next(I))
   if not good(s+v):
    assert actual is None
    assert id==-1
    continue
   u=v+'3' if fold and ctx(s+v)=='13' else v
   assert u==actual and good(s+u)
   if u!=v:
    assert eq(('3'+periodic('',True)[0],periodic('',True)[1]),periodic('13',False))
    assert eq(('3'+periodic('',False)[0],periodic('',False)[1]),periodic('13',True))
    counts['folded']+=1
   flag,t=int(next(I)),int(next(I));Sout=box(I,True)
   assert box(I)==box(I)==(0,1)
   lr=int(next(I)),int(next(I))
   j=key(p+u);assert id==Ikeys[j]
   ap,ak=periodic(s,sign==0);sp=(ap+ak*(spine+1))[:spine]
   assert flag==int(0<len(v)<=spine and sp[:len(v)-1]==v[:-1])
   enclose(state_shape(j),hull(u[::-1],Ri))
   for i,l in zip(lr,ends(s,sign,u)):
    assert 0<=i<n
    enclose(T[i],approx(l))
    if i in assigned:assert eq(assigned[i],l);counts['aliases']+=1
    else:assigned[i]=l
   ach=ends(j[0],j[1],'')[0]
   assert eq(ends(s,sign,u)[0],(u+ach[0],ach[1]))
   a1,b1,c1,d1=matrix(u)
   Y=approx(ach)
   if t:
    assert eq(a,(u+ach[0],ach[1]))
    alpha=const_key(c1,d1,ach)
    if t in tags:assert tags[t]==alpha
    else:tags[t]=alpha
    Q=divide((F(1),F(1)),affine(d1,c1,Y))
    enclose(Sout,product_box(Q,Q))
   else:
    for r in Ri:
     Q=divide(affine(1,r,x),affine(d1+r*b1,c1+r*a1,Y))
     enclose(Sout,product_box(Q,Q))
   counts['transitions']+=1
  assert len(assigned)==n and eq(assigned[ix],a)
  assert all(T[i][1]<T[j][0] for i,j in zip(sorted(assigned,key=lambda i:T[i]),sorted(assigned,key=lambda i:T[i])[1:]))
 assert next(I,None) is None
 # Validate optional proposed physical bindings. Interval containment in a
 # printed float is not used or claimed here.
 for r in m['root']:
  if not r:continue
  p,q=r['l'],r['r'];x,y=key(p),key(q)
  assert r['geom']==Ikeys[x]*sn+Ikeys[y]
  d=[]
  for w,k in ((p,x),(q,y)):
   _,_,a,b=matrix(w);enclose(state_shape(k),(F(a,b),)*2)
   d.append(affine(b,a,approx(ends(k[0],k[1],'')[0])))
  D=divide(*d);D=product_box(D,D)
  assert all(pitch**k <= D[0]<=D[1]<=pitch**(k+1) for k in r['bins'])
 if chain is not None:
  data=json.loads(Path(chain).read_text())
  for lower,upper,a,b,g,k,w,index in data['chain']:
   x,y=key(a),key(b)
   assert good(a) and good(b) and g==Ikeys[x]*sn+Ikeys[y]
   rs=[]
   for word,k0 in ((a,x),(b,y)):
    _,_,i,j=matrix(word);enclose(state_shape(k0),(F(i,j),)*2)
    rs.append(affine(j,i,approx(ends(k0[0],k0[1],'')[0])))
   R=(F(1),F(1)) if a==b else divide(*rs)
   R=product_box(R,R)
   assert pitch**k<=R[0]<=R[1]<=pitch**(k+1)
  counts['concrete_chain_exact_shape']=len(data['chain'])
 print(json.dumps({**counts,'states':sn,'pairs':pn,'tags':len(tags),'bindings':sum(bool(r) for r in m['root'])}))
if __name__=='__main__':audit(*sys.argv[1:])
