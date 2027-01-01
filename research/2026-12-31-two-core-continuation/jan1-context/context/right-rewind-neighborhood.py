"""Independent uniform local repair certificate for fixed predecessor
context. Replace right last digit 3 by 2 and append left 3. The virtual
old right tail identity is z-1, since [3,z-1]=[2,z]. Exact outward
source parameter boxes and donor cell projection; no global proof."""
from pathlib import Path
from fractions import Fraction as F
from hashlib import sha256
import json
Q=1<<40;N=42;W=419;D=208
p=Path('../rescache/state/chart');assert sha256(p.read_bytes()).hexdigest()=='8ebf9c3df98756f5f58741be21344aa61a2c9217ef153b046f2f0f9d34a775fd'
S=p.read_text().splitlines();chart=[list(map(int,l.split()))for l in S[1:43]]
partial=list(map(int,S[44].split()));cuts=[F(int(z),Q)for z in S[43].split()[::64]]
R=json.load(open('../obstruction-main/witness.json'));w=R['witness']
old=[w['left']['word'],w['right']['word']];new=[old[0]+'3',old[1][:-1]+'2']
assert old[1][-1]=='3'
roots=[w['left']['root'],w['right']['root']]
language=json.load(open('../obstruction-main/language.json'));bans=language['bans']+language['extra']
def path(side,word):
 i=(1,32)[roots[side]];prefix=('111111','1231')[roots[side]];mass=0
 for d in map(int,word):
  mass+=1+30*(d==2 and i in (4,5,6,15,16,17,24))
  i=chart[i][d-1];assert i>=0
 assert not any(b in prefix+word for b in bans)
 return i,mass
oldpath=[path(s,u)for s,u in enumerate(old)];newpath=[path(s,u)for s,u in enumerate(new)]
assert [r[0]for r in oldpath]==[20,22]
assert [r[0]for r in newpath]==[27,15]
oldmass=sum(r[1]for r in oldpath);newmass=sum(r[1]for r in newpath)
assert (oldmass,newmass)==(113,114)
# Independent literal-monitor residual check: the direct activated patterns
# are exactly state-conditioned from the two pinned ordinary contexts.
trig={i:['211312112']for i in [8,11,13,22,27,30,31,33]}
trig.update({i:['121311231']for i in [7,18,19,20]})
def live(side,word):
 i=(1,32)[roots[side]];S=set()
 for d in word:
  S={u[1:]for u in S.union(trig.get(i,()))if u[0]==d}
  assert '' not in S
  i=chart[i][int(d)-1];assert i>=0
 return i,sorted(S)
assert live(0,new[0])==(27,[])
assert live(1,new[1])==(15,['1311231'])
assert partial[15]==36 and chart[36][0]==-1
assert all(a==b or b==-1 for a,b in zip(chart[15][:3],chart[36][:3]))
ancestor=path(1,old[1][:-1])[0]
assert chart[ancestor][2]==22 and chart[ancestor][1]==15
# Donor right partial rejects first digit 1, so both monitor residual
# allowances are 19; this is not a relaxed rank check.
row,z=1289870,204;g,k=divmod(row,W);a,b=divmod(g//2,N)
assert (a,b,g%2)==(36,27,0)
# Actual old source parameters are strictly inside the original declared
# box; choose symmetric smaller rational neighborhood.
rL=F(w['left']['p'],w['left']['q']);rR=F(w['right']['p'],w['right']['q'])
rho0,rho1=map(F,w['source_ratio']);rho=(rho0+rho1)/2
t=F(w['normalized_height'])
# Interval algebra with signs explicitly handled. Old mapped virtual
# values can be negative when changing 3 to 2 on the right arm.
def plus(a,b):return a[0]+b[0],a[1]+b[1]
def minus(a,b):return a[0]-b[1],a[1]-b[0]
def mul(a,b):
 v=[x*y for x in a for y in b];return min(v),max(v)
def div(a,b):
 assert b[0]>0
 return mul(a,(1/b[1],1/b[0]))
def point(t):return t,t
def reflect(a):return 1-a[1],1-a[0]
def image(i,R,T):
 m0,m1,M0,M1=[F(x,Q)for x in chart[i][5:9]]
 m=(m0,m1);M=(M0,M1)
 return mul(div(minus(T,m),minus(M,m)),div(plus(point(F(1)),mul(R,M)),plus(point(F(1)),mul(R,T))))
def arm(src,dst,r,side):
 l=tuple(F(x,Q)for x in chart[dst][5:7]);h=tuple(F(x,Q)for x in chart[dst][7:9])
 if side==0:
  # Appended digit3 reverses order.
  L=image(src,r,(1/(3+h[1]),1/(3+h[0])))
  H=image(src,r,(1/(3+l[1]),1/(3+l[0])))
 else:
  # Old right tail virtual value z-1. Reflect since original sign=1.
  L=reflect(image(src,r,minus(h,point(F(1)))))
  H=reflect(image(src,r,minus(l,point(F(1)))))
 assert L[1]<H[0]
 return L,H
def project(X,Y,R,q):
 xx=plus(mul(point(1-q),X[0]),mul(point(q),X[1]))
 yy=plus(mul(point(1-q),Y[0]),mul(point(q),Y[1]))
 lo=min((xx[0]+r*yy[0])/(1+r)for r in R)
 hi=max((xx[1]+r*yy[1])/(1+r)for r in R)
 return lo,hi
results=[]
for power in (5,6,7,8,9,10,11,12):
 e=F(1,10**power);L=(rL-e,rL+e);Rr=(rR-e,rR+e);R=(rho-e,rho+e)
 if not R[0]<=rho0<=rho1<=R[1]:continue
 X=arm(20,27,L,0);Y=arm(22,36,Rr,1)
 dx=minus(X[1],X[0]);dy=minus(Y[1],Y[0]);dy_dx=mul(R,div(dy,dx))
 # Donor first axis is right, whose new ratio >1 relative left.
 if dy_dx[0]<=1:continue
 reciprocal=1/dy_dx[1],1/dy_dx[0]
 # The actual old-normalized coordinate decreases physically while
 # both donor stems have even physical length: reflect the donor cell.
 q0,q1=F(D-z-1,D),F(D-z,D)
 inward=(project(X,Y,R,q0)[1],project(X,Y,R,q1)[0])
 contained=cuts[k]<reciprocal[0]<=reciprocal[1]<cuts[k+1] and inward[0]<t-e<=t+e<inward[1]
 results.append(dict(radius=str(e),ratio_reciprocal=list(map(str,reciprocal)),bin_bounds=list(map(str,(cuts[k],cuts[k+1]))),
 inward_source_band=list(map(str,inward)),target_band=list(map(str,(t-e,t+e))),passes=contained))
# Independent rank computation for exact fixed cell: search old rows
# and every rank increment. Compulsory flags are absent in pair plan.
with Path('../rescache/state/rows').open()as f:
 for i,l in enumerate(f):
  if i!=row:continue
  V=list(map(int,l.split()));assert any(a<=z<b for a,b in zip(V[::2],V[1::2]));break
rank=1;trace=[]
for filename in ('lowres','bres'):
 with Path('../rescache/state',filename).open()as f:
  for l in f:
   a,b,*_=l.split(None,2)
   if int(b)!=row:continue
   g=[int(v)for v in l.split()[2:]]
   if any(x<=z<y for x,y in zip(g[::2],g[1::2])):
    assert int(a)==rank;rank+=1;trace.append([filename,int(a)])
assert rank==5
with Path('pair-live.plan').open()as f:
 for _ in range(5):next(f)
 for l in f:
  a,b,c,d,e=map(int,l.split());assert e>=0
best=next(v for v in results if v['passes'])
print(json.dumps(dict(old_words=old,new_words=new,old_states=[20,22],right_ancestor_state=ancestor,new_ordinary_states=[27,15],new_chart=[27,36],
 weight=[oldmass,newmass],row=row,cell=z,rank=rank,allowance=19,rank_trace=trace,
 results=results,first_passing_radius=best['radius'],scope='uniform source neighborhood conditioned on specified actual monitor predecessor, not all source histories or global closed cover'),indent=2))
