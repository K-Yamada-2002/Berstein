"""Independent exact sharp Perron maxima of the compact/union languages."""
from fractions import Fraction as F
from pathlib import Path
from math import isqrt
from functools import lru_cache
import json,sys
from audit_literal import graph
Q=1<<88
def matrix(w):
 a,b,c,d=1,0,0,1
 for n in map(int,w):a,b,c,d=b,a+n*b,d,c+n*d
 return a,b,c,d
def sqfree(n):
 a=1;s=1;k=2
 while k*k<=n:
  k0=0
  while n%k==0:n//=k;k0+=1
  a*=k**(k0//2)
  if k0%2:s*=k
  k+=1
 if n>1:s*=n
 return a,s
def tail_alg(pre,per):
 a,b,c,d=matrix(per);disc=(d-a)**2+4*b*c;z,s=sqfree(disc);assert s>1
 x,y=F(a-d,2*c),F(z,2*c)
 a,b,c,d=matrix(pre)
 n0,n1=a*x+b,a*y;m0,m1=c*x+d,c*y;den=m0*m0-s*m1*m1;assert den
 return F(n0*m0-s*n1*m1,den),F(n1*m0-n0*m1,den),s
def add_alg(u,v):
 c=3+u[0]+v[0];z={}
 for x,y,s in (u,v):z[s]=z.get(s,F(0))+y
 return c,tuple(sorted((s,x)for s,x in z.items()if x))
def abracket(form,digits=100):
 c,terms=form;t=10**digits;l=h=c
 for s,a in terms:
  z=isqrt(s*t*t);p,q=F(z,t),F(z+1,t)
  a0,b0=sorted((a*p,a*q));l+=a0;h+=b0
 return l,h
def run(path):
 j=json.load(open(path));B=j.get('bans')or j['compact_bans'];assert set(B)=={w[::-1]for w in B}
 W,E,G=graph(B);idx={w:i for i,w in enumerate(W)}
 lo=Q//4;hi=(4*Q+4)//5;f=[(lo,hi)]*len(W);p=f.copy()
 def advance(v,adj):
  return [(min(Q*Q//(d*Q+v[j][1])for d,j in row),max(-(-Q*Q//(d*Q+v[j][0]))for d,j in row))for row in adj]
 for _ in range(80):f=advance(f,E);p=advance(p,G)
 cand=[]
 for i,row in enumerate(E):
  for d,j in row:
   if d==3:cand.append((3*Q+p[i][1]+f[j][1],i,j))
 cand.sort(reverse=True)
 def greed(i,par):
  w=[];seen={}
  while (i,par)not in seen:
   seen[i,par]=len(w)
   d,j=(min if par==0 else max)(E[i])
   w.append(str(d));i=j;par^=1
  n=seen[i,par];return ''.join(w[:n]),''.join(w[n:])
 def edge(i,j):
  rev=W[i][::-1];s=idx[rev]
  p0,v0=greed(s,len(rev)%2);l=(rev+p0,v0)
  r=greed(j,0)
  L=max(map(len,B));w=(l[0]+l[1]*(L+2))[::-1]+'3'+r[0]+r[1]*(L+2)
  assert all(b not in w for b in B)
  alg=add_alg(tail_alg(*l),tail_alg(*r));return alg,l,r
 best,l,r=edge(*cand[0][1:]);bl,bh=abracket(best)
 strict=0;ties=[]
 for U,i,j in cand:
  if F(U,Q)<bl:strict+=1;continue
  a,l,r=edge(i,j);lo,hi=abracket(a)
  # Candidate realized, every remaining edge compared with exact radical forms.
  if a==best:ties.append({'left':l,'right':r,'edge':[W[i],W[j]]})
  elif hi<bl:strict+=1
  elif lo>bh:
   raise AssertionError(('upper max edge not actual maximum',path,a,best))
  else:raise AssertionError(('unseparated radicals',a,best))
 assert strict+len(ties)==len(cand) and ties
 def string(a):c,ts=a;return {'rational':str(c),'radicals':[[s,str(v)]for s,v in ts]}
 print(json.dumps({'source':path,'sharp':string(best),'bracket':[str(bl),str(bh)],'float':float(bl),'center3_edges':len(cand),'strict':strict,'maximizers':ties}),flush=True)
if __name__=='__main__':
 for f in sys.argv[1:]:run(f)
