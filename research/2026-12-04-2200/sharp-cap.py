from fractions import Fraction as F
from functools import cache
import heapq,sys,json,math
from importlib import util
spec=util.spec_from_file_location('guard_hitting','guard-hitting.py')
M=util.module_from_spec(spec);spec.loader.exec_module(M)
B=M.normalize(tuple(sys.argv[1:])); assert B and set(B)=={w[::-1]for w in B}
maxlen=max(map(len,B)); A='123'; legal=lambda w:not any(b in w for b in B)
S,E,_=M.Bstats(B)
@cache
def greedy(w,maximum=True):
 q=S(w);seen={}
 while (q,len(w)%2) not in seen:
  seen[q,len(w)%2]=len(w)
  c,q=E[q][0 if maximum==(len(w)%2==0) else -1];w+=c
 k=seen[q,len(w)%2];return w[:k],w[k:]
def expand(a,b,n):
 if n<=len(a):return a[:n]
 return (a+b*((n-len(a)+len(b)-1)//len(b)))[:n]
@cache
def geom(w):
 Z=greedy(w);return M.box(expand(*Z,105)),Z
def inspect(p,q):
 X,Y=geom(p),geom(q)
 vals=tuple(3+a+b for a,b in zip(X[0],Y[0]))
 arms=X[1],Y[1]
 return vals,arms,legal(expand(*arms[0],maxlen)[::-1]+'3'+expand(*arms[1],maxlen))
def same(a,b):
 assert all(max(len(x[0]),len(y[0]))+len(x[1])+len(y[1])<=350 for x in a for y in b)
 return tuple(sorted(expand(*x,350)for x in a))==tuple(sorted(expand(*y,350)for y in b))
branches=[];leaves=0;prune=0;best=F(0);bestU=F(0);win=None
def add(p,q):
 global best,bestU,win,leaves,prune
 (a,b),arms,ok=inspect(p,q)
 if b<best:
  prune+=1;return
 if ok:
  leaves+=1
  if a>best:
   if win is not None and a<=bestU:assert same(arms,win)
   best,bestU,win=a,b,arms
  if b>=best:assert same(arms,win)
  return
 heapq.heappush(branches,(-b,p,q))
add('','')
visits=0
while branches:
 u,p,q=heapq.heappop(branches);visits+=1
 if -u<best:
  prune+=1;continue
 x,y=M.box(p),M.box(q)
 if len(q)>=maxlen-1 or len(p)<maxlen-1 and x[1]-x[0]>=y[1]-y[0]:
  for d,_ in E[S(p)]:
   if legal((p+d)[::-1]+'3'+q):add(p+d,q)
 else:
  for d,_ in E[S(q)]:
   if legal(p[::-1]+'3'+q+d):add(p,q+d)
 assert visits<1000000
assert best>F(4)
def mat(w):
 a,b,c,d=1,0,0,1
 for i in reversed(w):a,b,c,d=c,d,a+int(i)*c,b+int(i)*d
 return a,b,c,d
def fact_square(d):
 k=2;m=1
 while k*k<=d and k<=10**5:
  while d%(k*k)==0:d//=k*k;m*=k
  k+=1
 return m,d
def exact(a,b):
 A,B,C,D=mat(b);K=(D-A)**2+4*B*C
 mult,delta=fact_square(K)
 assert math.isqrt(delta)**2!=delta
 X,Y=F(A-D,2*C),F(mult,2*C)
 A,B,C,D=mat(a)
 p,q=A*X+B,A*Y
 v,w=C*X+D,C*Y
 den=v*v-w*w*delta
 return (p*v-q*w*delta)/den,(q*v-p*w)/den,delta
U=F(3);V={}
for a,b in win:
 t,x,d=exact(a,b);U+=t;V[d]=V.get(d,F(0))+x
digits=[str((t.numerator*10**40)//t.denominator)for t in (best,bestU)]
assert len(set(digits))==1
print(json.dumps(dict(bans=B,visited=visits,legal_greedy_terminals=leaves,pruned=prune,arms=win,
 bracket=[str(best),str(bestU)],digits=digits,quadratic=dict(rational=str(U),radicals={k:str(v)for k,v in V.items()})),indent=2))
