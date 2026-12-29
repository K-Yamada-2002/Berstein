"""Representative-point graph diagnostic for candidate repeated robust boxes.
Edges are exact existence for one particular height point, not universal row covers.
"""
from old_lost_root import *
from collections import defaultdict
r=json.load(open(sys.argv[6]));repair=json.load(open(sys.argv[7]));p=next(x for x in json.load(open(sys.argv[3])) if x['row']==429 and x['atom']==56)
row=p['row'];w0,v0=p['stem'];i0=row//K//W//2//N;j0=row//K//W//2%N
paths=[(F(x[0]),F(x[1]),x[-1]) for x in r[-1]['pieces']]+[(F(a),F(b),x) for a,b,x in repair['repaired']]
representatives=defaultdict(list)
for a,b,path in paths:
 T=(a+b)/2;w,v=w0,v0;i,j=i0,j0
 for l,r,u,t,rid,k,h in path:
  w+=l;v+=r;i,j=u,t
  x=(T,w,v,i,j,k,h)
  if x not in representatives[rid]:representatives[rid].append(x)
pick=set(representatives)
def matches(H,i,j,f,allowed):
 g,p,q,z=H;z=-z;T=p+q
 if not p>0 or not q>0:return set()
 x,y=HULL[i];u,v=HULL[j]
 if f:u,v=-v,-u
 if not x*p+u*q+x*u*g+T*F(1,10**8)<=z<=y*p+v*q+y*v*g-T*F(1,10**8):return set()
 rad=R[j]*p+R[i]*q
 if S*abs(g)>rad:return set()
 out=set()
 for a,b,pp,qq,gg,zz in [(i,j,p,q,g,z),(j,i,q,p,(-1)**f*g,(-1)**f*z)]:
  if qq>pp:continue
  k=bisect_left(cuts,F(S*qq,T))
  for k in (k-1,k):
   if not 0<=k<W or not cuts[k]*T<=qq*S<=cuts[k+1]*T:continue
   for gb in range(K):
    if not (2*gb-K)*rad<=S*K*gg<=(2*gb+2-K)*rad:continue
    rid=rowid(a,b,f,k,gb)
    if allowed is not None and rid not in allowed:continue
    for l,h in runs(rid):
     lo,hi=2*l-D,2*h-D
     if T*lo*(2*D)+gg*lo*lo<=zz*(2*D)**2<=T*hi*(2*D)+gg*hi*hi:out.add(rid)
 return out
@lru_cache(None)
def branches2(i,n):
 res=[]
 for w in words(i,n):
  s=i
  for c in w:s=E[s][int(c)-1];assert s>=0
  for t in (s,part[s],second[s]):
   if t>=0:res.append((w,t,mul(mul(C[i],mat(w)),adj(C[t]))))
 return res
def check(rid,x,allowed):
 T,w,v,i,j,k,h=x;sg=(len(w)+len(v))%2
 A=mul(mat(w),adj(C[i]));B=orient(mul(mat(v),adj(C[j])),1,(-1)**sg)
 H=tuple((-1)**len(w)*v for v in mul(mul(tr(A),(0,1,1,3-T)),B));assert rid in matches(H,i,j,sg,{rid})
 found={};counts=[]
 for d in range(1,int(sys.argv[4])+1):
  cnt=0
  for l in range(d+1):
   for a,s,A in branches2(i,l):
    for b,t,B in branches2(j,d-l):
     cnt+=1;f=sg^(d%2);V=orient(B,(-1)**sg,(-1)**f)
     K0=tuple((-1)**l*v for v in mul(mul(tr(A),H),V))
     for target in matches(K0,s,t,f,allowed):found.setdefault(target,[d,a,b,s,t])
  counts.append(cnt)
 return dict(point=[str(T),w,v,i,j,k,h],counts=counts,destinations=found)
def prune(sets):
 live=set(sets)
 rounds=[]
 while True:
  dead=[rid for rid in live if any(not set(z['destinations'])&live for z in sets[rid])]
  if not dead:break
  live-=set(dead);rounds.append(sorted(dead))
 return sorted(live),rounds


bank_data=json.load(open(sys.argv[8]));bank=set(bank_data['live'])
def all_children(x,allowed):
 T,w,v,i,j,k,h=x;sg=(len(w)+len(v))%2
 A=mul(mat(w),adj(C[i]));B=orient(mul(mat(v),adj(C[j])),1,(-1)**sg)
 H=tuple((-1)**len(w)*z for z in mul(mul(tr(A),(0,1,1,3-T)),B))
 G,P,Q,Z=H;Z=-Z
 def val(A,B,l):
  a,b=A;c,d=B
  return (-1)**l*(G*a*c+P*a*d+Q*b*c-Z*b*d)
 for d in range(1,int(sys.argv[4])+1):
  for l in range(d+1):
   for _,_,a,s in branches(i,l)[0]:
    for _,_,b,t in branches(j,d-l)[0]:
     f=sg^(d%2)
     a0,a1=[image(i,s,a,k,1) for k in (0,1)]
     b0,b1=[image(j,t,b,k,1,(-1)**sg,(-1)**f) for k in (0,1)]
     v0,v1,v2,v3=val(a0,b0,l),val(a1,b0,l),val(a0,b1,l),val(a1,b1,l)
     K0=(v3-v1-v2+v0,v1-v0,v2-v0,v0)
     for rid in sorted(matches(K0,s,t,f,allowed)):yield (rid,a,b,s,t),(T,w+a,v+b,s,t,0,0)
def test(rid,pt,horizon,cap):
 n=0;best=[];finished=True;memo=set()
 def dfs(x,path):
  nonlocal n,best,finished
  if len(path)>len(best):best=path
  if len(path)==horizon:return True
  key=(x,len(path))
  if key in memo:return False
  if n>=cap:finished=False;return False
  n+=1
  for move,y in all_children(x,bank):
   if dfs(y,path+[move]):return True
   if not finished:return False
  memo.add(key);return False
 ok=dfs(pt,[])
 return dict(row=rid,horizon=horizon,success=ok,exhaustive_failure=(not ok and finished),nodes=n,best=best)
out=[]
for rid in sorted(bank):
 pt=bank_data['records'][str(rid)][0]['point'];pt=(F(pt[0]),*pt[1:])
 z=test(rid,pt,int(sys.argv[9]),int(sys.argv[10]));out.append(z);print(rid,z['success'],z['exhaustive_failure'],z['nodes'],len(z['best']),file=sys.stderr,flush=True)
print(json.dumps(out,indent=2))
