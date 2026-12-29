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
    if rid not in allowed:continue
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
sets={}
for rid,xs in sorted(representatives.items()):
 sets[rid]=[check(rid,xs[0],pick)]
 print('row',rid,'points',len(xs),'destinations',len(sets[rid][0]['destinations']),file=sys.stderr,flush=True)
live,rounds=prune(sets);print('FIRST',len(pick),len(live),[len(x) for x in rounds],file=sys.stderr)
# For survivors require at least one destination *for each represented height*, not just one row sample.
for rid in live:
 for x in representatives[rid][1:]:
  sets[rid].append(check(rid,x,set(live)))
  if not sets[rid][-1]['destinations']:break
live2,rounds2=prune(sets);print('ALL',len(live2),[len(x) for x in rounds2],file=sys.stderr)
print(json.dumps(dict(initial=sorted(pick),counts={rid:len(xs) for rid,xs in representatives.items()},first_live=live,first_removed=rounds,more_live=live2,more_removed=rounds2,results=sets),indent=2))
