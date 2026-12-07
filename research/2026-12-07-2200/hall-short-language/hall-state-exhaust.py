"""Exhaust edge-deleted stationary short languages for one-digit Hall splitting."""
from itertools import product
from fractions import Fraction as F
import collections,json,runpy,sys
mk=runpy.run_path('exact-bulk-dfa.py')['mk']
N=1<<48;NN=N*N
def f(d,z):return NN//(d*N+z)
def g(d,z):
 q=d*N+z;return (NN+q-1)//q
def subgraphs(B):
 G=mk(B);S=sorted(G); e=[(S.index(a),int(d),S.index(b))for a in S for d,b in sorted(G[a].items())]
 assert len(e)<=16
 out=set();n=len(S)
 for m in range(1,1<<len(e)):
  E=[x for i,x in enumerate(e)if m>>i&1]
  if len(E)<=1:continue
  A=[1<<j for j in range(n)]
  for a,d,b in E:A[a]|=1<<b
  for k in range(n):
   for j in range(n):
    if A[j]>>k&1:A[j]|=A[k]
  cc=collections.defaultdict(list)
  for a,d,b in E:
   if A[b]>>a&1:
    key=tuple(j for j in range(n) if A[a]>>j&1 and A[j]>>a&1)
    cc[key].append((a,d,b))
  for k,q in cc.items():
   if len(q)>len(k):out.add(tuple(q))
 return S,e,out
def intervals(A):
 n=len(A)
 V=[(N//4,4*N//5+1,N//4,4*N//5+1)]*n
 for k in range(31):
  W=[]
  for arc in A:
   if not arc:W.append(None);continue
   E=[(f(d,V[b][3]),g(d,V[b][2]),f(d,V[b][1]),g(d,V[b][0]))for d,b in arc]
   W.append((min(x[0]for x in E),min(x[1]for x in E),max(x[2]for x in E),max(x[3]for x in E)))
  V=W
 return V
def evaluate(E,n):
 A=[[]for i in range(n)]
 for a,d,b in E:A[a].append((d,b))
 V=intervals(A)
 def state(arc):
  if len(arc)<2:return None
  X=[(f(d,V[b][3]),g(d,V[b][2]),f(d,V[b][1]),g(d,V[b][0]))for d,b in sorted(arc,reverse=True)]
  def ratio(l,k,h):
   a,b,c,d=X[l],X[k-1],X[k],X[h-1]
   assert c[0]>b[3]
   gg=c[0]-b[3];GG=c[1]-b[2]
   # At r = 0 (required in a uniform shape box) these are conservative
   # upper bounds on both possible bridge/gap ratios. For fixed positive
   # r<=1 the left ratio cannot gain more than (1+c.upper)/(1+a.lower),
   # and the right ratio never increases. Also report this looser upper.
   def r0(u,v):return F(min(u,v),gg)
   w=b[3]-a[0];w1=d[3]-c[0]
   plain=r0(w,w1)
   anywhere=min(F(w*(N+c[1]),gg*(N+a[0])),F(w1,gg))
   lower=min(F(b[2]-a[1],GG),F((d[2]-c[1])*(N+b[2]),GG*(N+d[3])))
   return (max(0,lower),plain,anywhere)
  def sweep(i,j,k):
   z=[ratio(i,j,k)]
   if j-i==2:z.append(ratio(i,i+1,j))
   if k-j==2:z.append(ratio(j,j+1,k))
   return tuple(min(q[t]for q in z)for t in range(3))
  choices=[sweep(0,j,len(X)) for j in range(1,len(X))]
  return tuple(max(q[t]for q in choices)for t in range(3))
 S=[v for a in A if (v:=state(a)) is not None]
 assert S
 return tuple(min(q[t]for q in S)for t in range(3))
if __name__=='__main__':
 for b in sys.argv[1:]:
  S,E,M=subgraphs(b.split(','));pl=[]
  for m in sorted(M):
   q=evaluate(m,len(S));pl.append((q,m))
  out=[]
  for i in range(3):
   q,m=max(pl,key=lambda k:k[0][i]);out.append(dict(value=str(q[i]),decimal=float(q[i]),edges=[(S[a],str(d),S[t])for a,d,t in m]))
  print(json.dumps(dict(bans=b,original_states=len(S),original_edges=len(E),scc_languages=len(M),best=dict(zip(('certified_lower','upper_at_shape_zero','upper_for_any_shape'),out)))),flush=True)
