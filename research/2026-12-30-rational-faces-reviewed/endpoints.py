"""Independent exact greedy endpoints + conjugate sign classification.
Suffix-prefix automata, no imported owner code or state numbering."""
from fractions import Fraction as F
from collections import deque
from pathlib import Path
from itertools import product
import sys,json
class Quad:
 def __init__(self,a,b,D):self.a,self.b,self.D=F(a),F(b),D
 def add(self,t):
  if not isinstance(t,Quad):t=Quad(t,0,self.D)
  assert t.D==self.D;return Quad(self.a+t.a,self.b+t.b,self.D)
 def neg(self):return Quad(-self.a,-self.b,self.D)
 def sub(self,t):return self.add(t.neg() if isinstance(t,Quad) else -t)
 def mul(self,t):
  if not isinstance(t,Quad):t=Quad(t,0,self.D)
  assert t.D==self.D;return Quad(self.a*t.a+self.b*t.b*self.D,self.a*t.b+self.b*t.a,self.D)
 def inv(self):
  d=self.a*self.a-self.b*self.b*self.D
  return Quad(self.a/d,-self.b/d,self.D)
 def gt(self,t):
  a,b,D=self.sub(t).a,self.sub(t).b,self.D
  if b==0:return a>0
  if b<0:return a>0 and a*a>D*b*b
  return a>=0 or D*b*b>a*a
 def conj(self):return Quad(self.a,-self.b,self.D)
 def __repr__(self):return f'{self.a}+({self.b})sqrt({self.D})'
def mat(w):
 a,b,c,d=1,0,0,1
 for k in map(int,w):a,b,c,d=b,a+k*b,d,c+k*d
 return a,b,c,d
def apply(w,x):
 for c in reversed(w):x=x.add(int(c)).inv()
 return x
def build(bans):
 P={''}|{w[:i] for w in bans for i in range(1,len(w))}
 def step(s,c):
  t=s+c
  if any(t.endswith(w)for w in bans):return None
  return max((p for p in P if t.endswith(p)),key=len)
 r=''
 for _ in range(2*max(map(len,bans))):r=step(r,'2')
 G={};todo=[r]
 for s in todo:
  G[s]={d:t for d in '123' if (t:=step(s,d)) is not None}
  for t in G[s].values():
   if t not in todo:todo.append(t)
 # Remove dead-end contexts. All infinite future paths from root remain.
 live=set(G)
 while True:
  nxt={i for i in live if any(j in live for j in G[i].values())}
  if nxt==live:break
  live=nxt
 G={i:{d:j for d,j in G[i].items() if j in live} for i in live}
 assert r in G
 for s in G:
  seen={s};q=[s]
  for a in q:
   for b in G[a].values():
    if b not in seen:seen.add(b);q.append(b)
  assert r in seen
 return G,r
PER=('231113','1333')
EX={(0,''),(0,'1113'),(1,''),(1,'33')}
LOW={(0,'3'),(0,'113'),(0,'31113'),(1,'333')}
def height_root(period,D):
 a,b,c,d=mat(period)
 # exact fixed positive root. Known discriminant factors checked.
 disc=(a-d)**2+4*b*c
 k=__import__('math').isqrt(disc//D);assert k*k*D==disc and k>0
 h=Quad(F(a-d,2*c),F(k,2*c),D)
 assert apply(period,h).sub(h).a==0 and apply(period,h).sub(h).b==0
 return h
def follow(g,i,w):
 for d in w:
  if d not in g[i]:return None
  i=g[i][d]
 return i
def greedy_step(g,i,hi):
 d=min(g[i]) if hi else max(g[i]);return g[i][d],not hi,d
def check(bans):
 g,o=build(bans);anchors=[]
 for p in PER:
  found=set()
  for i in g:
   j,h=i,True;w=''
   for _ in p:
    j,h,d=greedy_step(g,j,h);w+=d
   if j==i and h and w==p:found.add(i)
  assert found
  anchors.append(found)
 maxpre=0;histo=[0,0]
 for i in g:
  for hi in [False,True]:
   s,h=i,hi;seen=set();length=0
   while not(h and any(s in j for j in anchors)):
    assert (s,h) not in seen
    seen.add((s,h));s,h,d=greedy_step(g,s,h);length+=1
   k=next(k for k,x in enumerate(anchors)if s in x);histo[k]+=1;maxpre=max(maxpre,length)
 wrong=set();far={};counts=[];vals={}
 for k,p in enumerate(PER):
  root=height_root(p,(26,2805)[k]);L=root.conj();target=set(anchors[k])
  while True:
   nexts=target|{i for i in g if follow(g,i,p) in target}
   if nexts==target:break
   target=nexts
  stack=[('',target)];short=long=0
  while stack:
   w,S=stack.pop()
   if len(w)<7:
    for d in '123':
     T={i for i in g if g[i].get(d) in S}
     if T:stack.append((d+w,T))
   if w.endswith(p):continue
   X=apply(w,L);x=apply(w,root)
   if len(w)==7:
     a,b,c,d=mat(w)
     assert not L.mul(c).add(d).gt(0) and X.gt(0)and not X.gt(1)
     long+=1;continue
   if o not in S:continue
   short+=1;key=(k,w);high=len(w)%2==0
   assert x.gt(F(1,4))and not x.gt(F(4,5))
   diff=x.sub(X)
   if high and diff.gt(0):wrong.add(key)
   else:assert diff.gt(0)!=high
   if X.gt(1)or not X.gt(-1):
    far[key]=(x,X);vals[key]=str(diff)
    if high and key not in EX and key!=(1,'12'):assert not X.sub(x).gt(3)
   else:assert not diff.gt(F(9,5))and not diff.neg().gt(F(9,5))
  counts.append([len(anchors[k]),len(target),short,long])
 assert wrong==EX and len(far)==20 and {key for key in far if len(key[1])%2}==LOW
 # exact endpoint-pair threshold and all far minima/exceptional maxima inequalities.
 for k,w in LOW:
  x,X=far[k,w];diff=x.sub(X)
  maxd=Quad(0,F(1,2),26) if k==0 else Quad(F(9,5),0,2805)
  assert not diff.gt(maxd)
 for k,w in EX:
  x,X=far[k,w];diff=x.sub(X)
  if k==0:assert diff.a==0 and diff.b==F(4,5)
  else:assert diff.a==0 and diff.b==F(1,13)
 x,X=far[1,'12'];diff=X.sub(x);assert diff.a==0 and diff.b==F(1,15)
 # B pure radical value sqrt(2805)/13 is smaller than A's 4sqrt(26)/5.
 assert F(2805,13**2)<F(16*26,25)
 # Sharp affine pair cancellations exactly.
 h=height_root(PER[0],26);v=apply('31113',h).sub(h.mul(F(5,8)));assert v.a==0 and v.b==0
 h=height_root(PER[1],2805);v=apply('12',h).add(h.mul(F(13,15)));assert v.a==F(7,5) and v.b==0
 return dict(states=len(g),greedy=histo,max_preperiod=maxpre,counts=counts,far={str(k):v for k,v in sorted(vals.items())})
if __name__=='__main__':
 cp=json.loads(Path(sys.argv[1]).read_text());nine='121321 123121 131 21322 21323 22312 2313 3132 32312'.split()
 out={n:check(b)for n,b in [('cp35',cp),('nine',nine)]}
 assert out['cp35']['far']==out['nine']['far']
 print(json.dumps(out,indent=2))
