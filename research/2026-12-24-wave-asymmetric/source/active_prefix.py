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
