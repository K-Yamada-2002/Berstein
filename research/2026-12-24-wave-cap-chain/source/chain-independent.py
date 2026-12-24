"""Independent active-prefix-set automaton and exact interval DP, sufficient
for the long contextual chain (literal context graphs scale exponentially).

The state contains *every* proper prefix of a forbidden word matching a
suffix of the read past, including empty. Appending one digit updates all
matched prefixes and rejects if any full forbidden word is completed. No
greedy continued-fraction extrema, no primary Language code. Trim all
vertices with no infinite past/future, then compute outward min/max over
each direction with integer division on 2^160 (96 updates).
"""
from pathlib import Path
from collections import deque
from fractions import Fraction as F
import json
Q=1<<160;cut=F('4.3118997824499431300111733');depth=96
class Automaton:
 def __init__(self,bans):
  bans=set(bans);prefixes={''}|{w[:k]for w in bans for k in range(1,len(w))}
  start=frozenset({''});todo=deque([start]);idx={start:0};f=[]
  while todo:
   S=todo.popleft();assert idx[S]==len(f)
   E=[]
   for d in '123':
    ext={p+d for p in S}
    if ext&bans:continue
    T=frozenset({''}|(ext&prefixes))
    if T not in idx:idx[T]=len(idx);todo.append(T)
    E.append((int(d),idx[T]))
   f.append(E)
  live=set(range(len(f)))
  while True:
   inc=set();out=set()
   for i in live:
    for d,j in f[i]:
     if j in live:inc.add(j);out.add(i)
   next=inc&out
   if next==live:break
   live=next
  self.f={i:[(d,j)for d,j in f[i]if j in live]for i in sorted(live)};self.r={i:[]for i in self.f}
  for i,E in self.f.items():
   for d,j in E:self.r[j].append((d,i))
  assert all(self.f[i]and self.r[i]for i in self.f)
 def has(self,w):
  S=set(self.f)
  for d in map(int,w):
   S={j for i in S for a,j in self.f[i]if a==d}
   if not S:return False
  return True
 def cap(self):
  def iterate(G):
   x={i:(0,Q,0,Q) for i in G}
   for _ in range(depth):
    y={}
    for i,E in G.items():
     z=[]
     for d,j in E:
      a,b,c,h=x[j];v=d*Q
      z.append((Q*Q//(v+h),-(-Q*Q//(v+c)),Q*Q//(v+b),-(-Q*Q//(v+a))))
     y[i]=(min(z[0]for z in z),min(z[1]for z in z),max(z[2]for z in z),max(z[3]for z in z))
    x=y
   return x
  L,R=iterate(self.r),iterate(self.f)
  return F(max(d*Q+L[i][2]+R[j][2]for i,E in self.f.items()for d,j in E),Q),F(max(d*Q+L[i][3]+R[j][3]for i,E in self.f.items()for d,j in E),Q)
def canon(w):return min(w,w[::-1])
def align(b):return sorted(w for w in b if not any(v!=w and v in w for v in b))
def bans_for(B,C,mask):return align(B|{z for i,w in enumerate(C)if not mask>>i&1 for z in(w,w[::-1])})
def read(name):return list(map(json.loads,Path(name).read_text().splitlines()))
X=next(r for r in read('scan.jsonl')if r['type']=='max' and r['u']=='211213112')['bans']
Y=next(r for r in read('deeper.jsonl')if r['type']=='max')['bans']
hazel=set(X)-{w for w in X if len(w)==11};assert len(hazel)==11 and hazel==set(Y)-{w for w in Y if len(w)==13}
H=Automaton(hazel)
# Old Hazel extremal witness independently evaluated via finite CF interval.
A='1123'+'1323'*25;B='12112'+'3132'*25
def cf(w):
 a,b=F(0),F(1)
 for d in reversed(w):a,b=1/(int(d)+b),1/(int(d)+a)
 return a,b
assert 3+cf(A)[0]+cf(B)[0]>cut
def blocks(n):
 def once(k):
  z=('1123'+'1323'*k)[::-1]+'3'+'12112'+'3132'*k
  return {z[i:i+n]for i in range(len(z)-n+1)}
 k=n//4+3;a=once(k);assert a==once(k+1);return sorted(a)
# Include both earlier X and Y maxima in the chain; independent replay of
# all singleton contexts and maxima follows, even when previous primary
# exhaustive enumeration evaluated 256 masks.
for rec,base in ((next(r for r in read('scan.jsonl')if r['type']=='max'and r['u']=='211213112'),set(read('scan.jsonl')[0]['base'])),(next(r for r in read('deeper.jsonl')if r['type']=='max'),set(X))):
 u=rec['u'];assert base-{u,u[::-1]}==hazel
 C=sorted({canon(a+w+b)for w in (u,u[::-1])for a in '123'for b in '123'if H.has(a+w+b)})
 assert len(C)==9
 for i,w in enumerate(C):
  g=Automaton(bans_for(hazel,C,1<<i));lo,hi=g.cap()
  assert (hi<cut if rec['mask']>>i&1 else lo>cut)
 G=Automaton(rec['bans']);lo,hi=G.cap();assert hi<cut
 assert all(G.has(w)==bool(rec['mask']>>i&1)for i,w in enumerate(C))
 assert all(G.has(w) for w in blocks(len(u)+1))
 print(json.dumps(dict(length=len(u)+2,mask=rec['mask'],states=len(G.f),edges=sum(map(len,G.f.values())),lower=str(lo),upper=str(hi),cutoff_minus_upper=str(cut-hi),memory_window_count=len(blocks(len(u)+1)),memory_obstruction=True)),flush=True)
rows=read('chain.jsonl');by={}
for r in rows:
 if r['type']=='start':by[r['length']]=[r,[],None]
 elif r['type']=='singleton':by[r['length']][1].append(r)
 elif r['type']=='max-candidate':by[r['length']][2]=r
prior=Y
for length,(start,single,rec) in sorted(by.items()):
 assert rec is not None;u=start['u'];U={u,u[::-1]};assert set(prior)-U==hazel
 C=sorted({canon(a+w+b)for w in U for a in '123'for b in '123'if H.has(a+w+b)})
 assert C==start['contexts'] and len(single)==len(C)
 for r in single:
  i=r['index'];assert r['ctx']==C[i] and r['bans']==bans_for(hazel,C,1<<i)
  g=Automaton(r['bans']);lo,hi=g.cap()
  assert (hi<cut if r['safe'] else lo>cut),(length,i,str(lo),str(hi))
  assert g.has(C[i])
  assert r['safe']==bool(rec['mask']>>i&1)
 b=rec['bans'];assert b==bans_for(hazel,C,rec['mask']);assert all(any(z in w for z in prior)for w in b)
 G=Automaton(b);lo,hi=G.cap();assert hi<cut and rec['safe']
 assert all(G.has(w)==bool(rec['mask']>>i&1)for i,w in enumerate(C))
 assert G.has(u) and all(H.has(w)for w in set(b)-hazel)
 # Independent proof of length obstruction, no extrapolation from 11/13.
 W=blocks(length-1);missing=[w for w in W if not G.has(w)]
 assert not missing,(length,missing)
 # Cap equality between separate interval computations up to overlap.
 exact=rec['exact'];assert F(exact['lower'])<=hi and lo<=F(exact['upper'])
 print(json.dumps(dict(length=length,mask=rec['mask'],ncontexts=len(C),safe_masks=2**rec['mask'].bit_count(),states=len(G.f),edges=sum(map(len,G.f.values())),lower=str(lo),upper=str(hi),cutoff_minus_upper=str(cut-hi),memory_window_count=len(W),memory_obstruction=True,bans=b)),flush=True)
 prior=b
