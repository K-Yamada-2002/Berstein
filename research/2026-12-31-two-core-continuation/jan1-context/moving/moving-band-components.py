"""Coupled moving-band local cover. At a fixed parameter, each candidate
donor band is valid; endpoint positions may move with the source shape.
Prove overlap of adjacent bands using common-source Mobius difference,
not intersecting individual inward bands over all parameters.
This is an exploratory sufficient local proof for the exact exceptional
predecessor context. Search bounds/failed chains do not imply gaps."""
from pathlib import Path
from collections import defaultdict
from fractions import Fraction as F
import json,sys,time
src=Path('exceptional-box-corner.py').read_text()
exec(src[:src.index('start=time.monotonic();r,p,n,q=solve(')])
# Same frozen rank plan has no compulsory flags. No special cut is used here.
from hashlib import sha256
assert sha256(Path('pair-live.plan').read_bytes()).hexdigest()=='3692d43c11ea4afdbe0fea172f4d7801ee187494c55a8e3b125958336da70787'
with open('pair-live.plan')as f:
 for _ in range(5):next(f)
 for l in f:assert int(l.split()[-1])>=0
# Candidate geometry: source box and target residual determined by prior
# exact partition, but no imported rank successes are used.
record=None
if len(sys.argv)>3:
 record=next(r for r in json.load(open('exceptional-adaptive8.json'))['records']if r['index']==int(sys.argv[3]))
 Box=[tuple(map(F,z))for z in record['box']];need=[tuple(map(F,z))for z in record['remaining']]
xshape,yshape,R=Box
@lru_cache(maxsize=100000)
def arm2(side,word,v,i):
 sr=20 if side==0 else 22;old='1'if side==0 else'113';shape=xshape if side==0 else yshape
 M=composite(old,word)
 L,H=tuple(F(z,Q)for z in C[i][5:7]),tuple(F(z,Q)for z in C[i][7:9])
 try:
  span=span_exact(sr,shape,L,H,M)
  if (len(old)+len(word))%2:L,H=H,L
  a,b=image(sr,shape,L,M),image(sr,shape,H,M)
 except ArithmeticError:return None
 if side:a,b=ref(b),ref(a);L,H=H,L
 return dict(projected=(a,b),span=span,ends=(L,H),M=M)
def collect(K,limit,bandlimit):
 nodes=pruned=0;stack=[('',v0,0,'',v1,0,0)];out=[]
 while stack:
  x,v,m,y,w,n,k=stack.pop();nodes+=1
  if nodes>limit or len(out)>=bandlimit:break
  AX=arm2(0,x,v,G[v][0]);AY=arm2(1,y,w,G[w][0])
  if AX is not None and AY is not None:
   X=AX['projected'];Y=AY['projected']
   lo=project(X,Y,R,F(0))[0];hi=project(X,Y,R,F(1))[1]
   if not any(a<hi and lo<b for a,b in need):pruned+=1;continue
  if m+n>4:
   for i in (G[v][0],partial[G[v][0]]):
    if i<0:continue
    for j in (G[w][0],partial[G[w][0]]):
     if j<0:continue
     cost=min(allowance(v,i),allowance(w,j))
     if not cost:continue
     XX,YY=arm2(0,x,v,i),arm2(1,y,w,j)
     if XX is None or YY is None:continue
     r=mul(R,div(YY['span'],XX['span']))
     if r[0]<cuts[0]or r[1]>1/cuts[0]:continue
     sx=(len(x)+1)%2;sy=len(y)%2;sg=sx^sy;bins=[]
     if r[0]<=1:
      bins.extend((i,j,k,sx)for k in range(max(0,bisect_left(cuts,r[0])-1),min(W-1,bisect_right(cuts,min(F(1),r[1]))-1)+1))
     if r[1]>=1:
      bins.extend((j,i,k,sy)for k in range(max(0,bisect_left(cuts,1/r[1])-1),min(W-1,bisect_right(cuts,min(F(1),1/r[0]))-1)+1))
     if not bins or len(bins)>12:continue
     bands=[(F(0),F(1))];rows=[]
     for a,b,k0,flip in bins:
      row=(2*(a*N+b)+sg)*W+k0;rows.append(row)
      U=[(F(D-h,D),F(D-l,D))if flip else(F(l,D),F(h,D))for l,h in rankbands(row,cost)]
      bands=intersect(bands,U)
      if not bands:break
     for q0,q1 in bands:
      X,Y=XX['projected'],YY['projected'];lo=project(X,Y,R,q0);hi=project(X,Y,R,q1)
      if not any(a<hi[1] and lo[0]<b for a,b in need):continue
      out.append(dict(words=(x,y),charts=(i,j),cost=cost,weight=m+n,rows=rows,q=(q0,q1),A=(XX,YY),lo=lo,hi=hi))
  if k>=K:continue
  swap=AX is not None and (AY is None or AX['span'][1]<R[1]*AY['span'][1])
  if swap:
   for d in (1,2,3):
    u=E.get((w,d))
    if u is not None:stack.append((x,v,m,y+str(d),u,n+weights(w,d),k+1))
  else:
   for d in (1,2,3):
    u=E.get((v,d))
    if u is not None:stack.append((x+str(d),u,m+weights(v,d),y,w,n,k+1))
 return out,nodes,pruned,bool(stack)
# Tight difference of two normalized Mobius values with shared shape r
# and shared source extrema. Numerator is a bilinear bracket. Each
# z,w dependence is monotone (difference of two separate monotone maps);
# denominator signs fixed, check every endpoint. The common positive
# (1+r m)(1+r M)/(M-m) factor has exact m/M endpoint monotonicity.
def difference_bound(side,M,T,N0,U):
 src=20 if side==0 else 22;shape=xshape if side==0 else yshape
 m0,m1,M0,M1=[F(x,Q)for x in C[src][5:9]]
 a,b,c,d=M;e,f,g,h=N0
 out=[]
 for z in T:
  for w in U:
   A,B=a*z+b,c*z+d;C0,D0=e*w+f,g*w+h
   bracket=A*D0-C0*B
   qa=[B+r*A for r in shape];qb=[D0+r*C0 for r in shape]
   if min(qa)<=0<=max(qa)or min(qb)<=0<=max(qb):raise ArithmeticError
   sign=1 if qa[0]*qb[0]>0 else -1
   den=bernstein_product(*map(abs,qa),*map(abs,qb))
   for m,p in ((m0,M1),(m1,M0)):
    aa=[1+r*m for r in shape];bb=[1+r*p for r in shape]
    num=bernstein_product(*aa,*bb)
    out.extend(sign*bracket/(p-m)*x/y for x,y in zip(num,den))
 a,b=min(out),max(out)
 return (-b,-a)if side else(a,b)
@lru_cache(maxsize=50000)
def endpoint_delta(side,Mi,Ti,Mj,Tj):
 return difference_bound(side,Mi,Ti,Mj,Tj)
def compare(A,qA,B,qB):
 # Difference of weighted endpoint linear interpolation. Four paired
 # differences retain common-source cancellation for every term.
 sides=[]
 for s in (0,1):
  X,Y=A['A'][s],B['A'][s];sum0=(F(0),F(0))
  for i,wa in enumerate((1-qA,qA)):
   for j,wb in enumerate((1-qB,qB)):
    if wa*wb==0:continue
    d=endpoint_delta(s,X['M'],X['ends'][i],Y['M'],Y['ends'][j])
    sum0=add(sum0,mul(P(wa*wb),d))
  sides.append(sum0)
 x,y=sides
 return min((x[0]+r*y[0])/(1+r)for r in R),max((x[1]+r*y[1])/(1+r)for r in R)
def serialize(c):
 return dict(words=c['words'],charts=c['charts'],cost=c['cost'],weight=c['weight'],rows=c['rows'],normalized_band=list(map(str,c['q'])),lower=list(map(str,c['lo'])),upper=list(map(str,c['hi'])))
def chain(C,a,b,maxedges):
 # Search from bands covering a uniformly. Edge tests always require
 # both directions of overlap; sorting/neighbor limit is search only.
 start=[i for i,c in enumerate(C)if c['lo'][1]<=a<=c['hi'][0]]
 goal={i for i,c in enumerate(C)if c['lo'][1]<=b<=c['hi'][0]}
 mid=lambda x:float((x[0]+x[1])/2)
 order=sorted(range(len(C)),key=lambda i:mid(C[i]['lo']))
 test=0;seen=set(start);queue=list(start);parent={i:None for i in start};margins={};best=None
 for i in queue:
  A=C[i]
  if i in goal:best=i;break
  # Candidate outer ranges must overlap. Prefer rightward progress but
  # no pruning used to claim impossibility.
  options=[j for j in order if j not in seen and C[j]['lo'][0]<=A['hi'][1]and A['lo'][0]<=C[j]['hi'][1]and mid(C[j]['hi'])>mid(A['hi'])]
  options.sort(key=lambda j:abs(mid(C[j]['lo'])-mid(A['hi'])))
  for j in options[:96]:
   B=C[j];test+=1
   if test>maxedges:return None,test,len(seen)
   try:
    x=compare(A,A['q'][1],B,B['q'][0])[0]
    if x<0:continue
    y=compare(B,B['q'][1],A,A['q'][0])[0]
   except ArithmeticError:continue
   if y<0:continue
   seen.add(j);parent[j]=i;margins[j]=(x,y);queue.append(j)
 if best is None:return None,test,len(seen)
 path=[]
 while best is not None:
  path.append(best);best=parent[best]
 path=path[::-1]
 return dict(bands=[serialize(C[i])for i in path],overlap_margins=[list(map(str,margins[i]))for i in path[1:]],
             target=[str(a),str(b)]),test,len(seen)
# Optional center-radius control rather than inherited coarse leaf.
if len(sys.argv)>4:
 p=json.load(open('bad-context-physical-pair.json'))['pair']
 tt=F(json.load(open('residual-physical-fiber.json'))['t']);e=F(sys.argv[4])
 vals=[F(p[k]['p'],p[k]['q'])for k in ('left','right')]+[sum(map(F,p['ratio']))/2]
 Box=[(v-e,v+e)for v in vals]
 xshape,yshape,R=Box;need=[(tt-e,tt+e)]
start=time.monotonic();cand,n,p,capped=collect(K,limit,20000)
print('collected',len(cand),n,p,capped,'seconds',time.monotonic()-start,file=sys.stderr,flush=True)
center=tuple(tuple([sum(t)/2]*2)for t in Box);X0,Y0,R0=center
for c in cand:
 A=[]
 for side in (0,1):
  T=c['A'][side]
  L,H=(image(20 if side==0 else 22,X0 if side==0 else Y0,z,T['M'])for z in T['ends'])
  if side:L,H=ref(L),ref(H)
  A.append((L,H))
 c['mid']=(project(*A,R0,c['q'][0])[0],project(*A,R0,c['q'][1])[1])
# Uniform-overlap graph. Each connected component is pointwise connected.
# Midpoint outer hull overlap is only a necessary/candidate filter.
parent=list(range(len(cand)));size=[1]*len(cand);forest=[];tests=0
def find(i):
 while parent[i]!=i:parent[i]=parent[parent[i]];i=parent[i]
 return i
def merge(i,j):
 x,y=find(i),find(j)
 if x==y:return False
 if size[x]<size[y]:x,y=y,x
 parent[y]=x;size[x]+=size[y];return True
order=sorted(range(len(cand)),key=lambda i:cand[i]['mid'][0])
for i in order:
 X=cand[i]
 options=[j for j in order if j!=i and cand[j]['mid'][0]<=X['mid'][1]and X['mid'][0]<=cand[j]['mid'][1]]
 options.sort(key=lambda j:abs(cand[j]['mid'][0]-X['mid'][1]))
 for j in options[:64]:
  if find(i)==find(j):continue
  Y=cand[j];tests+=1
  if tests>50000:break
  try:
   a=compare(X,X['q'][1],Y,Y['q'][0])[0]
   if a<0:continue
   b=compare(Y,Y['q'][1],X,X['q'][0])[0]
   if b<0:continue
  except ArithmeticError:continue
  assert merge(i,j);forest.append((i,j,str(a),str(b)))
 if tests>50000:break
groups=defaultdict(list)
for i in range(len(cand)):groups[find(i)].append(i)
baseline=intersect(need,uni((c['lo'][1],c['hi'][0])for c in cand))
cover=[];proof=[]
for U in groups.values():
 lo=min(U,key=lambda i:cand[i]['lo'][1]);hi=max(U,key=lambda i:cand[i]['hi'][0])
 l,h=cand[lo]['lo'][1],cand[hi]['hi'][0]
 band=intersect(need,[(l,h)])
 if not band:continue
 cover.extend(band)
 # Save only forest connectivity proof for genuinely new intervals.
 if erase(band,baseline):
  proof.append(dict(vertices=[(i,serialize(cand[i]))for i in U],edges=[e for e in forest if e[0]in U],
                    lo_index=lo,hi_index=hi,covered=[list(map(str,z))for z in band]))
cover=uni(cover);extra=erase(cover,baseline)
print(json.dumps(dict(box=[list(map(str,x))for x in Box],need=[list(map(str,x))for x in need],
 depth=K,nodes=n,candidates=len(cand),capped=capped,edge_tests=tests,forest_edges=len(forest),
 baseline_residual=[list(map(str,x))for x in erase(need,baseline)],moving_residual=[list(map(str,x))for x in erase(need,cover)],
 extra=[list(map(str,x))for x in extra],proof=proof,elapsed=time.monotonic()-start,
 scope='uniform-overlap forest local proof only; no global result'),indent=2))
