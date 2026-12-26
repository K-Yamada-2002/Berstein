"""Independent exact root/guard and local-outer-gap certificates.
No imports from original Chart, Binding, or discovery/outer sweep.
"""
from fractions import Fraction as F
from pathlib import Path
from functools import lru_cache
from bisect import bisect_left
from collections import deque
import json,sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"2026-12-26-low-union-guards"))
def mat(w):
 p,a,q,b=0,1,1,0
 for d in map(int,w):p,a,q,b=d*p+a,p,d*q+b,q
 return p,a,q,b
def image(w,I):
 p,a,q,b=mat(w);l,h=I
 v=[(p+a*x)/(q+b*x)for x in (l,h)]
 return min(v),max(v)
def literal(B):
 L=max(map(len,B))-1;S=[''];E={};seen={''}
 for s in S:
  row={}
  for d in '123':
   v=s+d
   if any(v.endswith(b)for b in B):continue
   t=v[-L:]
   row[d]=t
   if t not in seen:S.append(t);seen.add(t)
  E[s]=row
 live=set(S)
 while True:
  x={s for s in live if any(t in live for t in E[s].values())}
  if x==live:break
  live=x
 E={s:{d:t for d,t in E[s].items()if t in live}for s in live}
 hub='2'*L;assert hub in E and E[hub]['2']==hub
 reverse={s:[]for s in E}
 for s,row in E.items():
  for t in row.values():reverse[t].append(s)
 d={hub:0};queue=[hub]
 for s in queue:
  for t in reverse[s]:
   if t not in d:d[t]=d[s]+1;queue.append(t)
 assert set(d)==live
 return L,E,max(d.values())
def main(name):
 P=Path(name);j=json.load(open(P/'roots.json'));cfg=json.load(open(j['source']));B=cfg['bans'];cap=F(cfg['cap']);R=3 if j.get('guard_method')=='delta'else 4
 from audit_literal import graph,integer_cap
 G0,G1,G2=graph(B);capcheck=integer_cap(G0,G1,G2);assert F(capcheck['upper'])<cap;cap=F(capcheck['upper'])
 L,E,pad=literal(B);ls=(P/'chart').read_text().splitlines();N,W,D,T,Q=map(int,ls[0].split());st=[list(map(int,x.split()))for x in ls[1:N+1]]
 cuts=[F(int(x),Q)for x in ls[N+1].split()];p0=[list(map(int,l.split()))for l in ls[N+2:]]
 assert len(p0) in (1,2) and len(cuts)==W*T+1 and all(len(x)==N for x in p0)
 if len(p0)==1:p0.append([-1]*N)
 # Independent chart shape closure and restriction correctness.
 for i,row in enumerate(st):
  a,b=map(lambda x:F(x,Q),row[3:5]);assert 0<=a<b<=1
  for d,t in enumerate(row[:3],1):
   if t<0:continue
   x,y=F(st[t][3],Q),F(st[t][4],Q);assert x<=1/(d+b)<=1/(d+a)<=y
  for e in p0:
   t=e[i]
   if t<0:continue
   assert all((j<0 or j==k)for j,k in zip(st[t][:3],row[:3]))
   assert st[t][3]<=row[3] and row[4]<=st[t][4] and all(v[t]<0 for v in p0)
 # Exact greedy tail bounds using literal suffix states, common extremal
 # continuation independent of prefix matrix.
 @lru_cache(None)
 def extrema(s):
  val=[]
  for wantmin in (True,False):
   v=s;w=''
   for p in range(100):
    d=(max if (p%2==0)==wantmin else min)(E[v]);w+=d;v=E[v][d]
   val.append(image(w,(F(0),F(1))))
  return val
 @lru_cache(None)
 def side(w):
  s='';assert len(w)>=R
  for d in w:s=E[s][d]
  lo,hi=extrema(s);ends=[image(w,k)for k in (lo,hi)]
  if len(w)%2:ends.reverse()
  lo,hi=ends;width=(hi[0]-lo[1],hi[1]-lo[0]);assert width[0]>0
  return s,lo,hi,width
 checked=set();state_seen=set();state_raw={}
 def product_check(s,i):
  queue=[(s,i)]
  for x,k in queue:
   if (x,k)in checked:continue
   checked.add((x,k));r=st[k]
   if k not in state_seen:
    state_seen.add(k);state_raw[k]=x
    lo,hi=extrema(x);a,b,c,d=map(lambda t:F(t,Q),r[5:9])
    assert a<=lo[0]<=lo[1]<=b<c<=hi[0]<=hi[1]<=d
   for d in '123':
    y=E[x].get(d);t=r[int(d)-1];assert (y is None)==(t<0),(x,k,d,y,t)
    if y is not None and (y,t)not in checked:queue.append((y,t))
 def shape(w,i):
  _,_,q,b=mat(w);r=F(b,q)
  assert F(st[i][3],Q)<=r<=F(st[i][4],Q)
 roots=j['roots'];records=[]
 for n,r in enumerate(roots):
  w,v=r['pair'];u,z=side(w),side(v)
  # choose canonical orientation from exact physical widths.
  if z[3][0]>u[3][1]:w,v=v,w;u,z=z,u
  else:assert u[3][0]>=z[3][1] or w==v
  i,k=divmod(r['row']//W//2,N);sign=(r['row']//W)%2
  assert sign==((len(w)+len(v))%2)
  shape(w,i);shape(v,k);product_check(u[0],i);product_check(z[0],k)
  p=r['row']%W;rat=(F(1),F(1))if w==v else (z[3][0]/u[3][1],z[3][1]/u[3][0])
  assert cuts[p*T]<=rat[0]<=rat[1]<=cuts[(p+1)*T]
  a=r['atom'];l,h=(D-a-1,D-a)if len(w)%2 else (a,a+1)
  lo=3+((D-l)*(u[1][1]+z[1][1])+l*(u[2][1]+z[2][1]))/D
  hi=3+((D-h)*(u[1][0]+z[1][0])+h*(u[2][0]+z[2][0]))/D
  dl,dh=map(F,r['guaranteed'])
  assert lo<=dl<dh<=hi,(r['pair'],lo,dl,dh,hi)
  # All roots contain only 1,2. Check actual future-language equality
  # after all-2 left padding, then bound the difference in the inward CF
  # tail at any nonfixed position by the fixed root denominator.
  guards=[]
  for x,t in ((w,u),(v,z)):
   assert set(x)<=set('12')
   s0=''
   for d in '2'*L+x:s0=E[s0][d]
   pending=[(t[0],s0)];seen=set()
   for a0,b0 in pending:
    if (a0,b0)in seen:continue
    seen.add((a0,b0));assert set(E[a0])==set(E[b0])
    pending.extend((E[a0][e],E[b0][e])for e in E[a0]if (E[a0][e],E[b0][e])not in seen)
   _,_,den,_=mat(x)
   if j.get('guard_method')=='delta':
    # Independently compare actual central residual with the all-two tail.
    J=(F(1,4),F(4,5));central=image('3',J);two=image('2'*100,(F(0),F(1)))
    assert central[1]<two[0]
    a=image(x[::-1],central);b=image(x[::-1],two)
    delta=max(abs(u-v)for u in a for v in b)
    if len(x)%2==0:
     assert a[1]<b[0] # increasing map: first difference cannot raise height
     delta*=F(16,25)
    guards.append(cap+delta)
   else:guards.append(cap+F(1,den*den))
  assert max(guards)<dl
  records.append({'id':n,'row':r['row'],'atom':r['atom'],'pair':r['pair'],'guard':str(max(guards))})
 # Independently check every reachable two-digit restriction's true
 # extrema: choose largest digit for the minimum, smallest for maximum,
 # and attach the exact child greedy extrema with reversal of parity.
 partial_seen=set()
 for row in p0:
  for i,x in enumerate(row):
   if x<0 or i not in state_raw:continue
   y=state_raw[i];ds=[d for d,t in enumerate(st[x][:3],1)if t>=0]
   assert len(ds)==2 and all(str(d)in E[y]for d in ds)
   a,b=ds
   mi=image(str(b),extrema(E[y][str(b)])[1])
   ma=image(str(a),extrema(E[y][str(a)])[0])
   l0,l1,h0,h1=map(lambda q:F(q,Q),st[x][5:9])
   assert l0<=mi[0]<=mi[1]<=l1<h0<=ma[0]<=ma[1]<=h1
   partial_seen.add(x)
 # Independent exact absence checks on proposed physical-root gaps.
 gap_rows=[json.loads(l)for l in (P/'outer8.jsonl').read_text().splitlines()]if (P/'outer8.jsonl').exists()else []
 @lru_cache(None)
 def cylinders(w,k):
  p=M=mat(w);s='';
  for d in w:s=E[s][d]
  out=[]
  def visit(t,m,n):
   if not n:
    p,a,q,b=m;x,y=(F(4*p+a,4*q+b),F(5*p+4*a,5*q+4*b));out.append((min(x,y),max(x,y)));return
   p,a,q,b=m
   for d,v in E[t].items():
    e=int(d);visit(v,(e*p+a,p,e*q+b,q),n-1)
  visit(s,M,k);out.sort()
  # Our independent graph removes dead futures, unlike the outer discovery.
  # Fewer outer cylinders are safe as long as every real path is retained.
  assert all(out[k][1]<=out[k+1][0]for k in range(len(out)-1))
  return out
 gaps=[];Q0=1<<60
 for g in gap_rows:
  if not g['gap_width']:continue
  r=roots[g['id']];w,v=r['pair'];a,b=g['largest_gap']
  lo=F(3*a+b,4*Q0);hi=F(a+3*b,4*Q0);dl,dh=map(F,r['guaranteed'])
  assert dl<lo<hi<dh
  X=cylinders(w,g['depth']);Y=cylinders(v,g['depth']);ends=[h for l,h in Y]
  for l,h in X:
   k=bisect_left(ends,lo-3-h)
   assert k==len(Y)or Y[k][0]>hi-3-l,(r['pair'],g['id'],l,h,Y[k],lo,hi)
  gaps.append({'id':g['id'],'pair':r['pair'],'row':r['row'],'atom':r['atom'],'cylinders':[len(X),len(Y)],'closed_exclusion':[str(lo),str(hi)],'width':str(hi-lo)})
 print(json.dumps({'candidate':name,'raw_graph_cap':capcheck,'literal_future_states':len(E),'max_pad_length':pad,'product_pairs':len(checked),'ordinary_states_checked':len(state_seen),'partial_states_checked':len(partial_seen),'root_count':len(records),'roots':records,'physical_gap_count':len(gaps),'gaps':gaps}))
if __name__=='__main__':main(sys.argv[1])
