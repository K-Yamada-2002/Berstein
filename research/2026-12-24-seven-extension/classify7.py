"""Complete reversal-symmetric six-local extension classification outside F4.
A high exact periodic witness forces at least one additional 6-word orbit ban.
Discovery DP uses only literal suffix contexts and outward integer bounds.
"""
import json,sys
from itertools import product
from fractions import Fraction as F
from collections import deque
from functools import lru_cache
from heapq import heappop, heappush
from pathlib import Path
ABC='123';U={'1313','3131'};S6=tuple(json.loads(Path('multi-3-6.json').read_text())['bans']);L=7
wds=lambda n:(''.join(w)for w in product(ABC,repeat=n))
legal=lambda w,b:not any(v in w for v in b)
m=sorted({min(w,w[::-1])for w in wds(L)if legal(w,U)and not legal(w,S6)});assert len(m)==57
mi={w:i for i,w in enumerate(m)}
states=[w for w in wds(L-1)if legal(w,U)];ix={w:i for i,w in enumerate(states)}
full=[]
for w in wds(L):
 if not legal(w,U):continue
 f=1<<mi[min(w,w[::-1])] if min(w,w[::-1])in mi else 0
 full.append((ix[w[:-1]],int(w[-1]),ix[w[1:]],f))
Q=10**20;cap=F(sys.argv[1]) if len(sys.argv)>1 else F('4.268763')
# DP graph of actual recurrent paths, keeping only vertices having infinite
# backward and forward continuation, not assuming materialized syntax equals language.
def build(mask):
 E=[(i,d,j)for i,d,j,b in full if not b&mask];V=set(range(len(states)))
 while True:
  a={i for i,d,j in E if i in V and j in V};b={j for i,d,j in E if i in V and j in V};T=a&b
  if T==V:break
  V=T
 G={i:[]for i in V};R={i:[]for i in V}
 for i,d,j in E:
  if i in V and j in V:G[i].append((d,j));R[j].append((d,i))
 return G,R

def tails(G,num):
 # lower/upper bound of min/max over legal continuation, fixed integer endpoints
 x={v:(0,Q,0,Q)for v in G}
 for k in range(num):
  y={}
  for i,es in G.items():
   v=[(Q*Q//(d*Q+x[j][3]),-(-Q*Q//(d*Q+x[j][2])),Q*Q//(d*Q+x[j][1]),-(-Q*Q//(d*Q+x[j][0])))for d,j in es]
   y[i]=min(z[0]for z in v),min(z[1]for z in v),max(z[2]for z in v),max(z[3]for z in v)
  x=y
 return x

def ext(G,i):
 S=frozenset([i]);par=0;hist={};w=[]
 while (S,par)not in hist:
  hist[S,par]=len(w);choices=[d for s in S for d,j in G[s]]
  d=min(choices)if par==0 else max(choices);w.append(str(d));S=frozenset(j for s in S for a,j in G[s]if a==d);par^=1
 k=hist[S,par];return ''.join(w[:k]),''.join(w[k:])
def cfbox(w):
 lo=F(0);hi=F(1)
 for x in w[::-1]:lo,hi=1/(int(x)+hi),1/(int(x)+lo)
 return lo,hi

def periodic_lower(tape):
 vals=[cfbox((s+p*88)[:88])[0]for s,p in tape];return 3+sum(vals)

def proof_witness(mask,G,R,i,j):
 s,p=ext(R,i);u,q=ext(G,j)
 seq=(s+p*(L+1))[::-1]+'3'+u+q*(L+1)
 B=U|{v for k,w in enumerate(m)if mask>>k&1 for v in(w,w[::-1])};assert legal(seq,B)
 orbits={min(seq[k:k+L],seq[k:k+L][::-1])for k in range(len(seq)-L+1)}
 hit=[j for j,w in enumerate(m)if w in orbits];assert hit and not any(mask>>j&1 for j in hit)
 tape=[[s,p],[u,q]];a=periodic_lower(tape);assert a>cap
 return tape,hit,a

def solve(mask):
 G,R=build(mask);n=24
 while True:
  left,right=tails(R,n),tails(G,n)
  E=[(3*Q+left[i][2]+right[j][2],3*Q+left[i][3]+right[j][3],i,j)for i,es in G.items()for d,j in es if d==3]
  high=max(h for l,h,i,j in E);low=max(l for l,h,i,j in E)
  if F(high,Q)<cap:return dict(safe=True,upper=str(F(high,Q)),states=len(G),edges=sum(map(len,G.values())),depth=n)
  if F(low,Q)>cap:
   # Prefer witnesses which use the fewest new orbits; this shrinks the branching factor.
   candidates=[]
   for l,h,i,j in E:
    if F(l,Q)<=cap:continue
    tape,hit,a=proof_witness(mask,G,R,i,j);candidates.append((len(hit),-a,hit,tape))
   _,a,hit,tape=min(candidates)
   return dict(safe=False,witness=tape,hit=hit,lower=str(-a),states=len(G),depth=n)
  n*=2;assert n<=96,(mask,low,high)

def cylinder(w):
 lo,hi=F(1,4),F(4,5)
 for x in w[::-1]:lo,hi=1/(int(x)+hi),1/(int(x)+lo)
 return lo,hi
mandatory=[]
for k,w in enumerate(m):
 lo,i=max((3+cylinder(w[:i][::-1])[0]+cylinder(w[i+1:])[0],i)for i,c in enumerate(w)if c=='3')
 if lo>cap:mandatory.append(dict(index=k,word=w,center=i,lower=str(lo)))
mandatory_mask=sum(1<<x['index']for x in mandatory)
print('mandatory',mandatory_mask,[x['word']for x in mandatory],flush=True)
seen=set();valid=[];cert=[];pending=[mandatory_mask]
while pending:
 mask=heappop(pending)
 if mask in seen or any(mask&k==k for k in valid):continue
 seen.add(mask)
 result=solve(mask);cert.append(dict(mask=mask,**result))
 if result['safe']:
  valid=[k for k in valid if k&mask!=mask];valid.append(mask)
  print('safe',mask,'bans',mask.bit_count(), 'upper',float(F(result['upper'])),'nodes',len(seen),flush=True)
 else:
  for j in result['hit']:heappush(pending,mask|1<<j)
 if len(seen)%100==0:print('nodes',len(seen),'queue',len(pending),'safe',len(valid),flush=True)
print('done',len(seen),len(valid),sorted(valid),flush=True)
Path('classify7-'+str(sys.argv[1])+'.json').write_text(json.dumps(dict(cap=str(cap),length=L,orbits=m,universal=sorted(U),base=S6,mandatory=mandatory,mandatory_mask=mandatory_mask,minimal_masks=sorted(valid),certificate=cert),indent=2))
