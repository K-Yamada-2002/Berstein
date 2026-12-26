from fractions import Fraction as F
from pathlib import Path
from collections import deque,defaultdict
from hashlib import sha256
import json,sys
base=Path(__file__).resolve().parents[2]
root=('111111','1231')
bans0=json.loads((base/'research/2026-12-20-width/hazel.json').read_text())['bans']
spec=[bans0+['3211'],bans0+['21123','31123']]
p=Path(sys.argv[1]).resolve()
def dfa(bans):
 Q={w[:i]for w in bans for i in range(len(w))}
 def step(s,d):
  w=s+str(d)
  if any(w.endswith(b)for b in bans):return None
  return max((q for q in Q if w.endswith(q)),key=len)
 return step
def scan(step,w):
 s=''
 for d in w:
  s=step(s,int(d));assert s is not None
 return s
def reach(step,start):
 todo=[start];G={}
 while todo:
  x=todo.pop()
  if x in G:continue
  G[x]=[(d,t)for d in (1,2,3)if(t:=step(x,d))is not None]
  todo +=[t for d,t in G[x]if t not in G]
 return G
def hull(G,n=512):
 # Prune states without infinite continuations. Independent finite-depth DP:
 # L_0=0,U_0=1, extrema over first d using F_d decreasing.
 live=set(G)
 while True:
  new={s for s in live if any(t in live for d,t in G[s])}
  if live==new:break
  live=new
 G={s:[(d,t)for d,t in G[s]if t in live]for s in live}
 l={s:F(0)for s in G};u={s:F(1)for s in G}
 for _ in range(n):
  l,u=({s:min(1/(d+u[t])for d,t in ar)for s,ar in G.items()},
       {s:max(1/(d+l[t])for d,t in ar)for s,ar in G.items()})
 return l,u
def prefix(w,x):
 for d in reversed(w):x=1/(int(d)+x)
 return x
def bounds(w,l,u):return tuple(sorted((prefix(w,l),prefix(w,u))))
def readchart(path):
 lines=path.read_text().splitlines();N,W,D,T,Q=map(int,lines[0].split())
 data=[list(map(int,l.split()))for l in lines[1:N+1]];cuts=list(map(int,lines[N+1].split()));partial=list(map(int,lines[N+2].split()))
 assert all(len(t)==9 for t in data) and len(partial)==N and len(cuts)==W*T+1
 return data,cuts,partial,(N,W,D,T,Q)
def audit(order,name):
 mixed=p/name; data,cuts,part,(N,W,D,T,Q)=readchart(mixed/'chart')
 assert N==84 and D==208
 sources=[p/['short3211','short21123'][i]for i in order]
 for k,src in enumerate(sources):
  c,cu,pp,(n,w,g,t,q)=readchart(src/'chart')
  assert(n,w,g,t,q)==(42,W,D,T,Q) and cu==cuts
  assert data[k*n:(k+1)*n]==[[v+k*n if v>=0 else -1 for v in a[:3]]+a[3:]for a in c]
  assert part[k*n:(k+1)*n]==[v+k*n if v>=0 else -1 for v in pp]
  geom=(src/'geometry').read_text().splitlines();sm=(src/'shape.mask').read_text().splitlines()
  assert (mixed/'geometry').read_text().splitlines()[1+k*n:1+(k+1)*n]==geom[1:]
  assert (mixed/'shape.mask').read_text().splitlines()[1+k*n:1+(k+1)*n]==sm[1:]
 # Verify shape interval closure and restricted partial letters; no reliance on search mask.
 for s,row in enumerate(data):
  sl,sh=F(row[3],Q),F(row[4],Q)
  assert 0<=sl<sh<=1
  for d,t in enumerate(row[:3],1):
   if t<0:continue
   assert t//42==s//42 and t%42<34
   tl,th=F(data[t][3],Q),F(data[t][4],Q)
   assert tl<=1/(d+sh)<=1/(d+sl)<=th
  if part[s]>=0:
   t=part[s];assert t//42==s//42 and s%42<34 and t%42>=34
   assert data[t][:3]==[-1]+row[1:3]
   assert F(data[t][3],Q)<=sl<=sh<=F(data[t][4],Q)
   # Restricted digit union extrema have first digit 3 for minimum
   # and 2 for maximum; invert child endpoint enclosures.
   A=data[row[2]]; B=data[row[1]]
   assert F(data[t][5],Q)<=1/(3+F(A[8],Q))<=1/(3+F(A[7],Q))<=F(data[t][6],Q)
   assert F(data[t][7],Q)<=1/(2+F(B[6],Q))<=1/(2+F(B[5],Q))<=F(data[t][8],Q)
 # Independent literal rooted language audit, build suffix prefix state automata.
 gs=[];starts=[];ls=[];us=[];pairs=[]
 rootdata=json.loads((mixed/'root.json').read_text())
 for k,which in enumerate(order):
  step=dfa(spec[which]);start=scan(step,root[k]);G=reach(step,start);l,u=hull(G)
  gs.append(G);starts.append(start);ls.append(l);us.append(u)
  # Independent matching root state: check actual root through full prefix automaton,
  # then verify exactly the proposed chart state's full continuation language (product).
  r=rootdata['entry'][k]+42*k
  todo=[(start,r)];seen=set()
  while todo:
   s,t=todo.pop()
   if(s,t)in seen:continue
   seen.add((s,t));expect=dict(G[s]);obs=data[t][:3]
   for d,tt in enumerate(obs,1):
    assert (tt>=0)==(d in expect)
    if tt>=0:todo.append((expect[d],tt))
   # finite depth DP's extrema bracket true extrema from both sides via error estimate.
   # Check chart endpoint boxes using DP bounds and common width epsilon.
   err=F(1,2**(512-1))
   assert F(data[t][5],Q)<=l[s]<=l[s]+err<=F(data[t][6],Q)
   assert F(data[t][7],Q)<=u[s]-err<=u[s]<=F(data[t][8],Q)
  pairs.append(len(seen))
 # Graph records direction. Outward edges from rooted DFA; inward reversed edges.
 G=defaultdict(list);centers=[]
 for k,g in enumerate(gs):
  for s,ar in g.items():
   for d,t in ar:
    G[k,'R',s].append((d,(k,'R',t)))
    G[k,'L',t].append((d,(k,'L',s)))
    if d==3:centers.append(((k,'L',s),(k,'R',t)))
 for k in (0,1):
  j=1-k;w=root[k][::-1]+'3'+root[j];cur=(k,'L',starts[k])
  for z,d in enumerate(w):
   nxt=(j,'R',starts[j])if z==len(w)-1 else (k,'S',z)
   G[cur].append((int(d),nxt));cur=nxt
  # Every rooted legal tail state can reach a state with an all-2 forever continuation.
  step=dfa(spec[order[k]])
  padstate=scan(step,'2'*20)
  for s in gs[k]:
   todo=deque([(s,0)]);seen={s}
   while todo:
    t,dep=todo.popleft()
    if t==padstate:
     assert dep<=4;break
    for d,v in gs[k][t]:
     if v not in seen:seen.add(v);todo.append((v,dep+1))
   else:raise AssertionError(('no pad',s))
 l,u=hull(G)
 vals=[3+u[a]+u[b]for a,b in centers if a in u and b in u]
 # fixed noncentral 3 only, in right root 1231.
 a=bounds('213111111',ls[0][starts[0]],us[0][starts[0]])[1]
 b=bounds('1',ls[1][starts[1]],us[1][starts[1]])[1]
 fixed_upper=3+a+b;cap=max([fixed_upper]+vals)
 # Read central row and atom intervals independently: exact lower/upper
 # enclosures for each rooted arm and width ratio. DP extrema error
 # <=2^-511 via standard cylinder contraction.
 err=F(1,2**511);sides=[]
 for k,w in enumerate(root):
  l0,u0=ls[k][starts[k]],us[k][starts[k]]
  if len(w)%2==0:
   m=(prefix(w,l0),prefix(w,l0+err));M=(prefix(w,u0-err),prefix(w,u0))
  else:
   m=(prefix(w,u0),prefix(w,u0-err));M=(prefix(w,l0+err),prefix(w,l0))
  wd=(M[0]-m[1],M[1]-m[0]);sides.append((rootdata['entry'][k]+42*k,len(w)%2,m,M,wd))
 # Verify literal root shape from reverse recurrence
  shape=F(0)
  for d in w:shape=1/(int(d)+shape)
  r=sides[-1][0];assert F(data[r][3],Q)<=shape<=F(data[r][4],Q)
 sides.sort(key=lambda s:s[4][0],reverse=True);i,pi,m,M,w=sides[0];j,pj,a,A,v=sides[1]
 lo,hi=v[0]/w[1],v[1]/w[0]
 possible=[k for k in range(W)if F(cuts[T*k],Q)<=lo<=hi<=F(cuts[T*(k+1)],Q)]
 assert len(possible)==1;row=(2*(i*N+j)+(pi^pj))*W+possible[0];assert row==rootdata['row']
 # Independently check full initial row mask: exactly cross rectangle, no same-family pairs.
 with (mixed/'rows').open()as f:
  for i0 in range(N):
   for j0 in range(N):
    want='0 208\n' if i0//42!=j0//42 else '\n'
    for z in range(2*W):assert f.readline()==want
  assert f.read()==''
 for item in rootdata['band']:
  atom=item['atom'];a0,b0=(D-atom-1,D-atom)if pi else(atom,atom+1)
  # Submitted band is more inward than independent exact enclosures.
  L=3+((D-a0)*(m[1]+a[1])+a0*(M[1]+A[1]))/D
  H=3+((D-b0)*(m[0]+a[0])+b0*(M[0]+A[0]))/D
  assert L<=F(item['lo'])<F(item['hi'])<=H
  assert cap+F(2,2**79)<F(item['lo'])
 return dict(name=name,dfa_states=[len(g)for g in gs],product_pairs=pairs,centers=len(vals),fixed_upper=str(fixed_upper) ,cap=str(cap),cap_float=float(cap),row=row,ratio_bin=possible[0]-W,atoms=[v['atom']for v in rootdata['band']],sha={f:sha256((mixed/f).read_bytes()).hexdigest()for f in ('chart','rows','geometry','shape.mask','root.json')})
if __name__=='__main__':print(json.dumps([audit([0,1],'mixedAB'),audit([1,0],'mixedBA')],indent=2))
