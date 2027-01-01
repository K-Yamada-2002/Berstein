"""Targeted exact geometric donor search at exceptional predecessor.
Keep left state20's actual monitor vertex, rewind the right 113 suffix
from actual state24/live112. Conservative closed source-box projection
and checked old rank rows; any positive interval can be credited only
within this exact predecessor context. No false claim when search capped."""
from pathlib import Path
from fractions import Fraction as F
from functools import lru_cache
from bisect import bisect_left,bisect_right
import json,sys,time
Q=1<<40;D=208;W=419;N=42
S=Path('../rescache/state/chart').read_text().splitlines()
C=[list(map(int,l.split()))for l in S[1:43]];partial=list(map(int,S[44].split()));cuts=[F(int(z),Q)for z in S[43].split()[::64]]
R0=json.load(open('../obstruction-main/witness.json'))
# indexed exact old rank-query helper
exec(Path('rank-query.py').read_text().split("if __name__=='__main__'")[0])
# Reconstruct actual H2 vertices from the ordinary base graph.
G=[(1,()),(32,())];ids={x:i for i,x in enumerate(G)};E={}
core={17:('11312112',),21:('21311231',)}
for v,(i,live) in enumerate(G):
 for d,j in enumerate(C[i][:3],1):
  if j<0:continue
  w=tuple(sorted({s[1:]for s in live+core.get(i,())if s[0]==str(d)}))
  if ''in w:continue
  z=(j,w)
  if z not in ids:ids[z]=len(G);G.append(z)
  E[v,d]=ids[z]
v0=ids[(17,())];v1=ids[(24,('112',))]
assert G[E[v0,1]]==(20,('1312112',))
z=v1
for d in (1,1,3):z=E[z,d]
assert G[z]==(22,())
weights=lambda v,d:1+30*(d==2 and G[v][0] in (4,5,6,15,16,17,24))
mask=list(map(int,Path('pair-live.plan').read_text().splitlines()[0].split()))
@lru_cache(None)
def allowance(v,i):
 cost=19
 for w in sorted(set(G[v][1]+core.get(G[v][0],()))):
  if C[i][int(w[0])-1]<0:continue
  j=i;run=0
  for d in map(int,w):
   if not mask[j]&(1<<d):break
   j=C[j][d-1];assert j>=0;run+=1
  if run:
   found=False
   for t,s in core.items():
    s=s[0]
    for k,d in enumerate(s):
     if (t==i or partial[t]==i)and w[:run]==s[k:]:found=True
     t=C[t][int(d)-1];assert t>=0
   if not found:return 0
  cost=min(cost,run)
 return cost
def P(x):return F(x),F(x)
def add(a,b):return a[0]+b[0],a[1]+b[1]
def sub(a,b):return a[0]-b[1],a[1]-b[0]
def neg(a):return -a[1],-a[0]
def mul(a,b):
 s=[x*y for x in a for y in b];return min(s),max(s)
def div(a,b):
 if b[1]<0:return div(neg(a),neg(b))
 if b[0]<=0:raise ArithmeticError
 return mul(a,(1/b[1],1/b[0]))
def ref(a):return 1-a[1],1-a[0]
@lru_cache(None)
def mat(w):
 a,b,c,d=1,0,0,1
 for z in map(int,w):a,b,c,d=b,a+z*b,d,c+z*d
 return a,b,c,d
def composite(old,new):
 a,b,c,d=mat(old);x,y,z,w=mat(new)
 return d*x-b*z,d*y-b*w,-c*x+a*z,-c*y+a*w
def qeval(M,r,z):
 a,b,c,d=M
 return (c+r*a)*z+d+r*b
def image(src,R,T,M):
 # Each variable separately appears in a fractional-linear expression.
 # With denominators of fixed sign, its extrema on a rectangle occur at
 # corners (successively fix other variables and apply monotonicity).
 m0,m1,M0,M1=[F(x,Q)for x in C[src][5:9]]
 a,b,c,d=M
 den=[qeval(M,r,z)for r in R for z in T]
 if min(den)<=0<=max(den):raise ArithmeticError
 Y=[((a-m*c)*z+b-m*d)*(1+r*h)/((h-m)*qeval(M,r,z))
    for r in R for z in T for m in (m0,m1)for h in (M0,M1)]
 return min(Y),max(Y)
def bernstein_product(a,b,c,d):
 return (a*c,(a*d+b*c)/2,b*d)
def span_exact(src,R,L,H,M):
 # For a single actual r, the normalized Möbius width is the exact
 # determinant formula. Width increases with m and decreases with h.
 # For fixed r it increases with z_hi and decreases with z_lo.
 # Ratio of positive quadratic Bernstein forms bounds r uniformly.
 m0,m1,M0,M1=[F(x,Q)for x in C[src][5:9]]
 a,b,c,d=M;det=abs(a*d-b*c);assert det==1
 def bound(m,h,z0,z1):
  assert z1>z0
  u=[1+r*m for r in R];v=[1+r*h for r in R]
  q=[qeval(M,r,z0)for r in R];p=[qeval(M,r,z1)for r in R]
  if min(q+p)<=0<=max(q+p):raise ArithmeticError
  q=list(map(abs,q));p=list(map(abs,p))
  num=bernstein_product(*u,*v);den=bernstein_product(*q,*p)
  return [det*(z1-z0)/(h-m)*x/y for x,y in zip(num,den)]
 lower=min(bound(m0,M1,L[1],H[0]))
 upper=max(bound(m1,M0,L[0],H[1]))
 assert 0<lower<=upper
 return lower,upper
def uni(U):
 out=[]
 for l,h in sorted(U):
  if h<=l:continue
  if out and l<=out[-1][1]:out[-1]=(out[-1][0],max(h,out[-1][1]))
  else:out.append((l,h))
 return out
def intersect(U,V):
 return uni((max(a,c),min(b,d))for a,b in U for c,d in V)
def erase(U,V):
 for l,h in V:
  out=[]
  for a,b in U:
   if h<=a or b<=l:out.append((a,b));continue
   if a<l:out.append((a,l))
   if h<b:out.append((h,b))
  U=out
 return U
def project(X,Y,R,q):
 x=add(mul(P(1-q),X[0]),mul(P(q),X[1]));y=add(mul(P(1-q),Y[0]),mul(P(q),Y[1]))
 return min((x[0]+r*y[0])/(1+r)for r in R),max((x[1]+r*y[1])/(1+r)for r in R)
@lru_cache(None)
def rankbands(i,cost):
 R=ranks(i);out=[]
 for z,r in enumerate(R):
  if 0<r<=cost:
   if out and out[-1][1]==z:out[-1]=(out[-1][0],z+1)
   else:out.append((z,z+1))
 return out
def solve(Box,need,K,limit):
 xshape,yshape,R=Box
 @lru_cache(maxsize=100000)
 def arm(side,word,v,i):
  src=20 if side==0 else 22;old='1'if side==0 else'113';shape=xshape if side==0 else yshape
  mat=composite(old,word)
  low=tuple(F(z,Q)for z in C[i][5:7]);high=tuple(F(z,Q)for z in C[i][7:9])
  try:
   span=span_exact(src,shape,low,high,mat)
   if (len(old)+len(word))%2:low,high=high,low
   L,H=image(src,shape,low,mat),image(src,shape,high,mat)
  except ArithmeticError:return None
  if side:L,H=ref(H),ref(L)
  return (L,H),span
 remaining=need.copy();proof=[];nodes=0;pruned=0
 stack=[('',v0,0,'',v1,0,0)]
 while stack and remaining:
  x,v,m,y,w,n,k=stack.pop();nodes+=1
  if nodes>limit:break
  AX=arm(0,x,v,G[v][0]);AY=arm(1,y,w,G[w][0])
  if AX is not None and AY is not None:
   X,dx=AX;Y,dy=AY
   l=project(X,Y,R,F(0))[0];h=project(X,Y,R,F(1))[1]
   if not any(a<h and l<b for a,b in remaining):pruned+=1;continue
  if m+n>4:
   for i in (G[v][0],partial[G[v][0]]):
    if i<0:continue
    for j in (G[w][0],partial[G[w][0]]):
     if j<0:continue
     cost=min(allowance(v,i),allowance(w,j))
     if not cost:continue
     XX,YY=arm(0,x,v,i),arm(1,y,w,j)
     if XX is None or YY is None:continue
     X,dx=XX;Y,dy=YY;r=mul(R,div(dy,dx))
     if r[0]<cuts[0]or r[1]>1/cuts[0]:continue
     sx=(len(x)+1)%2;sy=(len(y)%2) # old right 113 parity1 XOR source sign1 cancels
     sg=sx^sy;bins=[]
     if r[0]<=1:
      bins.extend((i,j,k,sx)for k in range(max(0,bisect_left(cuts,r[0])-1),min(W-1,bisect_right(cuts,min(F(1),r[1]))-1)+1))
     if r[1]>=1:
      bins.extend((j,i,k,sy)for k in range(max(0,bisect_left(cuts,1/r[1])-1),min(W-1,bisect_right(cuts,min(F(1),1/r[0]))-1)+1))
     if not bins or len(bins)>12:continue
     covered=remaining.copy();details=[]
     for a,b,k0,flip in bins:
      row=(2*(a*N+b)+sg)*W+k0
      allowed=[]
      for l,h in rankbands(row,cost):
       q0,q1=(F(D-h,D),F(D-l,D))if flip else(F(l,D),F(h,D))
       lo=project(X,Y,R,q0)[1];hi=project(X,Y,R,q1)[0]
       if lo<hi and intersect(remaining,[(lo,hi)]):allowed.append((lo,hi))
      covered=intersect(covered,allowed);details.append((row,len(allowed)))
      if not covered:break
     if covered:
      proof.append(dict(words=[x,y],charts=[i,j],cost=cost,weight=m+n,rows=details,covered=[list(map(str,u))for u in covered]))
      remaining=erase(remaining,covered)
      if not remaining:return remaining,proof,nodes,pruned
  if k>=K:continue
  # Larger arm first; if interval cancellation defeated a projection,
  # grow that arm before considering donor geometry.
  swap=AX is not None and (AY is None or AX[1][1]<R[1]*AY[1][1])
  if swap:
   for d in (1,2,3):
    u=E.get((w,d))
    if u is not None:stack.append((x,v,m,y+str(d),u,n+weights(w,d),k+1))
  else:
   for d in (1,2,3):
    u=E.get((v,d))
    if u is not None:stack.append((x+str(d),u,m+weights(v,d),y,w,n,k+1))
 return remaining,proof,nodes,pruned
_,_,_,a,b,l,h,u,v=R0['box']
Box=[(F(l,Q),F(h,Q)),(F(u,Q),F(v,Q)),(F(a,Q),F(b,Q))]
# For the exceptional predecessor the full reverse monitor has
# unique last-nine literal word 211312113 (all possible prior vertices
# give this same suffix). Every physical right shape lies in its image.
suffix='211312113'
front={(ids[(26,('2',))],'3')}
for _ in range(8):
 front={(i,str(d)+w)for j,w in front for (i,d),z in E.items()if z==j}
assert {w for i,w in front}=={suffix}
L,H=F(0),F(1)
for d in map(int,suffix):L,H=1/(d+H),1/(d+L)
Box[1]=(max(Box[1][0],L),min(Box[1][1],H));assert Box[1][0]<Box[1][1]
need=[(F(a,D*Q),F(b,D*Q))for a,b in R0['need']]
K=int(sys.argv[1])if len(sys.argv)>1 else 14
limit=int(sys.argv[2])if len(sys.argv)>2 else 20000
# Exact source support by inverse ratio. A complete empty frontier with
# no physical-root seed excludes all histories. A nonempty frontier
# merely leaves the box possible, not an assertion of realization.
prev={i:[]for i in range(len(G))}
for (i,d),j in E.items():prev[j].append((i,d))
seed=[F(8,13),F(10,13)]
def inverse_support(v,r,old,K=18):
 l,h=r
 for d in map(int,old[::-1]):
  if h<=0:return False,0
  l,h=max(F(0),1/h-d),min(F(1),1/l-d)if l>0 else F(1)
  if l>h:return False,0
 stack=[(v,l,h,0)];nodes=0
 while stack:
  v,l,h,k=stack.pop();nodes+=1
  if v<2 and l<=seed[v]<=h:return True,nodes
  if k==K:return True,nodes
  for i,d in prev[v]:
   if h<=0:continue
   a,b=max(F(0),1/h-d),min(F(1),1/l-d)if l>0 else F(1)
   if a<=b:stack.append((i,a,b,k+1))
 return False,nodes
# Refine the actual old flagged hand's necessary reverse geometry
# on each subbox, rather than requiring inherited rectangular target
# needs at impossible child ratio/height combinations.
def old_preimage(box):
 X,Y,R=box
 def oldarm(side,src,dst,shape,word):
  L,H=tuple(F(z,Q)for z in C[dst][5:7]),tuple(F(z,Q)for z in C[dst][7:9])
  M=composite('',word);width=span_exact(src,shape,L,H,M)
  if len(word)%2:L,H=H,L
  a,b=image(src,shape,L,M),image(src,shape,H,M)
  if side:a,b=ref(b),ref(a)
  return (a,b),width
 A,dx=oldarm(0,20,27,X,'1213');B,dy=oldarm(1,22,6,Y,'312')
 # receiver orientation swapped for this incoming hand (wider right).
 ratio=mul(R,div(dy,dx));assert ratio[0]>0
 rr=(1/ratio[1],1/ratio[0])
 rb=R0['receiver_bin'];z=R0['reflected_atom']
 if rr[1]<cuts[rb]or cuts[rb+1]<rr[0]:
  return [],rr
 lo=project(A,B,R,F(z,D))[0];hi=project(A,B,R,F(z+1,D))[1]
 return [(lo,hi)],rr
depthmax=int(sys.argv[3])if len(sys.argv)>3 else 6
maxboxes=int(sys.argv[4])if len(sys.argv)>4 else 127
stack=[(0,Box,need,0)];serial=1;records=[];done=0;split=0;unresolved=[];nodes=0
start=time.monotonic()
while stack and len(records)<maxboxes:
 idx,box,wanted,depth=stack.pop()
 point=[list(map(str,a))for a in box]
 original=wanted.copy()
 possible,child_ratio=old_preimage(box)
 # Preserve an entire original closed interval if clipping finds a
 # singleton; do not infer deletion of a boundary point.
 clipped=[]
 for a,b in wanted:
  for c,d in possible:
   l,h=max(a,c),min(b,d)
   if l<h:clipped.append((l,h))
   elif l==h:clipped.append((a,b))
 wanted=uni(clipped)
 if not wanted:
  records.append(dict(index=idx,box=point,need=[list(map(str,u))for u in original],depth=depth,
   preimage_empty=True,old_preimage=[list(map(str,u))for u in possible],child_ratio=list(map(str,child_ratio))))
  done+=1;continue
 A,na=inverse_support(v0,box[0],'1')
 B,nb=inverse_support(v1,box[1],'113')
 if not A or not B:
  records.append(dict(index=idx,box=point,need=[list(map(str,u))for u in original],clipped_need=[list(map(str,u))for u in wanted],old_preimage=[list(map(str,u))for u in possible],child_ratio=list(map(str,child_ratio)),depth=depth,
                      pruned=True,source_support=[A,B],support_nodes=[na,nb]))
  done+=1;continue
 r,p,n,q=solve(box,wanted,K,limit);nodes+=n
 rec=dict(index=idx,box=point,need=[list(map(str,u))for u in original],clipped_need=[list(map(str,u))for u in wanted],old_preimage=[list(map(str,u))for u in possible],child_ratio=list(map(str,child_ratio)),depth=depth,nodes=n,search_pruned=q,
          donations=p,remaining=[list(map(str,u))for u in r],source_support=[A,B])
 if not r:done+=1
 elif depth==depthmax:
  unresolved.append(idx)
 else:
  # Source-shape uncertainty is a substantial effect, but ratios equally
  # affect projected sums. Split the widest absolute range until tie.
  k=max(range(3),key=lambda i:(box[i][1]-box[i][0])*(3 if i==2 else 1))
  l,h=box[k];m=(l+h)/2
  children=[]
  for interval in ((l,m),(m,h)):
   b=box.copy();b[k]=interval;children.append(serial);stack.append((serial,b,r,depth+1));serial+=1
  rec['children']=children;rec['split_axis']=k;split+=1
 records.append(rec)
 print('box',idx,'depth',depth,'nodes',n,'donors',len(p),'remaining',len(r),'done',done,
       'queue',len(stack),'elapsed',time.monotonic()-start,file=sys.stderr,flush=True)
print(json.dumps(dict(depth=K,limit=limit,split_depth=depthmax,maxboxes=maxboxes,boxes=len(records),complete_leaves=done,
 split_boxes=split,unresolved=unresolved,unprocessed=[(i,[list(map(str,z))for z in b],[list(map(str,z))for z in r],d)for i,b,r,d in stack],
 total_search_nodes=nodes,records=records,elapsed=time.monotonic()-start,
 scope='restricted exceptional predecessor context, exact local partition; no global closure'),indent=2))
