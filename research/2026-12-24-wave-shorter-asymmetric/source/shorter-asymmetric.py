"""Boundary case m=0 of the asymmetric formula, for low-threshold
connection candidates. Check alternate stem tails both directions."""
import json
from pathlib import Path
from fractions import Fraction as F
from math import isqrt
from scan import graph
from sft_envelope import reverse
from finite_type import step
from exact_cap import expression,outer,equal
from active_prefix import Automaton
B=json.load(open('hazel-cap.json'))['bans'];G=graph(B);H=reverse(G)
L='1123';R='121123';P='1323';core='211312112'
best0={L:('112213112','3132'),R:('12112213112','3132')}
V=[('2','3132'),('12131133','1323'),('1333','1323'),('132213112','3132')]
def D(w):return tuple(map(int,w))
def gmax(G,S,par):
 S=frozenset(S);seen={};word=[]
 while(S,par) not in seen:
  seen[S,par]=len(word)
  d=(min if par==0 else max)({d for v in S for d in G[v]});word.append(d);S=step(G,S,d);par^=1
 j=seen[S,par];return tuple(word[:j]),tuple(word[j:])
branches=[]
for v,u in (((2,1,1),(2,1,1,3)),((2,1),(2,1,3))):
 for graph0,state,s in ((H,v,L if v==(2,1,1)else R),(G,u,R if v==(2,1,1)else L)):
  q={state};w=D(s)
  for i,d in enumerate(w):
   opts=sorted({d for v0 in q for d in graph0[v0]},reverse=bool(i%2));assert opts[0]==d
   if i==len(w)-1:
    alt=opts[1];post=gmax(graph0,step(graph0,q,alt),(i+1)%2)
    p=(w[:-1]+(alt,)+post[0],post[1]);assert equal(p,tuple(map(D,best0[s])))
    branches.append(dict(origin=str(state),stem=s,next_best=alt,alternate=best0[s]))
   q=step(graph0,q,d)
# Both candidate m=0 words are globally legal in Hazel and have only the
# central occurrence of the old core.
for l,r in [(best0[L][0]+best0[L][1]*6,R+P*6),(L+P*6,best0[R][0]+best0[R][1]*6)]:
 z=l[::-1]+'3'+r;c=len(l)
 assert all(w not in z for w in B)
 assert [(i-c,z[i:i+9])for i in range(len(z)-8)if z[i:i+9]in(core,core[::-1])]==[(-3,core)]
def E(s,t):
 a,b,c=expression((D(s),D(t)));assert c==10;return a,b
l,r=E(L,P),E(R,P)
def C(s,m):
 if not m:a,b=E(*best0[s])
 else:
  k,e=divmod(m-1,4);d,t=V[e];a,b=E(s+P*k+d,t)
 x,y=r if s==L else l;return 3+a+x,b+y
def sign(a,b):
 if a*b>=0:return ((a+b)>0)-((a+b)<0)
 z=a*a-10*b*b;return ((a>0)-(a<0))if z>0 else((b>0)-(b<0))
def bounds(a,b):
 s=10**100;u=isqrt(10*s*s);l,h=F(u,s),F(u+1,s);return min(a+b*l,a+b*h),max(a+b*l,a+b*h)
def U(m,n):return (L+P*20)[:4+m][::-1]+'3'+(R+P*20)[:6+n]
def W(n):
 def once(k):
  z=(L+P*k)[::-1]+'3'+R+P*k
  return {z[i:i+n]for i in range(len(z)-n+1)}
 k=n//4+3;a=once(k);assert a==once(k+1);return sorted(a)
for t in map(F,['4.31168','4.31184']):
 ms=[]
 for s in (L,R):
  for m in range(10):
   a,b=C(s,m)
   if sign(a-t,b)>=0:break
  ms.append(m-1)
 m,n=ms;assert m>=0 and n>=0;u=U(m,n)
 a,b=C(L,m);c,d=C(R,n);x,y=(a,b)if sign(a-c,b-d)>0 else(c,d);lo,hi=bounds(x,y)
 A=Automaton(B+[u,u[::-1]]);al,ah=A.cap();assert ah<t and al<=hi and lo<=ah
 z=U(n,n);Q=Automaton(B+[z,z[::-1]])
 assert A.has(z)and not Q.has(u)and z in u
 assert all(A.has(w)for w in W(len(u)-1))
 assert sign(C(L,m+1)[0]-t,C(L,m+1)[1])>0 and sign(C(R,n+1)[0]-t,C(R,n+1)[1])>0
 print(json.dumps(dict(threshold=str(t),mL=m,mR=n,length=len(u),bans=sorted(B+[u,u[::-1]]),cap=[str(x),str(y),10],states=len(A.f),edges=sum(map(len,A.f.values())),dp_lower=str(al),dp_upper=str(ah),strict_witness=z,memory_windows=len(W(len(u)-1)),m0_alternates=branches)),flush=True)
