"""Independent direct matrix replay of each representative's target row set."""
from old_lost_root import *
r=json.load(open(sys.argv[6]));pick=set(r['expanded']);initial=set(r['initial'])
def matches(H,i,j,f):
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
  for rid in pick:
   gb=rid%K;k=rid//K%W;pair=rid//K//W
   if (a,b,f)!=(pair//2//N,pair//2%N,pair%2):continue
   if not cuts[k]*(pp+qq)<=S*qq<=cuts[k+1]*(pp+qq):continue
   if not (2*gb-K)*rad<=S*K*gg<=(2*gb+2-K)*rad:continue
   for l,h in runs(rid):
    lo,hi=2*l-D,2*h-D
    if (pp+qq)*lo*(2*D)+gg*lo*lo<=zz*(2*D)**2<=(pp+qq)*hi*(2*D)+gg*hi*hi:out.add(rid)
 return out
def branches2(i,n):
 # Literal enumeration from state label. The supplied graph is verified independently by prior parent package.
 res=[]
 for w in words(i,n):
  s=i
  for c in w:s=E[s][int(c)-1];assert s>=0
  for t in (s,part[s],second[s]):
   if t>=0:res.append((w,t,mul(mul(C[i],mat(w)),adj(C[t]))))
 return res

# Independently bind every representative to a verified finite path fragment.
stage=json.load(open(sys.argv[7]));repair=json.load(open(sys.argv[8]))
root=next(x for x in json.load(open(sys.argv[3])) if x['row']==429 and x['atom']==56)
ri=root['row']//K//W//2//N;rj=root['row']//K//W//2%N
from collections import defaultdict
points=defaultdict(set)
paths=[(F(x[0]),F(x[1]),x[-1]) for x in stage[-1]['pieces']]+[(F(a),F(b),v) for a,b,v in repair['repaired']]
for a,b,path in paths:
 T=(a+b)/2;w,v=root['stem'];i,j=ri,rj
 for l,rword,s,t,rid,k,h in path:
  w+=l;v+=rword;i,j=s,t
  points[rid].add((str(T),w,v,i,j,k,h))
assert set(points)==initial
# Verify that each expanded representative is an exact concatenation of
# a previously processed representative and an enumerated legal move.
allpts={int(rid):tuple(xs[0]['point']) for rid,xs in r['records'].items()}
seen=set(initial)
for rid,vals in r['records'].items():
 rid=int(rid);pt=allpts[rid]
 if rid in initial:assert pt in points[rid]
 else:assert rid in seen
 T,w,v,i,j,k,h=pt
 for target,move in vals[0]['destinations'].items():
  target=int(target)
  if target in seen or target not in pick:continue
  d,a,b,u,t=move
  if tuple(allpts[target][:5])==(T,w+a,v+b,u,t):seen.add(target)
assert seen==pick
sets={}
for row,rr in sorted(r['records'].items(),key=lambda t:int(t[0])):
 row=int(row);assert len(rr)==1
 x=rr[0];T,w,v,i,j,k,h=x['point'];T=F(T);sg=(len(w)+len(v))%2
 A=mul(mat(w),adj(C[i]));B=orient(mul(mat(v),adj(C[j])),1,(-1)**sg)
 H=tuple((-1)**len(w)*v for v in mul(mul(tr(A),(0,1,1,3-T)),B));assert row in matches(H,i,j,sg)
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
     for target in matches(K0,s,t,f):found.setdefault(target,d)
  counts.append(cnt)
 assert counts==x['counts']
 assert found=={int(k):v[0] for k,v in x['destinations'].items() if int(k) in pick}
 sets[row]=set(found)
 print(row,sum(counts),'independent corner matches',len(found),flush=True)
live=set(pick)
for k,dead in enumerate(r['removed']):
 assert set(dead)=={row for row in live if not sets[row]&live}
 live-=set(dead)
print('remaining',len(live));assert sorted(live)==r['live']
