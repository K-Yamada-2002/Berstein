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

# Extend the fixed representative bank by whole outgoing row queries, picking
# the first actual reachable representative whenever a new row is recorded.
# The bank is only a necessary-condition diagnostic, even if cycles remain.
limit=int(sys.argv[8]); allpoints={rid:xs[0] for rid,xs in sorted(representatives.items())}
records={};waves=[];queue=list(sorted(allpoints))
while queue and len(records)<limit:
 rid=queue.pop(0)
 pt=allpoints[rid]
 result=check(rid,pt,None);records[rid]=[result]
 T,w,v,i,j,k,h=pt
 for target,move in sorted(result['destinations'].items()):
  if target in allpoints or len(allpoints)>=limit:continue
  d,a,b,u,t=move
  allpoints[target]=(T,w+a,v+b,u,t,0,0)
  queue.append(target)
 print('row',rid,'edges',len(result['destinations']),'bank',len(allpoints),'processed',len(records),file=sys.stderr,flush=True)
assert all(rid in records for rid in allpoints)
live,rounds=prune(records)
print(json.dumps(dict(limit=limit,initial=sorted(pick),expanded=sorted(allpoints),live=live,removed=rounds,records=records),indent=2))
