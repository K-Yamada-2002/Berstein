"""Exact rational enclosures of the true bulk maximum for forbidden words.

Each outgoing 3 edge of a bi-live suffix automaton fixes the state at the
middle of the word. Independent past/future optima are greedy in the
alternating continued-fraction order. Reverse determinization need only track
one subset at a time. Certificates list *all* centered possibilities.
"""
from fractions import Fraction as F
from math import gcd,isqrt
from functools import reduce
import json,sys
A='123'
def mk(b,live=True):
 P={w[:k] for w in b for k in range(len(w)) if not any(z in w[:k] for z in b)}
 def tail(w):return max((v for v in P if w.endswith(v)),key=len)
 g={p:{d:tail(p+d) for d in A if not any(w in p+d for w in b)} for p in P}
 if not live:return g
 while True:
    i={v for e in g.values() for v in e.values()}
    Q={v for v in g if g[v] and v in i}
    if set(g)==Q:break
    g={v:{d:u for d,u in g[v].items() if u in Q} for v in Q}
 return g
def ray(G,s,want_high=True):
 p=0;seen={};w=[]
 while (s,p) not in seen:
  seen[(s,p)]=len(w)
  opts=G(s)
  d=min(opts) if (p==0)==want_high else max(opts)
  s=opts[d];w.append(d);p^=1
 k=seen[(s,p)];return ''.join(w[:k]),''.join(w[k:])
def box(r,d=70):
 p,c=r;assert c;w=(p+c*((d+len(c))//len(c)))[:d]
 l,u=F(1,4),F(4,5)
 for x in map(int,reversed(w)):l,u=1/(x+u),1/(x+l)
 return l,u
def dec(x,up=False,d=30):
 t=(x.numerator*10**d+(x.denominator-1 if up else 0))//x.denominator
 return f'{t//10**d}.{t%10**d:0{d}d}'
def maxheight(bs,at='3'):
 G=mk(bs)
 def past(S):
  return {d:frozenset(p for p,e in G.items() if e.get(d)in S) for d in A if any(e.get(d)in S for e in G.values())}
 rows=[]
 for s in sorted(G,key=lambda w:(len(w),w)):
  for d in at:
   if d not in G[s]:continue
   t=G[s][d]
   l,r=ray(past,frozenset({s})),ray(G.get,t)
   a,b=box(l);c,e=box(r);z=int(d)
   rows.append(dict(edge=[s,d,t],left=l,right=r,lower=str(z+a+c),upper=str(z+b+e)))
 if not rows:return dict(states=len(G),bans=bs,empty=True)
 lo=max(F(r['lower']) for r in rows);hi=max(F(r['upper']) for r in rows)
 critical=[r for r in rows if F(r['upper'])>=lo]
 return dict(states=len(G),bans=bs,center_digits=at,lower=dec(lo),upper=dec(hi,True),critical=critical,rows=rows)
if __name__=='__main__':
 print(json.dumps(maxheight(sys.argv[1].split(','),sys.argv[2] if len(sys.argv)>2 else '3'),indent=2))
