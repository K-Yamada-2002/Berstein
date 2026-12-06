"""Discovery-only V1 input with actual tail-mode changes on nonempty moves.

Mode extrema provide a choice of coordinate system; every generated infinite
iteration lives in the relaxed ambient language. This is not a certificate.
"""
from pathlib import Path
from itertools import product
import json,runpy,sys
from fractions import Fraction as F
from functools import cache
g=runpy.run_path(str(Path(__file__).resolve().parent.parent/'ref/src/generate-selective.py'))
mat,dy,cf,outer,tail,canonical,prepend,add,sub,prod,ratio,point,envelope=(g[x] for x in ['mat','dy','cf','outer','tail','canonical','prepend','add','sub','prod','ratio','point','envelope'])
S='123'; J=(F(1,4),F(4,5)); U=2**48
sources=[Path(f'../mixed/{m}.bans').read_text().strip().split(',') for m in (255328,259392)]
sources=list(map(set,sources)); ambient=set.intersection(*sources)
assert all(len(w)==3 and w[::-1] in ambient for w in ambient)
def good(b,w):return all(x not in w for x in b)
suffixes=tuple(''.join(q) for q in product(S,repeat=2))
live=[]
for bs in sources:
 a=set(suffixes)
 while True:
  b={s for s in a if any(good(bs,s+d) and (s+d)[-2:] in a for d in S)}
  if a==b:break
  a=b
 live.append(a)
@cache
def extreme(m,s,p):
 seen={};w=''
 while (s,p) not in seen:
  seen[s,p]=len(w)
  d=next(d for d in (S[::-1] if p==0 else S) if good(sources[m],s+d) and (s+d)[-2:] in live[m])
  w+=d;s=(s+d)[-2:];p^=1
 k=seen[s,p]
 return canonical(w[:k],w[k:])
keys=[(m,s,p) for m in (0,1) for s in sorted(live[m]) for p in (0,1)]
ix={k:i for i,k in enumerate(keys)}
width=int(sys.argv[3]);P=F(51,50)
base=['']+[''.join(u) for n in range(1,5) for u in product(S,repeat=n)]
switch=bool(int(sys.argv[2]))
E=[(u,0) for u in base]+[(u,1) for u in S] # identical coordinates in both comparisons
pairs=[]
for i,(u,j) in enumerate(E):
 for k,(v,l) in enumerate(E):
  if not u and not v:continue
  if 0<len(u)+len(v)<=4:
   pairs.append((i,k,0))
  elif not (j or l) and 2<=len(u)<=4 and 2<=len(v)<=4 and len(u)+len(v)<=7:
   q,r=sorted([mat(u)[3],mat(v)[3]])
   if 2*r<=3*q:pairs.append((i,k,0))
states=[]; meta=[];trans=0;sw=0
for m,s,p in keys:
 R=outer(s[::-1],J)
 pa,pb=extreme(m,s,p),extreme(m,s,1-p)
 A,B=tail(pa),tail(pb)
 W=envelope([ratio(prod(sub(A,B) if p else sub(B,A),add(point(1),prod(point(r),A))),add(point(1),prod(point(r),B))) for r in R])
 tids={pa:0}
 def tailid(z):return tids.setdefault(z,len(tids))
 rows=[];e=[]
 for u,other in E:
  d=(s+u)[-2:];new=m^other;k=ix.get((new,d,(p+len(u))%2))
  if (other and not switch) or k is None or not good(sources[m],s+u):
   rows.append('-1');e.append(None);continue
  assert good(ambient,s+u)
  assert not other or u
  rc=outer(d[::-1],J)
  a,b,c,dd=mat(u)
  im=outer(u[::-1],R);assert rc[0]<=im[0]<=im[1]<=rc[1],(s,u,d,R,im,rc)
  da,db=extreme(new,d,(p+len(u))%2),extreme(new,d,1-(p+len(u))%2)
  ea,eb=prepend(u,da),prepend(u,db)
  Y=tail(da)
  def at(r):
   q=ratio(add(point(1),prod(point(r),A)),add(point(dd+r*b),prod(point(c+r*a),Y)))
   return prod(q,q)
  scale=point(1) if not u else envelope([at(r) for r in R])
  rows.append(f'{k} 0 {int(not u)} {dy(scale)} 0 {U} 0 {U} {tailid(ea)} {tailid(eb)}')
  e.append(k);trans+=1;sw+=other
 ends=[tail(z) for z in tids]
 assert all(a[1]<b[0] for a,b in zip(sorted(ends),sorted(ends)[1:]))
 states.extend([dy(W),f'{p} {dy(R)} 0 {len(tids)}',*[dy(z) for z in ends],*rows])
 meta.append(dict(state=[m,s,p],endpoints=[pa,pb],tails=list(tids),dest=e))
header=f'FREIMAN_DYADIC_GRAPH_V1 {len(keys)} {len(E)} {-width} {width} 32 {len(pairs)} 0'
G=[dy(point(P**k)) for k in range(-width,width+2)]
bands=[f'{i*U//32} {(i+1)*U//32}' for i in range(32)]
path=sys.argv[1]
def enc(x):return x
Path(path+'.dat').write_text('\n'.join([header,*bands,*(' '.join(map(str,x)) for x in pairs),*G,*states])+'\n')
Path(path+'.json').write_text(json.dumps(dict(pitch=str(P),width=width,geometry=keys,ext=E,ambient=sorted(ambient),modes=[sorted(s) for s in sources],details=meta)))
print(json.dumps(dict(states=len(keys),appends=trans,switched=sw,move_pairs=len(pairs),width=width)))
