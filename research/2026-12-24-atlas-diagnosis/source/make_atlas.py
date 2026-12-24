"""Construct nonuniform reachable-shape atlas: exact past-hull gaps at K
plus targeted previously obstructed shape coordinates. Only skip cells wholly
inside certified gaps. Endpoint cuts rounded strictly into gaps."""
from pathlib import Path
from fractions import Fraction as F
import json,sys
chart,root,receipt=map(Path,sys.argv[1:4]);K=int(sys.argv[4]);S=int(sys.argv[5]);ri,rj=map(int,sys.argv[6:8]);out=Path(sys.argv[8]);raw=list(map(int,chart.read_text().split()));N,W,D,T,Q=raw[:5];states=[raw[5+9*i:5+9*(i+1)]for i in range(N)];extra=raw[5+9*N+W*T+1:];assert len(extra)==2*N;menus=list(zip(extra[:N],extra[N:]));H=[(F(x[3],Q),F(x[4],Q))for x in states];R=json.loads(root.read_text())

def merge(xs):
 out=[]
 for a,b in sorted(xs):
  if out and a<=out[-1][1]:out[-1]=(out[-1][0],max(out[-1][1],b))
  else:out.append((a,b))
 return out

def zero(xs):
 y=[list(x)for x in xs]
 for i,es in enumerate(menus):
  for j in es:
   if j>=0:y[j]+=xs[i]
 return [merge(x)for x in y]

def step(xs):
 y=[[]for _ in states]
 for i,es in enumerate(states):
  for d,j in enumerate(es[:3],1):
   if j>=0:
    for a,b in xs[i]:y[j].append((1/(d+b),1/(d+a)))
 return zero(y)
A=zero([[h]for h in H]);E=[[]for _ in states]
for i,w in zip((ri,rj),R['pair']):
 r=F(0)
 for d in w:r=1/(int(d)+r)
 E[i].append((r,r))
E=zero(E);early=[list(x)for x in E]
for k in range(K):
 A=step(A)
 if k+1<K:E=step(E);early=[merge(a+b)for a,b in zip(early,E)]
full=[merge(a+b)for a,b in zip(A,early)]
WIT=[[]for _ in states]
for a in map(json.loads,receipt.read_text().splitlines()):
 if a['excluded']:
  i,j=divmod(a['row']//W//2,N)
  for u,r in zip((i,j),map(F,a['shapes'])):WIT[u].append(r)
# Keep broadly useful gaps and small gaps responsible for observed failures.
# No ad hoc skipping: every selected open gap is disjoint from all certified
# last-K and early-root shape hulls. The support is independently audited.
entries=[];target=0;total=0;allowed=0;removed=[]
for i,(s,h,unions,wits)in enumerate(zip(states,H,full,WIT)):
 a,b=h;assert unions and all(a<=l<=u<=b for l,u in unions)
 oldcuts=[s[3]+(s[4]-s[3])*j//S for j in range(S+1)];C=set(oldcuts);gaps=[]
 for l,u in zip([a]+[u for l,u in unions],[l for l,u in unions]+[b]):
  if l>=u:continue
  targeted=any(l<r<u for r in wits)
  if u-l<(b-a)/128 and not targeted:continue
  # Strictly in the proved gap; actual endpoints remain in adjacent cells.
  x=l.numerator*Q//l.denominator+1;y=-(-u.numerator*Q//u.denominator)-1
  if x>=y:continue
  C|={x,y};gaps.append((x,y));total+=1;target+=targeted
 C=sorted(C);bits=''.join('0'if any(x<=l and h<=y for x,y in gaps)else'1'for l,h in zip(C,C[1:]));assert '1'in bits
 entries.append((C,bits));allowed+=bits.count('1')
 removed.append(dict(state=i,past_components=len(unions),selected_gaps=len(gaps),parts=len(bits),marked=bits.count('1'),excluded_witnesses=sum(any(F(x,Q)<r<F(y,Q)for x,y in gaps)for r in wits)))
with out.open('w')as f:
 print(N,file=f)
 for C,bits in entries:print(len(C),*C,bits,file=f)
print(json.dumps(dict(N=N,S_base=S,K=K,parts=sum(len(b)for _,b in entries),marked=allowed,selected_gaps=total,targeted_gaps=target,states=removed),indent=2))
