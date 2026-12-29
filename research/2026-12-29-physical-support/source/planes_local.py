import json,sys
from pathlib import Path
from functools import lru_cache
sys.path.insert(0,str(Path(__file__).resolve().parent))
from planes import add,mul,sub,dot,polytope,remove,meet,P,Q,G,Z
from itertools import combinations
from fractions import Fraction as F
cfg=json.load(open(sys.argv[1]));S=cfg['unit'];D=cfg['grid'];cuts=cfg['cuts'];W=len(cuts)-1;N=len(cfg['charts']);E=cfg['edges'];C=cfg['charts'];radii=cfg['radii'];K=4
rows=[]
for line in open(sys.argv[2]):
 m=int(line);run=[];a=0
 while a<D:
    if not m>>a&1:a+=1;continue
    b=a+1
    while b<D and m>>b&1:b+=1
    run.append((a,b));a=b
 rows.append(run)
def rid(i,j,s,k):return (((i*N+j)*2+(s<0))*W+k)
def box(i,j,s,k,a,b,coeff,gb=None):
 p,q,g,z=coeff;total=add(p,q);r=add(mul(radii[j],p),mul(radii[i],q))
 def qmin(v,d):return sub(mul(S*d,q),mul(v,total))
 def lower(u,d):return sub(mul(d*d,z),mul(u,add(mul(d,total),mul(u,g))))
 if gb is None:
    shape=(add(r,mul(S,g)),sub(r,mul(S,g)))
    return (qmin(cuts[k],1),mul(-1,qmin(cuts[k+1],1)),*shape,lower(2*a-D,2*D),mul(-1,lower(2*b-D,2*D)))
 n=100000;infl=10000
 gl=(2*gb-K)*infl-K;gh=(2*(gb+1)-K)*infl+K;den=K*infl
 shape=(sub(mul(S*den,g),mul(gl,r)),sub(mul(gh,r),mul(S*den,g)))
 return (qmin(cuts[k]*n-S,n),mul(-1,qmin(cuts[k+1]*n+S,n)),*shape,lower((2*a-D)*n-2*D,2*D*n),mul(-1,lower((2*b-D)*n+2*D,2*D*n)))
@lru_cache(None)
def transform(i,w,t,old,new):
 j=i
 for d in w:j=E[j][int(d)-1];assert j>=0
 assert t in (j,cfg['partial'][j],cfg['second'][j])
 a,b,c,d=C[t];e,f,g,h=C[i]
 def app(q):
    x,y=d*q*new-b,a-c*q*new
    for m in w[::-1]:x,y=y,x+int(m)*y
    return old*(e*x+f*y),g*x+h*y
 return app(0),app(1)
def pull(i,j,sign,x,y,u,v):
 parity=(-1)**(len(x)+len(y))*sign
 l0,l1=transform(i,x,u,1,1);r0,r1=transform(j,y,v,sign,parity)
 def val(L,R):
    a,b=L;c,d=R
    return mul((-1)**len(x),(a*d,b*c-a*d,a*c,-b*d))
 h=val(l0,r0);p=sub(val(l1,r0),h);q=sub(val(l0,r1),h);g=sub(sub(val(l1,r1),h),add(p,q))
 return [(u,v,parity,(p,q,g,mul(-1,h))),(v,u,parity,(q,p,mul(parity,g),mul(-parity,h)))]

with open(sys.argv[4]) as f:
 n,T=map(int,f.readline().split());assert n==N
 support=[]
 for _ in range(n):
  k,*v=map(int,f.readline().split());assert k*2==len(v)
  support.append(list(zip(v[::2],v[1::2])))
checks=0
def has_interior(hs):
    V={meet(hs,*c) for c in combinations(hs,3)}-{None}
    if len(V)<4:return False
    return all(any(dot(h,v)>0 for v in V) for h in hs)
def impossible(todo,i,j,sign):
 global checks
 for hs,vs in todo:
  for a,b in support[i]:
   for c,d in support[j]:
    if sign<0:c,d=-d,-c
    lo=add(add(mul(T*T,G),mul(-T*c,P)),add(mul(-T*a,Q),mul(-a*c,Z)))
    hi=add(add(mul(-T*T,G),mul(T*d,P)),add(mul(T*b,Q),mul(b*d,Z)))
    if max(dot(lo,v) for v in vs)<=0 or max(dot(hi,v) for v in vs)<=0:continue
    checks+=1
    if has_interior(hs+(lo,hi)):return False
 return True
accepted=0;pieces=0
for line in open(sys.argv[3]):
 row,atom,*hints=line.split();row,atom=map(int,(row,atom));gb=None
 k=row%W;sign=(-1)**((row//W)%2);j=(row//W//2)%N;i=(row//W//2)//N
 todo=[polytope(box(i,j,sign,k,atom,atom+1,(P,Q,G,Z),gb))]
 for h in hints:
    if not todo:break
    x,y,u,v=h.split('/');x='' if x=='-' else x;y='' if y=='-' else y
    u,v=int(u),int(v)
    for a,b,s,coeff in pull(i,j,sign,x,y,u,v):
        for qbin in range(W):
            for l,r in rows[rid(a,b,s,qbin)]:
                walls=box(a,b,s,qbin,l,r,coeff)
                if any(all(dot(f,vv)<=0 for _,vs in todo for vv in vs) for f in walls):continue
                todo=[x for poly in todo for x in remove(poly,walls)];pieces+=len(todo)
 assert impossible(todo,i,j,sign),(row,atom)
 accepted+=1
print(json.dumps(dict(accepted=accepted,fragments=pieces,support_intersections=checks),sort_keys=True))
