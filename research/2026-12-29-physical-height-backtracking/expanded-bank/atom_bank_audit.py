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
def atoms(H,i,j,f,allowed):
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
     if T*lo*(2*D)+gg*lo*lo<=zz*(2*D)**2<=T*hi*(2*D)+gg*hi*hi:
      for atom in range(l,h):
       u0,u1=2*atom-D,2*(atom+1)-D
       if T*u0*(2*D)+gg*u0*u0<=zz*(2*D)**2<=T*u1*(2*D)+gg*u1*u1:out.add((rid,atom))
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


G0=json.load(open(sys.argv[8]));pts={int(k):tuple(v[0]['point']) for k,v in G0['records'].items()};bank=set(pts)
def equation(pt):
 T,w,v,i,j,k,h=pt;T=F(T);sg=(len(w)+len(v))%2
 A=mul(mat(w),adj(C[i]));B=orient(mul(mat(v),adj(C[j])),1,(-1)**sg)
 H=tuple((-1)**len(w)*z for z in mul(mul(tr(A),(0,1,1,3-T)),B))
 return H,i,j,sg
keys={rid:atoms(*equation(pt),{rid}) for rid,pt in pts.items()}
assert all(keys.values())
sets={};counts=0;allrowedges=0
for rid,pt in sorted(pts.items()):
 H,i,j,sg=equation(pt);found=set();coarse=set()
 G,P,Q,Z=H;Z=-Z
 def val(A,B,l):
  a,b=A;c,d=B
  return (-1)**l*(G*a*c+P*a*d+Q*b*c-Z*b*d)
 for d in range(1,int(sys.argv[4])+1):
  for l in range(d+1):
   for _,_,a,s in branches(i,l)[0]:
    for _,_,b,t in branches(j,d-l)[0]:
     counts+=1;f=sg^(d%2)
     a0,a1=[image(i,s,a,k,1) for k in (0,1)]
     b0,b1=[image(j,t,b,k,1,(-1)**sg,(-1)**f) for k in (0,1)]
     v0,v1,v2,v3=val(a0,b0,l),val(a1,b0,l),val(a0,b1,l),val(a1,b1,l)
     K0=(v3-v1-v2+v0,v1-v0,v2-v0,v0)
     actual=atoms(K0,s,t,f,bank)
     coarse|={i for i,k in actual}
     found|={i for i,k in actual if (i,k) in keys[i]}
 assert coarse=={int(k) for k in G0['records'][str(rid)][0]['destinations'] if int(k) in bank}
 allrowedges+=len(coarse)
 sets[rid]=[{'destinations':sorted(found)}]
 print(rid,sorted(keys[rid]),len(coarse),len(found),file=sys.stderr,flush=True)
live,rounds=prune(sets)
print(json.dumps(dict(representative_atoms={k:sorted(v) for k,v in keys.items()},edges={rid:z[0]['destinations'] for rid,z in sets.items()},coarse_edges=allrowedges,atom_edges=sum(len(z[0]['destinations']) for z in sets.values()),pairs=counts,live=live,removed=rounds),indent=2))
