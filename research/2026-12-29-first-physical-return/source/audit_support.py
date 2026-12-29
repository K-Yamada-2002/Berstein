# Independent literal-window reconstruction, no use of support.py.
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from collections import defaultdict,deque
import json,sys
def mat(w):
 A,B,C,D=1,0,0,1
 for d in map(int,w): A,B,C,D=B,A+d*B,D,C+d*D
 return A,B,C,D
def frac(w,x):
 A,B,C,D=mat(w)
 return (A*x+B)/(C*x+D)
def in_ranges(x,rr):
 return any(a<=x<=b for a,b in rr)
def covers(a,b,r):
 # closed interval coverage by sorted union r, exact
 for u,v in r:
  if u<=a<=v:
   if v>=b:return True
   a=v
  elif u>a:return False
 return False
def load(support):
 with open(support) as f:
  n,T=map(int,f.readline().split())
  R=[]
  for _ in range(n):
   k,*v=map(int,f.readline().split());assert len(v)==2*k
   pairs=list(zip(v[::2],v[1::2]));assert all(a<b for a,b in pairs)
   assert all(b<c for (_,b),(c,_) in zip(pairs,pairs[1:]))
   R.append([(F(a,T),F(b,T)) for a,b in pairs])
  assert not f.read().strip()
 return R
def physical_bounds(cfg,support,depth):
 q=json.load(open(cfg)); n=len(q['charts']);o=q['labels'].index('*');mem=max(map(len,q['bans']))-1
 R=load(support);sh=[[F(k,2**40) for k in h] for h in q['shapes']]
 assert len(R)==n
 assert all(F(-1,30)<a<b<F(1,30) for rr in R for a,b in rr)
 # Reconstruct all ordinary states via literal suffixes.
 contexts=defaultdict(set);todo=deque((i,w) for i,w in enumerate(q['labels'][:o]))
 while todo:
  i,w=todo.popleft();w=w[-mem:]
  if i in contexts[w]:continue
  assert not any(b in w for b in q['bans'])
  contexts[w].add(i)
  for d in '123':
   t=q['edges'][i][int(d)-1];allowed=not any(b in w+d for b in q['bans'])
   assert allowed==(t>=0)
   if allowed:assert t<o;todo.append((t,(w+d)[-mem:]))
 for w,S in contexts.items():assert len(S)==1
 # Independently check ordinary/partial shape hull invariance.
 for i,row in enumerate(q['edges']):
  for d,j in enumerate(row,1):
   if j<0:continue
   a,b=sh[i];l,h=sorted((1/(d+a),1/(d+b)));A,B=sh[j]
   assert A<=l<h<=B
  for j in (q['partial'][i],q['second'][i]):
   if j>=0:
    assert i<o<=j<n
    assert all(e<0 or e==b for e,b in zip(q['edges'][j],q['edges'][i]))
    assert sh[j][0]<=sh[i][0] and sh[i][1]<=sh[j][1]
 # Enumerate all literal suffixes of depth digits after a depth>=mem context.
 # Every actual root starts with length>=mem+depth; thereafter a zero
 # restriction does not erase the already computed past.
 count=0
 for w,S in contexts.items():
  if len(w)<mem:continue
  i=next(iter(S))
  for digs in product('123',repeat=depth):
   v=''.join(digs)
   if any(b in w+v for b in q['bans']):continue
   j=next(iter(contexts[(w+v)[-mem:]]));p=i
   for d in v:p=q['edges'][p][int(d)-1];assert p>=0
   assert p==j
   x,y=sorted((frac(v[::-1],F(0)),frac(v[::-1],F(1))))
   for k in (j,q['partial'][j],q['second'][j]):
    if k<0:continue
    a,b=max(x,sh[k][0]),min(y,sh[k][1])
    if a>b:continue
    A,B,C,D=q['charts'][k]
    assert A-a*B>0 and A-b*B>0
    u,vv=sorted(((D*a-C)/(A-B*a),(D*b-C)/(A-B*b)))
    # Need strict padding (actual points interior), checked by shrinking all supplied intervals.
    eps=F(1,10**7)
    assert covers(u,vv,[(l+eps,h-eps) for l,h in R[k]]),(w,v,k,u,vv)
    count+=1
 # Independently examine physical formulas at literal binary root pasts,
 # including both chart signs, with an actual integer matrix equation.
 roots=[]
 for n0 in (mem+depth,mem+depth+1):
  for digs in product('12',repeat=n0):
   v=''.join(digs);j=next(iter(contexts[v[-mem:]]))
   A,B,C,D=mat(v);rho=F(C,D)
   if not(sh[j][0]<=rho<=sh[j][1]):continue
   a,b,c,d=q['charts'][j]
   M=(A*d-B*c,-A*b+B*a,C*d-D*c,-C*b+D*a)
   k=F(M[2],M[3]);assert k==(rho*d-c)/(a-rho*b)
   assert in_ranges(k,R[j]);roots.append((v,j,M,k))
 # pair representative roots and verify direct cleared equation vs
 # G=bP+aQ+abZ. Coefficients need not normalized here.
 tested=0
 for u,i,U,ki in roots[:32]:
  for v,j,V,kj in roots[-32:]:
   for T in (F(43,10),F(429,100),F(431,100)):
    sg=(-1)**(len(u)+len(v))
    a,b,c,d=U;e,f,g,h=V;e*=sg;g*=sg;kj0=sg*kj
    A=a*h+c*f-(T-3)*c*h
    B=b*g+d*e-(T-3)*d*g
    G=a*g+c*e-(T-3)*c*g
    Z=(T-3)*d*h-b*h-d*f
    assert G==kj0*A+ki*B+ki*kj0*Z
    tested+=1
 return q,R,dict(ordinary_states=o,literal_contexts=len(contexts),suffix_depth=depth,interval_obligations=count,root_equations=tested)
def witnesses(q,R,file):
 N=len(q['charts']);W=len(q['cuts'])-1
 bad=[]
 for row,atom,gb,q0,g0,z0,n in json.load(open(file))['witnesses']:
  sg=(row//W)%2;j=row//(2*W)%N;i=row//(2*W*N)
  Q,G,Z=map(F,(q0,g0,z0));P=1-Q
  r=R[j] if not sg else [(-b,-a) for a,b in R[j]]
  assert P>F(1,6) and Q>F(1,6) and abs(Z)<1
  live=any(c*P+a*Q+a*c*Z<=G<=d*P+b*Q+b*d*Z for a,b in R[i] for c,d in r)
  if not live:bad.append([row,atom,gb])
 return bad
if __name__=='__main__':
 q,R,result=physical_bounds(*sys.argv[1:3],int(sys.argv[3]))
 result['excluded_witnesses']=witnesses(q,R,sys.argv[4])
 result['exclusions']=len(result['excluded_witnesses']);print(json.dumps(result,indent=2))
