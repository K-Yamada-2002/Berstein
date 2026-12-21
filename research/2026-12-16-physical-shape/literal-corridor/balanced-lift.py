"""Compare bounded-ratio moves allowing identity on one side to both-sided moves."""
from literal_descent import *
from fractions import Fraction as Q
from pathlib import Path
from time import monotonic
import sys
P=Q(509,500)**155

@lru_cache(120000)
def balanced(l,r):
 def den(w):
  A=make(w,64);_,_,c,d=A.mat
  x,y=tail(A.state,len(w)%2==0,64)
  return c*x+d*S,c*y+d*S
 a,b=den(l);c,d=den(r)
 return Q(a,d)**2>=1/P and Q(b,c)**2<=P

def trial(w,z,A,B,n,mode,lim):
 steps=0
 @lru_cache(30000)
 def seek(l,r,a,b,n):
  nonlocal steps
  steps+=1
  if steps>lim:raise OverflowError('bounded search')
  out=[]
  X=menu(l,r,4,1,a,b,mode)
  X=sorted(X,key=lambda v:min(v[1],b)-max(v[0],a),reverse=True)
  miss=[(a,b)]
  for p,q,u,v in X:
   if not balanced(u,v):continue
   for c,d in miss:
    lo,hi=max(c,p),min(d,q)
    if lo>=hi:continue
    if n==1:out.append([lo,hi,u,v,[]]);continue
    Y=seek(u,v,lo,hi,n-1)
    for e,f,Z in merge(Y):
     out.append([e,f,u,v,Z])
   miss=union([(p,q) for p,q,*_ in out],a,b)
   if not miss:break
  return out
 try:r=seek(w,z,A,B,n)
 except OverflowError:r=[]
 seek.cache_clear()
 return r,steps
def merge(T):
 cur=None
 for t in sorted(T):
  a,b,*_=t
  if cur is None or a>cur[1]:
   if cur:yield cur
   cur=[a,b,[t]]
  else:cur[1]=max(cur[1],b);cur[2].append(t)
 if cur:yield cur
def main():
 X=json.loads(Path(sys.argv[1]).read_text())
 bad=[]
 for j,(w,z,a,b,P) in enumerate(X):
  path=P+[[w,z]]
  exits=[i for i,(l,r) in enumerate(path) if not balanced(l,r)]
  if exits:
   k=exits[0]
   assert k>0
   bad.append((b-a,j,k,a,b,*path[k-1]))
 n=int(sys.argv[2]);mode=sys.argv[3]; results=[]
 t=monotonic()
 for width,j,k,a,b,w,z in sorted(bad,reverse=True)[:n]:
  out,steps=trial(w,z,a,b,10-k,mode,7000)
  missed=union([(p,q) for p,q,*_ in out],a,b)
  results.append((j,k,w,z,a,b,out))
  print(j,k,'ok',not missed,'calls',steps,'elapsed',round(monotonic()-t,3),flush=True)
 Path(sys.argv[4]).write_text(json.dumps(dict(mode=mode,tests=results),separators=(',',':'))+'\n')
if __name__=='__main__':main()
