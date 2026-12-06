"""Find additional concrete word pairs near a finite chart-point obstruction."""
from itertools import product
from fractions import Fraction as F
from math import floor
from functools import cache
from pathlib import Path
from bisect import bisect_left,bisect_right
from collections import defaultdict
import subprocess,sys,json
g0=sys.argv[3]
prefix,mask,g,k,a,ls,rs,r,z,depth=sys.argv[1:]
g,k,atom,ls,rs,r,z,depth=map(int,(g,k,a,ls,rs,r,z,depth));D=2**48
sys.path.insert(0,str(Path(__file__).resolve().parent.parent))
from lookup import read,cfmat
m,L,H,T,G,Q=read(prefix); n=len(Q);B=H-L+1
M=Path(mask).read_bytes();assert len(M)==n*n*B*len(T)
rho=r/D;target=z/D
W=m['ext'];Z=m['forbidden'];E=m.get('additional_bans',[])
P={w[:j] for w in Z for j in range(len(w))}; S={w[:j] for w in E for j in range(len(w))}|{''}
K={tuple(x):i for i,x in enumerate(m['geometry'])}
def ctx(w,S):return max((x for x in S if w.endswith(x)),key=len)
def allowed(w,B):return not any(b in w for b in B)
local=defaultdict(set)
todo=[('','',0,''),('','',1,'')];seen=set(todo)
for x,y,p,s in todo:
 local[x,p,s].add(y)
 for d in '123':
  if not allowed(x+d,Z) or not allowed(y+d,E):continue
  a=(ctx(x+d,P),ctx(y+d,S),p^1,(s+d)[-2:])
  if a not in seen:seen.add(a);todo.append(a)
def mean(x):return sum(map(float,x))/2
def side(s,j):
 x,p,y=m['geometry'][s]; shape,A,C=Q[s];r=float((shape[0],sum(shape)/2,shape[1])[j]);anchor=mean(A)
 def eval(t):return ((-1 if p else 1)*(t-anchor)*(1+r*anchor)/(1+r*t))
 def f(w,t):
  a,b,c,d=cfmat(w);return (a*t+b)/(c*t+d)
 options=[]
 for d in range(depth+1):
  for q in map(''.join,product('123',repeat=d)):
   if not allowed(x+q,Z) or not all(allowed(v+q,E)for v in local[x,p,y]):continue
   t=K[ctx(x+q,P),(p+len(q))%2,(y+q)[-2:]]
   _,X,Y=Q[t];lo,hi=f(q,mean(X)),f(q,mean(Y))
   u,v=eval(lo),eval(hi);assert u<=v+1e-13
   a,b,c,d=cfmat(q)
   fct=((1+r*anchor)/(d+r*b+(c+r*a)*mean(X)))**2
   options.append((q,t,u,v,fct))
 return eval(mean(C)),options
xl,A=side(g//n,ls);yl,Bs=side(g%n,rs);v0=(xl+rho*yl)*target
ranks=[]
powers=[mean(x)for x in G]
def actual_pairs():
 s=Path(prefix+'.dat').read_text().splitlines()
 _,_,_,_,_,t,p,_=s[0].split();t,p=int(t),int(p)
 return {(W[int(x)],W[int(y)])for x,y,_ in (r.split()for r in s[1+t:1+t+p])}
known=actual_pairs()
S=defaultdict(list)
for row in Bs:S[len(row[0])].append(row)
S=[(q:=sorted(rows,key=lambda x:x[2]),[r[2]for r in q],[r[3]for r in q])for rows in S.values()]
assert all(v==sorted(v)for _,_,v in S)
for u,i,a,b,c in A:
 lows,ups=(v0-b)/rho,(v0-a)/rho
 candidates=[x for rows,left,right in S for x in rows[bisect_right(right,lows):bisect_left(left,ups)]]
 for v,j,d,e,f in candidates:
  if (u,v) in known or not(u or v):continue
  h=a+rho*d;w=b+rho*e
  if not h<v0<w:continue
  theta=(v0-h)/(w-h);rb=rho*f/c
  kc=bisect_right(powers,rb)-1
  if kc<0 or kc>=len(G)-1:continue
  t=int(theta*len(T));at=((i*n+j)*(H-L+1)+kc)*len(T)+t
  if M[at]:
   ranks.append((len(u)+len(v),-min(theta*len(T)-t,t+1-theta*len(T)),u,v,kc+L,t,rb,theta))
ranks.sort()
print(json.dumps(dict(root=[g,k,atom,ls,rs],ratio=r,target=z,active=len(ranks),suggestions=ranks[:36])))
