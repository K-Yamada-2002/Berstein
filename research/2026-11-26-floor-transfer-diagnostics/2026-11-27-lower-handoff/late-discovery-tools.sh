# Optional discovery/diagnostic variants. None is a verification kernel.
set -euo pipefail
mkdir -p endpoint-return
cat > dynamic-chunks.py <<'END_TOOL_FILE'
from pathlib import Path
s=Path('cached-anchors.cpp').read_text()
a=s.index('  vector<thread> pool;')
b=s.index('  for(auto& worker:pool)worker.join();',a)
s=s[:a]+'''  vector<thread> pool;
  atomic<size_t> work_cursor{0};
  vector<size_t> worked(workers,0);
  for(int worker=0;worker<workers;worker++)pool.emplace_back([&,worker]{
   constexpr size_t block=32;
   for(size_t first=work_cursor.fetch_add(block,memory_order_relaxed);first<work.size();first=work_cursor.fetch_add(block,memory_order_relaxed)){
    size_t last=min(first+block,work.size());worked[worker]+=last-first;
    for(size_t i=first;i<last;++i)check_cell(work[i],removed_by_worker[worker],changed_by_worker[worker]);
   }
  });
''' +s[b:]
Path('cached-dynamic.cpp').write_text(s)
END_TOOL_FILE
cat > expire-components.py <<'END_TOOL_FILE'
from pathlib import Path
s=Path('cached-stoppable.cpp').read_text()
s=s.replace('struct Component{vector<int> front;int left,right;};','struct Component{vector<int> front;int left,right,ordinal;};')
s=s.replace('vector<Component> components;', 'vector<Component> components, expired;')
s=s.replace('Component current{{i},v.left,v.right};','Component current{{i},v.left,v.right,i};')
s=s.replace('auto&c=components[j];if(vertices[c.front[0]].mh+1e-12L<v.ml)continue;', '''auto&c=components[j];if(vertices[c.front[0]].mh+1e-12L<v.ml){
      // Lower midpoint order is nondecreasing. This component cannot pass
      // the existing quick overlap gate again; restore its original order
      // before the adopted-band and witness-selection code.
      expired.push_back(std::move(c));components.erase(components.begin()+j);continue;
     }''')
s=s.replace('   bool did=false;', '''   components.insert(components.end(),make_move_iterator(expired.begin()),make_move_iterator(expired.end()));
   sort(components.begin(),components.end(),[](const Component& a,const Component& b){return a.ordinal<b.ordinal;});
   bool did=false;''')
Path('cached-sweep.cpp').write_text(s)
END_TOOL_FILE
cat > freeze-witnesses.py <<'END_TOOL_FILE'
from pathlib import Path
s=Path('cached-dynamic.cpp').read_text()
a=s.index('  if(!verification_only){\n   auto checkpoint=')
s=s[:a]+'''  // Attempt a sufficient sparse family by freezing the exact paths just chosen.
  // If any path loses its premises, discard its whole parent cell, not just a band.
  // This can miss certificates; every nonempty result still requires independent audit.
  if(getenv("V1_FREEZE_WITNESSES")&&!verification_only){
   int stable_pass=0;
   while(true){
    for(int cell=0;cell<N;++cell){
     uint64_t flags=0;
     for(int t=0;t<T;++t)if(next[cell*T+t])flags|=bandflags[t];
     span[0][cell]=flags;
    }
    for(int lev=1;lev<=lg[B];++lev)for(int g=0;g<S*S;++g)
     for(int k=0;k+(1<<lev)<=B;++k)
      span[lev][g*B+k]=span[lev-1][g*B+k]&span[lev-1][g*B+k+(1<<(lev-1))];
    int changed=0;
    for(int cell=0;cell<N;++cell){
     if(!span[0][cell])continue;
     auto const&path=proofs[cell];
     assert(!path.empty());
     for(auto n:path){
      int lev=lg[n.hi-n.lo+1];
      auto mask=span[lev][n.child*B+n.lo]&span[lev][n.child*B+n.hi-(1<<lev)+1];
      if((mask&n.bits)!=n.bits){
       for(int t=0;t<T;++t){changed+=next[cell*T+t];next[cell*T+t]=0;}
       break;
      }
     }
    }
    removed+=changed;
    cerr<<"fixed-witness pass "<<stable_pass++<<"; removed "<<changed<<"; remaining "<<accumulate(next.begin(),next.end(),0)<<endl;
    if(!changed)break;
   }
   // Use the independent verifier to certify the final mask, not this mode's JSON.
   round_limit=1;
  }
'''+s[a:]
Path('cached-frozen.cpp').write_text(s)
END_TOOL_FILE
cat > targeted-grafts.py <<'END_TOOL_FILE'
from fractions import Fraction as Q
import json,os,subprocess,sys
from pathlib import Path
mask,l,h,r,source,name=sys.argv[1:7];low,high=Q(l),Q(h)
pool=json.loads(Path(source).read_text())
def gaps():
 a=low;out=[]
 for b,c in sorted((Q(x[0]),Q(x[1])) for x in pool):
  if b>a and a<high:out.append((a,min(b,high)))
  a=max(a,c)
 if a<high:out.append((a,high))
 return [g for g in out if g[1]>g[0]]
for d in (5,6,7):
 G=gaps();print(d,'left',[(float(a),float(b))for a,b in G],flush=True)
 if not G:break
 if len(G)>15:break
 for i,(a,b) in enumerate(G):
  e=min(Q('0.000000002'),(b-a)/20)
  env=os.environ|{'BIND_ROOTS':r,'BIND_EXACT_RANGE':f'{max(low,a-e)},{min(high,b+e)}'}
  path=f'{name}-part-{d}-{i}.json'
  try:subprocess.run([sys.executable,'../source/bind-narrow.py','candidate',mask,'seven',str(d),path],env=env,timeout=45,check=True)
  except (subprocess.TimeoutExpired,subprocess.CalledProcessError) as e:print(e,flush=True);continue
  pool.extend(json.loads(Path(path).read_text()))
  Path(name+'.json').write_text(json.dumps(pool)+'\n')
print('final',[(float(a),float(b))for a,b in gaps()])
END_TOOL_FILE
cat > endpoint-return/generate-return.py <<'END_TOOL_FILE'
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
def proof_data(bans,memory,depth,spine,grid,width,pitch,steps,syntactic):
 P=sorted({b[:i] for b in bans for i in range(len(b))},key=lambda p:(-len(p),p))
 def ctx(w):return next(p for p in P if w.endswith(p))
 def legal(w):return not any(b in w for b in bans)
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
 roots=[('12123121231211','2123313312111'),('1212312123122','2123313312121'),('1211','1311'),('1221','1332'),('11', '11'),('12', '21'),('12', '22'),('12', '23'),('133', '21')]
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
 ext=['']
 for n in range(1,depth+1):ext.extend(chains(n))
 if spine:
  for p in reps.values():
   x,c=cyc(ctx(p),len(p)%2==0)
   b=(x+c*(spine+1))[:spine]
   for i in range(spine):ext.extend(b[:i]+d for d in S)
 # Known exact paired return at the rational target 41/10.
 # Use all phase rotations of the two periodic blocks and both orientations.
 u,v='23112311','1111112221'
 direct=set()
 for a in range(4):
  for b in range(10):
   x,y=u[a:]+u[:a],v[b:]+v[:b]
   direct.add((x,y));direct.add((y,x))
 for a,b in sorted(direct):
  ext.extend((a,b))
 ext=list(dict.fromkeys(ext))
 pairs=[(i,j,0 if len(u)+len(v)<=depth else 1)
   for i,u in enumerate(ext) for j,v in enumerate(ext) if
   0<len(u)+len(v)<=depth or (0<len(u)==len(v)<=spine)]
 move_index={w:i for i,w in enumerate(ext)}
 present=set(pairs)
 periodic=[(move_index[a],move_index[b],0) for a,b in sorted(direct)]
 pairs.extend(p for p in periodic if p not in present)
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
  for u in ext:
   if not legal(s+u):rows.append('-1');continue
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
   br=(0<len(u)<=spine and u[:-1]==path[:len(u)-1])
   rows.append(f'{ix[child]} {int(br)} {flag} {dy(scale)} 0 {U} 0 {U} {tailid(xa)} {tailid(xb)}')
  boxes_t=[tail(t) for t in tails]
  sort=sorted(boxes_t)
  assert all(a[1]<b[0] for a,b in zip(sort,sort[1:])),(s,par)
  sides.extend([dy(W),f'{par} {dy(R)} {anch} {len(tails)}',*(dy(t) for t in boxes_t),*rows])
 bands=[[0,U]]+[[k*U//grid,(k+2)*U//grid] for k in range(grid-1)]
 G=[pitch**i for i in range(-width,width+2)]
 lines=[f'FREIMAN_DYADIC_GRAPH_V1 {len(K)} {len(ext)} {-width} {width} {len(bands)} {len(pairs)} 0',
        *(' '.join(map(str,b)) for b in bands),*(' '.join(map(str,b)) for b in pairs),*(dy(point(x)) for x in G),*sides]
 def root(l,r):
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
 return '\n'.join(lines)+'\n',dict(geometry=K,prototypes=[reps[k] for k in K],forbidden=bans,ext=ext,grid=grid,
     pitch=str(pitch),width=width,depth=depth,spine=spine,root=[root(l,r) for l,r in roots],
     tags=len(factors),shape_steps=steps,seed_words=sorted({w for lr in roots for w in lr}),
     total_shape_ratio=float(sum(b-a for a,b in shape.values())/sum(b-a for a,b in start.values())))

def main():
 p=argparse.ArgumentParser();p.add_argument('out');p.add_argument('language');p.add_argument('--depth',type=int,default=4)
 p.add_argument('--spine',type=int,default=10);p.add_argument('--grid',type=int,default=32);p.add_argument('--width',type=int,default=140)
 p.add_argument('--pitch',default='51/50');p.add_argument('--memory',type=int,default=2);p.add_argument('--shape-steps',type=int,default=0);p.add_argument('--syntactic-tags',action='store_true')
 a=p.parse_args();assert U%a.grid==0
 W=a.language.split(',') if not a.language.endswith('.json') else json.loads(Path(a.language).read_text())
 if isinstance(W,dict):W=W['forbidden']
 W=list(set(W));assert all(w[::-1] in W for w in W)
 assert all(J[0]<=cf(d,t)<=J[1] for d,t in product(S,J))
 d,m=proof_data(sorted(W),a.memory,a.depth,a.spine,a.grid,a.width,F(a.pitch),a.shape_steps,a.syntactic_tags)
 Path(a.out+'.dat').write_text(d);Path(a.out+'.json').write_text(json.dumps(m,indent=2)+'\n')
 print(sha256(d.encode()).hexdigest(),len(d),'states',len(m['geometry']),m['root'])
if __name__=='__main__':main()
END_TOOL_FILE
cat > endpoint-return/audit-return-semantics.py <<'END_TOOL_FILE'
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
 assert set(S)==set(''.join(X)) and set(bans)=={w[::-1] for w in bans}
 depth=m['depth'];spine=m['spine'];grid=m['grid'];N=m['width'];pitch=F(m['pitch'])
 mem=len(keys[0][2]);H=max(mem,max(map(len,P)))
 def ctx(w):return max((p for p in P if w.endswith(p)),key=len)
 def good(w):return all(b not in w for b in bans)
 def key(w):return ctx(w),len(w)%2,w[-mem:]
 Ikeys={k:i for i,k in enumerate(keys)}
 assert len(Ikeys)==len(keys)
 assert set(keys)=={key(w) for n in range(mem,H+2) for w in map(''.join,product(S,repeat=n)) if good(w)}
 assert all(good(s) for s in P)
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
 shapes={k:base_shape(k) for k in keys}
 seeds={}
 for w in m.get('seed_words',[]):
  k=key(w)
  if k not in shapes:continue
  _,_,a,b=matrix(w);r=F(a,b)
  if shapes[k][0]<=r<=shapes[k][1]:seeds.setdefault(k,[]).append((r,r))
 for _ in range(m.get('shape_steps',0)):
  child={k:seeds.get(k,[])[:] for k in keys}
  for k,w in zip(keys,words):
   for d in S:
    if good(k[0]+d):child[key(w+d)].append(hull(d,shapes[k]))
  new={k:(min(v[0] for v in a),max(v[1] for v in a)) if a else base_shape(k)
       for k,a in child.items()}
  for k in keys:enclose(shapes[k],new[k])
  shapes=new
 def state_shape(k):return shapes[k]

 def ends(s,par,u):
  a,b=(periodic(ctx(s+u),q) for q in (not (par+len(u))%2,(par+len(u))%2!=0))
  return (u+a[0],a[1]),(u+b[0],b[1])
 sn,en,first,last,tn,pn,root=map(int,(next(I) for _ in range(7)))
 assert (sn,en,first,last,tn,root)==(len(keys),len(X),-N,N,grid,0)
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
 left='23112311';right='1111112221'
 A={left[j:]+left[:j] for j in range(len(left))}
 C={right[j:]+right[:j] for j in range(len(right))}
 assert A|C<=set(X)
 for i,a in enumerate(X):
  for j,b in enumerate(X):
   if (a in A and b in C) or (a in C and b in A):expected.add((i,j,0))
 assert B==expected
 for k in range(first,last+2):enclose(box(I,True),(pitch**k,)*2)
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
  for u in X:
   id=int(next(I))
   if not good(s+u):
    assert id==-1
    continue
   flag,t=int(next(I)),int(next(I));Sout=box(I,True)
   assert box(I)==box(I)==(0,1)
   lr=int(next(I)),int(next(I))
   j=key(p+u);assert id==Ikeys[j]
   ap,ak=periodic(s,sign==0);sp=(ap+ak*(spine+1))[:spine]
   assert flag==int(0<len(u)<=spine and sp[:len(u)-1]==u[:-1])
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
END_TOOL_FILE
python3 dynamic-chunks.py
python3 - <<'STOPPABLE'
from pathlib import Path
s=Path("cached-dynamic.cpp").read_text().replace(' if(round_limit&&round>=round_limit){round_limit_reached=true;break;}', ' if((round_limit&&round>=round_limit)||(!verification_only&&ifstream(string(argv[2])+".stop"))){round_limit_reached=true;break;}')
Path("cached-stoppable.cpp").write_text(s)
STOPPABLE
python3 expire-components.py
c++ -O3 -std=c++17 -pthread cached-sweep.cpp -o cached-sweep
