"""V1 geometry generator for selectable ternary DFA tails. Geometry-only trial."""
import argparse, json
from fractions import Fraction as F
from itertools import product
from functools import lru_cache
from pathlib import Path
from hashlib import sha256
from math import floor,ceil,gcd
U=2**48
J=(F(2637,10000),F(7914,10000))
S='123'
def chains(n):return map(''.join,product(S,repeat=n))
@lru_cache(None)
def mat(w):
 a,b,c,d=1,0,0,1
 for v in map(int,w):a,b,c,d=b,a+v*b,d,c+v*d
 return a,b,c,d
def cf(w,x):
 a,b,c,d=mat(w)
 return (a*x+b)/(c*x+d)
def outer(w,iv):
 return tuple(sorted(cf(w,x) for x in iv))
def dy(iv):
 l,h=iv;return f'{floor(U*l)} {ceil(U*h)}'
def canonical(p,c):
 assert c
 for k in range(1,len(c)+1):
  if len(c)%k==0 and c[:k]*(len(c)//k)==c:
   c=c[:k];break
 while p and p[-1]==c[-1]:
  p=p[:-1];c=c[-1]+c[:-1]
 return p,c
def prepend(w,t):
 return canonical(w+t[0],t[1])
@lru_cache(None)
def tail(t):
 p,c=t
 return outer((p+c*100)[:90],J)
@lru_cache(None)
def polynomial(t):
 # If z=(ax+b)/(cx+d), substitute x=(dz-b)/(a-cz)
 # in the pure period equation; canonical primitive polynomial of z.
 p,k=t;u,v,w,x=mat(k);a,b,c,d=mat(p)
 U,V,W=w,x-u,-v
 A=U*d*d-V*d*c+W*c*c
 B=-2*U*d*b+V*(d*a+b*c)-2*W*a*c
 C=U*b*b-V*b*a+W*a*a
 g=gcd(A,B,C)*(-1 if A<0 else 1)
 assert A
 return A//g,B//g,C//g
@lru_cache(None)
def anchor_tag(c,d,t):
 if c==0:return ('rat',d)
 a,b,e=polynomial(t)
 A,B,C=a,b*c-2*a*d,a*d*d-b*c*d+e*c*c
 g=gcd(A,B,C);A,B,C=A//g,B//g,C//g
 lowest,highest=add(point(d),prod(point(c),tail(t)))
 vertex=F(-B,2*A)
 assert highest<vertex or lowest>vertex
 return A,B,C,lowest>vertex

def prod(a,b):
 return min(x*y for x,y in product(a,b)),max(x*y for x,y in product(a,b))
def ratio(a,b):
 assert b[0]>0
 return prod(a,(1/b[1],1/b[0]))
def point(x):return F(x),F(x)
def add(a,b):return a[0]+b[0],a[1]+b[1]
def sub(a,b):return a[0]-b[1],a[1]-b[0]
def envelope(q):return min(a for a,b in q),max(b for a,b in q)
def proof_data(bans,memory,depth,spine,grid,width,pitch,steps,syntactic,source,pairs0,fold):
 P=sorted({b[:i] for b in bans for i in range(len(b))},key=lambda p:(-len(p),p))
 def ctx(w):return next(p for p in P if w.endswith(p))
 def avoids(w):return not any(b in w for b in bans)
 live={p for p in P if avoids(p)}
 while True:
  new={p for p in live if any(avoids(p+d) and ctx(p+d) in live for d in S)}
  if new==live:break
  live=new
 def legal(w):return avoids(w) and ctx(w) in live
 @lru_cache(None)
 def cyc(p,low):
  seen={};w=''
  while (p,low) not in seen:
   seen[p,low]=len(w)
   x=next(d for d in (S[::-1] if low else S) if legal(p+d))
   w+=x;p=ctx(p+x);low=not low
  n=seen[p,low]
  return canonical(w[:n],w[n:])
 def pair(p,par,u=''):
  s=ctx(p+u)
  a,b=cyc(s,True),cyc(s,False)
  if (par+len(u))%2:a,b=b,a
  return prepend(u,a),prepend(u,b)
 def hist(w):return ctx(w),len(w)%2,w[-memory:]
 def rbox(p):
  w=p[-max(memory,len(ctx(p))):][::-1]
  return outer(w,J)
 reps={}
 # Reachable quotient: append updates the proper-prefix, parity and
 # remembered suffix, so expand one representative per distinct key.
 todo=['']
 visited={hist('')}
 for w in todo:
  if len(w)>=memory:reps.setdefault(hist(w),w)
  for d in S:
   u=w+d
   if legal(ctx(w)+d) and hist(u) not in visited:
    visited.add(hist(u));todo.append(u)
 K=sorted(reps);ix={k:i for i,k in enumerate(K)}
 roots=[('12123121231211','2123313312111'),('1212312123122','2123313312121'),('1211','1311'),('1221','1332'),('11','12'),('11','132'),('11','133'),('11111','1212')]
 start={k:rbox(reps[k]) for k in K}
 seeds={k:[] for k in K}
 for x in {w for lr in roots for w in lr}:
  k=hist(x)
  if k not in seeds:continue
  _,_,c,d=mat(x);r=F(c,d)
  if start[k][0]<=r<=start[k][1]:seeds[k].append(point(r))
 eligible={k:[] for k in K}
 for k,p in reps.items():
  for z in S:
   if legal(k[0]+z):
    eligible[hist(p+z)].append((k,z))
 shape=start.copy()
 for _ in range(steps):
  z={k:envelope(seeds[k]+[outer(d,shape[u]) for u,d in eligible[k]])
       if seeds[k] or eligible[k] else start[k] for k in K}
  assert all(shape[k][0]<=z[k][0]<=z[k][1]<=shape[k][1] for k in K)
  shape=z
 for k in K:
  for u,d in eligible[k]:
   a,b=outer(d,shape[u])
   assert shape[k][0]<=a<=b<=shape[k][1]
 original_keys=K
 reject='13' if fold else None
 if fold:
  assert live=={'','1','2','13','23'} and [d for d in S if legal('13'+d)]==['3'] and ctx('133')==''
  K=[k for k in K if k[0]!=reject]
 ix={k:i for i,k in enumerate(K)}
 ext=source['ext']
 pairs=pairs0
 trans=[]
 factors={('unit',) if syntactic else ('rat',1):1};sides=[]
 boxes=[]
 for k in K:
  p=reps[k];s,par,last=k
  R=shape[k];boxes.append(R)
  A,B=map(tail,pair(s,par))
  W=envelope([ratio(prod(sub(A,B) if par else sub(B,A),add(point(1),prod(point(r),A))),add(point(1),prod(point(r),B))) for r in R])
  x,c=cyc(s,par==0);path=(x+c*(spine+1))[:spine]
  tails={};rows=[]
  def tailid(t):return tails.setdefault(t,len(tails))
  pa,pb=pair(s,par)
  anch=tailid(pa)
  actual=[]
  for v in ext:
   if not legal(s+v):rows.append('-1');actual.append(None);continue
   u=v+'3' if fold and ctx(s+v)==reject else v
   assert legal(s+u) and (not fold or ctx(s+u)!=reject)
   actual.append(u)
   z=p+u;child=hist(z);rc=shape[child];im=outer(u[::-1],R)
   if not (rc[0]<=im[0]<=im[1]<=rc[1]):raise ValueError(('shape',p,u,R,rc,im))
   xa,xb=pair(s,par,u)
   ch=pair(child[0],child[1])[0]
   assert xa==prepend(u,ch)
   Y=tail(ch);a,b,c,d=mat(u)
   flag=0
   if xa==pa:
    tag=(('unit',) if not u else (c,d,ch)) if syntactic else anchor_tag(c,d,ch)
    flag=factors.setdefault(tag,len(factors)+1)
    q=ratio(point(1),add(point(d),prod(point(c),Y)))
    scale=prod(q,q)
   else:
    def at(r):
     q=ratio(add(point(1),prod(point(r),A)),add(point(d+r*b),prod(point(c+r*a),Y)))
     return prod(q,q)
    scale=envelope([at(r) for r in R])
   br=(0<len(v)<=spine and v[:-1]==path[:len(v)-1])
   rows.append(f'{ix[child]} {int(br)} {flag} {dy(scale)} 0 {U} 0 {U} {tailid(xa)} {tailid(xb)}')
  boxes_t=[tail(t) for t in tails]
  sort=sorted(boxes_t)
  assert all(a[1]<b[0] for a,b in zip(sort,sort[1:])),(s,par)
  trans.append(actual)
  sides.extend([dy(W),f'{par} {dy(R)} {anch} {len(tails)}',*(dy(t) for t in boxes_t),*rows])
 bands=[[0,U]]+[[k*U//grid,(k+2)*U//grid] for k in range(grid-1)]
 G=[pitch**i for i in range(-width,width+2)]
 lines=[f'FREIMAN_DYADIC_GRAPH_V1 {len(K)} {len(ext)} {-width} {width} {len(bands)} {len(pairs)} 0',
        *(' '.join(map(str,b)) for b in bands),*(' '.join(map(str,b)) for b in pairs),*(dy(point(x)) for x in G),*sides]
 def root(l,r):
  if fold:
   if ctx(l)==reject:l+='3'
   if ctx(r)==reject:r+='3'
  # Fixed defect may be illegal, but its entire DFA suffix must exist.
  u,v=hist(l),hist(r)
  if u not in ix or v not in ix:return None
  def data(w,k):
   a,b,c,d=mat(w);r=F(c,d)
   if not boxes[ix[k]][0]<=r<=boxes[ix[k]][1]:raise ValueError(('seed',w))
   lo,hi=[tail(t) for t in pair(k[0],k[1])]
   dr=ratio(point(1),add(point(d),prod(point(c),lo)))
   return (outer(w,lo),outer(w,hi),prod(dr,dr))
  try:a,b,x=data(l,u);c,d,y=data(r,v)
  except ValueError:return None
  h=add(point(3),add(a,c));g=add(point(3),add(b,d))
  rat=ratio(y,x)
  bins=[i-width for i,(p,q) in enumerate(zip(G,G[1:])) if p<=rat[0]<=rat[1]<=q]
  return dict(l=l,r=r,geom=ix[u]*len(K)+ix[v],bins=bins,lower=[float(t) for t in h],upper=[float(t) for t in g],ratio_interval=[str(t) for t in rat])
 return '\n'.join(lines)+'\n',dict(live_contexts=sorted(live),geometry=K,prototypes=[reps[k] for k in K],forbidden=bans,ext=ext,grid=grid,
     pitch=str(pitch),width=width,depth=depth,spine=spine,root=[root(l,r) for l,r in roots],
     fold=fold, actual_moves=trans, original_geometries=len(original_keys)**2, tags=len(factors),shape_steps=steps,seed_words=sorted({w for lr in roots for w in lr}),
     total_shape_ratio=float(sum(b-a for a,b in shape.values())/sum(b-a for a,b in start.values())))

def main():
 p=argparse.ArgumentParser();p.add_argument('out');p.add_argument('reference');p.add_argument('--fold13',action='store_true');p.add_argument('--depth',type=int,default=4)
 p.add_argument('--spine',type=int,default=10);p.add_argument('--grid',type=int,default=32);p.add_argument('--width',type=int,default=140)
 p.add_argument('--pitch',default='51/50');p.add_argument('--memory',type=int,default=2);p.add_argument('--shape-steps',type=int,default=0);p.add_argument('--syntactic-tags',action='store_true')
 a=p.parse_args();assert U%a.grid==0
 source=json.loads(Path(a.reference+'.json').read_text())
 lines=Path(a.reference+'.dat').read_text().splitlines()
 H=lines[0].split();assert H[0]=='FREIMAN_DYADIC_GRAPH_V1'
 W=source['forbidden'];assert all(w[::-1] in W for w in W)
 assert all(J[0]<=cf(d,t)<=J[1] for d,t in product(S,J))
 pairs=[tuple(map(int,row.split())) for row in lines[1+int(H[5]):1+int(H[5])+int(H[6])]]
 d,m=proof_data(sorted(W),2,source['depth'],source['spine'],source['grid'],source['width'], F(source['pitch']), source['shape_steps'],False,source,pairs,a.fold13)
 if not a.fold13:
  assert m['geometry']==[tuple(x)for x in source['geometry']] and m['ext']==source['ext']
 Path(a.out+'.dat').write_text(d);Path(a.out+'.json').write_text(json.dumps(m,indent=2)+'\n')
 print(sha256(d.encode()).hexdigest(),len(d),'states',len(m['geometry']))
if __name__=='__main__':main()
