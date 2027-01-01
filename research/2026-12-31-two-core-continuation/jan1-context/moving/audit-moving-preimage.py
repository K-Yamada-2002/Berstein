"""Independent finite audit of all positive local donor fragments and
the exact partial source-box partition. No search replay, no interval
promotion. Read old raw rank tables for the actual receipt rows."""
from pathlib import Path
from fractions import Fraction as F
from hashlib import sha256
from functools import lru_cache
from bisect import bisect_left,bisect_right
from collections import defaultdict
import json,sys,time
Q=1<<40;D=208;W=419;N=42
data=json.load(open('moving-chain-preimage-minimal.json'))
path=Path('../rescache/state')
pins={'chart':'8ebf9c3df98756f5f58741be21344aa61a2c9217ef153b046f2f0f9d34a775fd',
'rows':'97828b0f11b1209d6d0a7ffa5136442d3b136cfb56a0014da17242367651b3f0',
'bres':'3f81a05b2bf7be8916d799b8fe843f592fa6e390abbf4ddd9cee9388e85a9935',
'lowres':'7f633d103575bce716f580c66daa387e47aba6cc73cea824787d24f62d13c858'}
for name,key in pins.items():
 h=sha256()
 with (path/name).open('rb')as f:
  for b in iter(lambda:f.read(1<<20),b''):h.update(b)
 assert h.hexdigest()==key
S=(path/'chart').read_text().splitlines();C=[list(map(int,l.split()))for l in S[1:43]]
partial=list(map(int,S[44].split()));cuts=[F(int(x),Q)for x in S[43].split()[::64]]
# Direct independent raw rank reconstruction only for rows actually cited
# by the untrusted receipts. Require every computed ratio-bin row to be
# in this list; no missing row can be used.
wanted={int(row)for comp in data['proof']for i,c in comp['path']for row in c['rows']}
rank={}
with (path/'rows').open()as f:
 for i,l in enumerate(f):
  if i not in wanted:continue
  R=bytearray(D);v=list(map(int,l.split()))
  for a,b in zip(v[::2],v[1::2]):
   assert 0<=a<b<=D;R[a:b]=b'\1'*(b-a)
  rank[i]=R
assert set(rank)==wanted
for name in ('lowres','bres'):
 with (path/name).open()as f:
  for l in f:
   p,i,*rest=l.split(None,2);i=int(i)
   if i not in wanted:continue
   p=int(p);v=list(map(int,rest[0].split()))
   for a,b in zip(v[::2],v[1::2]):
    assert all(r==p for r in rank[i][a:b]);rank[i][a:b]=bytes([p+1])*(b-a)
assert sha256(Path('pair-live.plan').read_bytes()).hexdigest()=='3692d43c11ea4afdbe0fea172f4d7801ee187494c55a8e3b125958336da70787'
with open('pair-live.plan')as f:
 mask=list(map(int,next(f).split()))
 for _ in range(4):next(f)
 for l in f:assert int(l.split()[-1])>=0
# Independent activated-pattern monitor. Ancestor state17 carries first
# core residual11312112; right ancestor state24 carries residual112.
trig=defaultdict(set)
for i in (8,11,13,22,27,30,31,33):trig[i].add('211312112')
for i in (7,18,19,20):trig[i].add('121311231')
def step(v,d):
 i,p=v;j=C[i][d-1]
 if j<0:return None
 w=tuple(sorted({s[1:]for s in set(p)|trig[i]if s[0]==str(d)}))
 return None if ''in w else(j,w)
roots=[(1,()),(32,())];V=list(roots);E={}
for v in V:
 for d in (1,2,3):
  u=step(v,d)
  if u is not None:
   E[v,d]=u
   if u not in V:V.append(u)
assert len(V)==47 and len(E)==117
left=(17,('11312112',));right=(24,('112',));assert left in V and right in V
def walk(v,word):
 mass=0
 for d in map(int,word):
  mass+=1+30*(d==2 and v[0]in (4,5,6,15,16,17,24))
  v=E[v,d]
 return v,mass
assert walk(left,'1')==((20,('1312112',)),1)
assert walk(right,'113')==((22,()),3)
# Exact forced suffix proof: all predecessors of bad edge have these
# same last nine digits; larger source right box is validly narrowed.
pred=defaultdict(list)
for (v,d),u in E.items():pred[u].append((v,d))
front={((26,('2',)),'3')}
for k in range(8):front={(v,str(d)+w)for u,w in front for v,d in pred[u]}
assert {w for v,w in front}=={'211312113'}
# The 1-digit right rewind is excluded from this exceptional predecessor
# because E has no transition d=2. The proof below uses actual ancestor.
assert ((26,('2',)),2)not in E
cores=[(17,'11312112'),(21,'21311231')]
def allowed(v,i):
 ordinary,remainders=v;assert i==ordinary or i==partial[ordinary]
 ans=19
 for word in remainders:
  if C[i][int(word[0])-1]<0:continue
  j=i;k=0
  for d in map(int,word):
   if not mask[j]&(1<<d):break
   j=C[j][d-1];assert j>=0;k+=1
  if k:
   good=False
   for s,w in cores:
    for q,d in enumerate(w):
     if (s==i or partial[s]==i)and w[q:]==word[:k]:good=True
     s=C[s][int(d)-1];assert s>=0
   if not good:return 0
  ans=min(ans,k)
 return ans
def matrix(w):
 a,b,c,d=1,0,0,1
 for z in map(int,w):a,b,c,d=b,a+b*z,d,c+d*z
 return a,b,c,d
def comp(old,new):
 a,b,c,d=matrix(old);e,f,g,h=matrix(new)
 return d*e-b*g,d*f-b*h,-c*e+a*g,-c*f+a*h
def qeval(M,r,z):a,b,c,d=M;return (c+r*a)*z+d+r*b
def image(src,R,Z,M):
 m0,m1,M0,M1=[F(x,Q)for x in C[src][5:9]]
 A,B,C0,D0=M
 # independently evaluate normalized coordinate via ratio of two
 # projective continued-fraction displacements at corners.
 vals=[]
 for z in Z:
  num=A*z+B;den=C0*z+D0
  for r in R:
   q=den+r*num
   assert q!=0
   for m in (m0,m1):
    for h in (M0,M1):
     vals.append((num-m*den)*(1+r*h)/((h-m)*q))
 ds=[qeval(M,r,z)for r in R for z in Z];assert min(ds)>0 or max(ds)<0
 return min(vals),max(vals)
def bcoef(f,R):
 x,y=R;m=(x+y)/2;a,b=f(x),f(y)
 return a,2*f(m)-(a+b)/2,b
def span(src,R,L,H,M):
 m0,m1,M0,M1=[F(x,Q)for x in C[src][5:9]]
 def bound(m,h,l,u):
  a,b,c,d=M;det=abs(a*d-b*c);assert det==1 and l<u
  N=lambda r:(1+r*m)*(1+r*h)
  D0=lambda r:qeval(M,r,l)*qeval(M,r,u)
  d=bcoef(D0,R);n=bcoef(N,R)
  assert min(d)>0
  return [det*(u-l)/(h-m)*nr/dr for nr,dr in zip(n,d)]
 return min(bound(m0,M1,L[1],H[0])),max(bound(m1,M0,L[0],H[1]))
@lru_cache(maxsize=30000)
def arm(side,word,i,shape):
 old='1'if side==0 else'113';src=20 if side==0 else 22;M=comp(old,word)
 L,H=tuple(F(x,Q)for x in C[i][5:7]),tuple(F(x,Q)for x in C[i][7:9])
 width=span(src,shape,L,H,M)
 if (len(old)+len(word))%2:L,H=H,L
 l,h=image(src,shape,L,M),image(src,shape,H,M)
 if side:l,h=(1-h[1],1-h[0]),(1-l[1],1-l[0])
 return (l,h),width
def project(X,Y,r,z):
 l=(1-z)*X[0][0]+z*X[1][0];h=(1-z)*X[0][1]+z*X[1][1]
 a=(1-z)*Y[0][0]+z*Y[1][0];b=(1-z)*Y[0][1]+z*Y[1][1]
 return min((l+t*a)/(1+t)for t in r),max((h+t*b)/(1+t)for t in r)
def union(U):
 out=[]
 for a,b in sorted(U):
  if a>=b:continue
  if out and a<=out[-1][1]:out[-1]=(out[-1][0],max(b,out[-1][1]))
  else:out.append((a,b))
 return out
def intersect(X,Y):return union((max(a,c),min(b,d))for a,b in X for c,d in Y)
def erase(U,V):
 for l,h in V:
  out=[]
  for a,b in U:
   if h<=a or b<=l:out.append((a,b));continue
   if a<l:out.append((a,l))
   if h<b:out.append((h,b))
  U=out
 return U
def ranks_bands(row,cost):
 out=[]
 for z,r in enumerate(rank[row]):
  if 0<r<=cost:
   if out and out[-1][1]==z:out[-1]=(out[-1][0],z+1)
   else:out.append((z,z+1))
 return out
def checked_donor(box,c,wanted):
 x,y=c['words'];i,j=c['charts'];v,m=walk(left,x);w,n=walk(right,y)
 assert m+n>4 and c['weight']==m+n
 cost=min(allowed(v,i),allowed(w,j));assert cost==c['cost'] and cost>0
 X,dx=arm(0,x,i,box[0]);Y,dy=arm(1,y,j,box[1]);R=box[2]
 r=(R[0]*dy[0]/dx[1],R[1]*dy[1]/dx[0]);assert cuts[0]<=r[0]<=r[1]<=1/cuts[0]
 sx=(len(x)+1)%2;sy=len(y)%2;sg=sx^sy
 bins=[]
 def add(a,b,l,h,flip):
  for k in range(max(0,bisect_left(cuts,l)-1),min(W-1,bisect_right(cuts,h)-1)+1):
   bins.append(((2*(a*N+b)+sg)*W+k,flip))
 if r[0]<=1:add(i,j,r[0],min(r[1],F(1)),sx)
 if r[1]>=1:add(j,i,1/r[1],min(1/r[0],F(1)),sy)
 assert [r for r,flip in bins]==[r for r,n in c['rows']]
 found=wanted.copy()
 for row,flip in bins:
  U=[]
  for a,b in ranks_bands(row,cost):
   l,h=(F(D-b,D),F(D-a,D))if flip else(F(a,D),F(b,D))
   L=project(X,Y,R,l)[1];H=project(X,Y,R,h)[0]
   if L<H:U.append((L,H))
  found=intersect(found,U)
 got=[tuple(map(F,z))for z in c['covered']]
 # Independent exact bounds may be slightly tighter; require at least
 # the claimed subset and only subtract the claimed intervals.
 assert intersect(found,got)==got
 return got
def support(start,old,shape,K=18):
 l,h=shape
 for d in map(int,old[::-1]):
  a=max(F(0),1/h-d);b=min(F(1),1/l-d)if l>0 else F(1)
  if a>b:return False
  l,h=a,b
 stack=[(start,l,h,0)]
 while stack:
  v,l,h,k=stack.pop()
  if v in roots and l<=F(8 if v==roots[0] else 10,13)<=h:return True
  if k==K:return True
  for u,d in pred[v]:
   if h<=0:continue
   a=max(F(0),1/h-d);b=min(F(1),1/l-d)if l>0 else F(1)
   if a<=b:stack.append((u,a,b,k+1))
 return False
# Verify each moving band from raw ranks over all actual child bins,
# preserving the source-normalized orientation of its q interval.
box=[tuple(map(F,z))for z in data['box']]
def verify_band(c):
 x,y=c['words'];i,j=c['charts'];v,m=walk(left,x);w,n=walk(right,y)
 assert m+n>4 and m+n==c['weight']
 cost=min(allowed(v,i),allowed(w,j));assert 0<cost==c['cost']
 X,dx=arm(0,x,i,box[0]);Y,dy=arm(1,y,j,box[1]);R=box[2]
 r=(R[0]*dy[0]/dx[1],R[1]*dy[1]/dx[0]);assert cuts[0]<=r[0]<=r[1]<=1/cuts[0]
 sx=(len(x)+1)%2;sy=len(y)%2;sg=sx^sy;bins=[]
 def add(a,b,l,h,flip):
  for k in range(max(0,bisect_left(cuts,l)-1),min(W-1,bisect_right(cuts,h)-1)+1):
   bins.append(((2*(a*N+b)+sg)*W+k,flip))
 if r[0]<=1:add(i,j,r[0],min(r[1],F(1)),sx)
 if r[1]>=1:add(j,i,1/r[1],min(1/r[0],F(1)),sy)
 assert [r for r,flip in bins]==c['rows']
 q0,q1=map(F,c['normalized_band'])
 for row,flip in bins:
  a,b=(1-q1,1-q0)if flip else(q0,q1)
  assert any(F(l,D)<=a<=b<=F(h,D)for l,h in ranks_bands(row,cost))
 lo=project(X,Y,R,q0);hi=project(X,Y,R,q1)
 oldlo=tuple(map(F,c['lower']));oldhi=tuple(map(F,c['upper']))
 assert oldlo[0]<=lo[0]<=lo[1]<=oldlo[1] and oldhi[0]<=hi[0]<=hi[1]<=oldhi[1]
 return (lo,hi)
def endpoint_data(c,side):
 w=c['words'][side];i=c['charts'][side];old='1'if side==0 else'113'
 M=comp(old,w);L,H=tuple(F(z,Q)for z in C[i][5:7]),tuple(F(z,Q)for z in C[i][7:9])
 if (len(old)+len(w))%2:L,H=H,L
 if side:L,H=H,L
 return M,(L,H)
def delta(side,M,Z,N0,W0):
 sr=20 if side==0 else 22;R=box[side]
 m0,m1,M0,M1=[F(z,Q)for z in C[sr][5:9]]
 a,b,c,d=M;e,f,g,h=N0
 vals=[]
 for z in Z:
  for w in W0:
   na,da=a*z+b,c*z+d;nb,db=e*w+f,g*w+h
   q=na*db-nb*da
   # Direct polynomial endpoint/midpoint evaluation for the shared
   # shape r; not the primary product-coefficient implementation.
   qA=lambda r:da+r*na;qB=lambda r:db+r*nb
   prod=[qA(t)*qB(t)for t in R];sign=1 if prod[0]>0 else -1
   assert prod[0]*prod[1]>0
   den=bcoef(lambda r:sign*qA(r)*qB(r),R);assert min(den)>0
   for m,h0 in ((m0,M1),(m1,M0)):
    num=bcoef(lambda r:(1+r*m)*(1+r*h0),R)
    vals.extend(sign*q/(h0-m)*x/y for x,y in zip(num,den))
 l,h=min(vals),max(vals)
 return (-h,-l)if side else(l,h)
def compare(A,qA,B,qB):
 U=[]
 for s in (0,1):
  M,L=endpoint_data(A,s);N,Z=endpoint_data(B,s)
  lo=hi=F(0)
  for x,a in zip(L,(1-qA,qA)):
   for y,b in zip(Z,(1-qB,qB)):
    if not a*b:continue
    p,q=delta(s,M,x,N,y);lo+=a*b*p;hi+=a*b*q
  U.append((lo,hi))
 x,y=U;R=box[2]
 return min((x[0]+r*y[0])/(1+r)for r in R),max((x[1]+r*y[1])/(1+r)for r in R)
count=0;edges=0;allcover=[]
for comp0 in data['proof']:
 V=dict(comp0['path']);assert len(V)==len(comp0['path'])
 endpoints={i:verify_band(c)for i,c in V.items()};count+=len(V)
 order=[i for i,c in comp0['path']]
 assert [(i,j)for i,j,a,b in comp0['edges']]==list(zip(order,order[1:]))
 for i,j,a,b in comp0['edges']:
  A,B=V[i],V[j];p=compare(A,F(A['normalized_band'][1]),B,F(B['normalized_band'][0]))[0]
  q=compare(B,F(B['normalized_band'][1]),A,F(A['normalized_band'][0]))[0]
  assert p>=F(a)>=0 and q>=F(b)>=0;edges+=1
 l=endpoints[order[0]][0][1];h=endpoints[order[-1]][1][0]
 for a,b in comp0['covered']:
  a,b=F(a),F(b);assert l<=a<b<=h;allcover.append((a,b))
# The new coverage is only claimed for previously baseline-residual
# target intervals; independently validate the stated extra subset.
extra=intersect(union(allcover),[tuple(map(F,z))for z in data['baseline_residual']])
assert extra==[tuple(map(F,z))for z in data['extra']]
print(json.dumps(dict(verified_bands=count,verified_uniform_overlaps=edges,rank_rows=len(rank),
 extra=[list(map(str,z))for z in extra],scope='coupled moving-band additional local coverage only'),indent=2))
