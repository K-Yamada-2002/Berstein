"""Independent literal-prefix product DFA; no import from active history
machine, discovery, or old height guard. Exact integer outer DP."""
from pathlib import Path
from fractions import Fraction as F
from collections import defaultdict,deque
from hashlib import sha256
import json,sys
chart,layers=map(Path,sys.argv[1:3])
assert sha256(chart.read_bytes()).hexdigest()=='8ebf9c3df98756f5f58741be21344aa61a2c9217ef153b046f2f0f9d34a775fd'
L=chart.read_text().splitlines();adj=[tuple(map(int,l.split()[:3]))for l in L[1:35]]
masks={int(k):int(v)for k,v in json.loads(layers.read_text())['active'].items()}
patterns=[(17,'1121311231'),(17,'11312112313'),(17,'11312112312'),(32,'32113121123'),(32,'321121311231'),(32,'3231323132')]
for o,w in patterns:
 t=o
 for k,d in enumerate(map(int,w)):
  assert adj[t][d-1]>=0
  active=bool(masks.get(t,0)&(1<<d))
  assert active==(not (w=='11312112312' and k==len(w)-1))
  t=adj[t][d-1]
# State (current chart state, all matched proper literal prefixes
# with state-aware origin). Reconstruct deterministically.
roots=[(i,())for i in range(34)];states=roots.copy();idx={x:i for i,x in enumerate(states)};edges=[];refused=[]
for row,(t,matched) in enumerate(states):
 for d,j in enumerate(adj[t],1):
  if j<0:continue
  s=str(d);new=set();bad=[]
  for p,k in matched:
   w=patterns[p][1]
   if w[k]==s:
    if k+1==len(w):bad.append(p)
    else:new.add((p,k+1))
  for p,(o,w) in enumerate(patterns):
   if o==t and w[0]==s:
    assert len(w)>1;new.add((p,1))
  if bad:refused.append((row,d,j,bad));continue
  if not masks.get(t,0)&(1<<d):assert not new # reset after any legal inactive edge
  x=(j,tuple(sorted(new)))
  if x not in idx:idx[x]=len(states);states.append(x)
  edges.append((row,d,idx[x]))
assert all((16,2,16) in edges for _ in [0])
pads=[]
for i in range(34):
 seen={i};q=deque([(i,'')])
 while q:
  t,w=q.popleft()
  if t==16:pads.append(w);break
  if len(w)==4:continue
  for d,j in enumerate(adj[t],1):
   if j>=0 and j not in seen:seen.add(j);q.append((j,w+str(d)))
 else:raise AssertionError('pad')
assert max(map(len,pads))<min(len(w)for i,w in patterns)
out=defaultdict(list)
for i,d,j in edges:out[('R',i)].append((d,('R',j)));out[('L',j)].append((d,('L',i)))
for i,w,j in [(1,'11111131231',32),(32,'13213111111',1)]:
 cur=('L',i)
 for k,d in enumerate(w):
  nxt=('R',j)if k==len(w)-1 else ('S',i,k);out[cur].append((int(d),nxt));cur=nxt
alive=set(out)
while True:
 new={v for v in alive if any(j in alive for d,j in out[v])}
 if new==alive:break
 alive=new
ids={v:i for i,v in enumerate(sorted(alive))};A=10**60;V=[(0,A)]*len(ids)
ev=[(ids[i],d,ids[j])for i in ids for d,j in out[i]if j in ids]
# Enclose exact min and max separately. Start both within [0,1].
V=[(0,A,0,A)]*len(ids)
for _ in range(160):
 nxt=[(A,A,0,0)]*len(ids)
 for i,d,j in ev:
  ml,mh,ML,MH=V[j];a,b,c,e=nxt[i]
  nxt[i]=(min(a,A*A//(d*A+MH)),min(b,-(-A*A//(d*A+ML))),max(c,A*A//(d*A+mh)),max(e,-(-A*A//(d*A+ml))))
 V=nxt
heights=[]
for i,d,j in edges:
 if d==3 and ('L',i)in ids and ('R',j)in ids:
  a=V[ids[('L',i)]];b=V[ids[('R',j)]]
  heights.append((3*A+a[2]+b[2],3*A+a[3]+b[3],i,j))
lo=max(h[0]for h in heights);hi=max(h[1]for h in heights)
def cf(w,x):
 for d in w[::-1]:x=1/(int(d)+x)
 return x
# Both prefix maps are decreasing. Use lower enclosure of minima.
fixed=3+cf('213111111',F(V[ids[('R',1)]][0],A))+cf('1',F(V[ids[('R',32)]][0],A))
LIMIT=F('4.311784014240');assert fixed<F(lo,A)
assert F(hi,A)+F(2,2**79)<LIMIT
# independent product upper matches old active-history discovery at 28 digits
assert F('4.31178401423965')<F(lo,A)<=F(hi,A)<F('4.31178401423967')
print(json.dumps({'chart_sha':sha256(chart.read_bytes()).hexdigest(),'patterns':patterns,'states':len(states),'edges':len(edges),'refused_edges':len(refused),'pad_max':max(map(len,pads)),'eligible_three_edges':len(heights),'lower':str(F(lo,A)),'upper':str(F(hi,A)),'decimal':[float(F(lo,A)),float(F(hi,A))],'fixed_noncentral_upper':str(fixed),'guard_with_splice_margin':str(LIMIT),'scope':'rank-free conditional guard, mixed suffix policy and rank/landing proof unestablished'},indent=2))
