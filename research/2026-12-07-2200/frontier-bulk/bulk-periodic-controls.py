"""Construct actual periodic L and M witnesses converging to each DFA maximum."""
from collections import deque
from fractions import Fraction as F
from itertools import cycle,islice
import json,runpy,sys
M=runpy.run_path('exact-bulk-dfa.py');mk=M['mk'];box=M['box'];dec=M['dec']
def follow(G,s,w):
 for d in w:
  s=G[s].get(d)
  if s is None:return
 return s
def start_for(G,s,left):
 # Find a directed path ending at s that spells the selected finite past.
 return next(u for u in sorted(G) if follow(G,u,left)==s)
def connect(G,a,b):
 Q=deque([(a,'')]);seen={a}
 while Q:
  u,w=Q.popleft()
  if u==b:return w
  for d,v in sorted(G[u].items()):
   if v not in seen:Q.append((v,w+d));seen.add(v)
 return None
def pure(p,k):
 a,b=p
 return (a+b*((k+len(b))//len(b)))[:k]
def enclosing(w,center):
 x=''.join(w[(center-i)%len(w)]for i in range(1,len(w)+1));y=''.join(w[(center+i)%len(w)]for i in range(1,len(w)+1))
 a,b=box(('',x));c,e=box(('',y));return int(w[center])+a+c,int(w[center])+b+e
def verify(branch):
 B=branch['bans'];g=mk(B);assert len(branch['critical'])==1;stream=branch['critical'][0]
 s,d,t=stream['edge']
 sx=min(g);strongly_connected=all(connect(g,sx,v) is not None and connect(g,v,sx) is not None for v in g)
 L,R=stream['left'],stream['right'];z=[]
 for k in (12,18,24,30,36):
  l,r=pure(L,k)[::-1],pure(R,k)
  u=start_for(g,s,l);v=follow(g,t,r);assert v is not None
  c=connect(g,v,u)
  if c is None: continue
  p=l+d+r+c;assert follow(g,u,p)==u
  w=p*(((max(map(len,B))+len(p)-1)//len(p))+2)
  assert all(q not in w for q in B)
  X=[enclosing(p,k)for k in range(len(p))]
  a,b=max(x[0]for x in X),max(x[1]for x in X)
  z.append(dict(half_length=k,word=p,loop_length=len(p),connector=c,lower=dec(a),upper=dec(b,True),
  strictly_below_certified_bulk_max=b<F(stream['lower']),difference_upper=dec(F(stream['upper'])-a,True)))
 return dict(bans=B,billive_states=len(g),strongly_connected=strongly_connected,certified_bulk=[branch['lower'],branch['upper']],critical_arms=[L,R],periodic_controls=z)
if __name__=='__main__':print(json.dumps(verify(json.load(open(sys.argv[1]))),indent=2))
