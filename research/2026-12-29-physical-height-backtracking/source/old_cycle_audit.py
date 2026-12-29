"""Independent direct matrix replay of each representative's target row set."""
from old_lost_root import *
r=json.load(open(sys.argv[6]));pick=set(r['family'])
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
for x in r['rows']:
 T=F(x['height']);w,v=x['stems'];i,j=x['states'];sg=(len(w)+len(v))%2
 A=mul(mat(w),adj(C[i]));B=orient(mul(mat(v),adj(C[j])),1,(-1)**sg)
 H=tuple((-1)**len(w)*v for v in mul(mul(tr(A),(0,1,1,3-T)),B))
 assert x['row'] in matches(H,i,j,sg)
 found={};counts=[]
 for d in range(1,int(sys.argv[4])+1):
  cnt=0
  for l in range(d+1):
   for a,s,A in branches2(i,l):
    for b,t,B in branches2(j,d-l):
     cnt+=1;f=sg^(d%2);V=orient(B,(-1)**sg,(-1)**f)
     K0=tuple((-1)**l*v for v in mul(mul(tr(A),H),V))
     for target in matches(K0,s,t,f):found.setdefault(target,d)
  counts.append(cnt)
 assert counts==x['counts']
 assert found=={int(k):v[0] for k,v in x['returns'].items()}
 print(x['row'],sum(counts),'direct matrix matches',found)
