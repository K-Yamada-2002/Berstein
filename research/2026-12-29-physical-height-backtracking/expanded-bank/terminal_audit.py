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
 found={};counts=[];G,P,Q,Z=H;Z=-Z
 def val(A,B,l):
  a,b=A;c,d=B
  return (-1)**l*(G*a*c+P*a*d+Q*b*c-Z*b*d)
 for d in range(1,int(sys.argv[4])+1):
  cnt=0
  for l in range(d+1):
   for _,_,a,s in branches(i,l)[0]:
    for _,_,b,t in branches(j,d-l)[0]:
     cnt+=1;f=sg^(d%2)
     a0,a1=[image(i,s,a,k,1) for k in (0,1)]
     b0,b1=[image(j,t,b,k,1,(-1)**sg,(-1)**f) for k in (0,1)]
     v0,v1,v2,v3=val(a0,b0,l),val(a1,b0,l),val(a0,b1,l),val(a1,b1,l)
     K0=(v3-v1-v2+v0,v1-v0,v2-v0,v0)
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


graph=json.load(open(sys.argv[8])); paths=json.load(open(sys.argv[9]))
bank=set(graph['live'])
out=[]
for row in paths:
 rid=row['row'];pt=graph['records'][str(rid)][0]['point']
 T,w,v,i,j,k,h=pt;T=F(T)
 last=rid
 for dest,a,b,s,t in row['best']:
  last=dest;w+=a;v+=b;i,j=s,t
 point=(T,w,v,i,j,0,0)
 record=check(last,point,None)
 # At a maximal failed leaf all available next branches are outside bank.
 assert not set(record['destinations'])&bank
 # Compare row configuration against its designated representative.
 def coords(T,w,v,i,j,row):
  sg=(len(w)+len(v))%2
  A=mul(mat(w),adj(C[i]));B=orient(mul(mat(v),adj(C[j])),1,(-1)**sg)
  g,p,q,z=tuple((-1)**len(w)*x for x in mul(mul(tr(A),(0,1,1,3-T)),B));z=-z
  pair=row//K//W; a,b=pair//2//N,pair//2%N
  if (i,j)!=(a,b) or p<q:
   i,j,p,q,g,z=j,i,q,p,(-1)**sg*g,(-1)**sg*z
  assert (i,j)==(a,b) and p>=q
  R0=R[j]*p+R[i]*q
  return [str(F(q,p+q)),str(F(g,R0)),str(F(z,p+q))]
 ref=graph['records'][str(last)][0]['point']; reference=(F(ref[0]),*ref[1:5])
 a=coords(*reference,last);b=coords(T,w,v,i,j,last)
 out.append(dict(original=rid,terminal=last,returns=len(row['best']),outside=len(record['destinations']),outside_rows=record['destinations'],counts=record['counts'],coordinates=['small_width_fraction','scaled_angle','scaled_height_rhs'],representative=a,arrived=b))
 print(rid,last,len(row['best']),len(record['destinations']),[float(F(y)-F(x)) for x,y in zip(a,b)],file=sys.stderr)
print(json.dumps(out,indent=2))
