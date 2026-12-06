"""Enumerate algebraic candidates at the exact old floor; positive witness only."""
from itertools import product
from math import gcd,isqrt
import sys
A,B='1221','1332'; height=(0,2,1); rules=['313','1213121']
S='123'
def canon(a,b,d):
 if d<0:a,b,d=-a,-b,-d
 g=gcd(a,b,d)
 return a//g,b//g,d//g
def sign(a,b):
 if not a:return (b>0)-(b<0)
 if not b:return (a>0)-(a<0)
 if (a>0)==(b>0): return 1 if a>0 else -1
 v=a*a-5*b*b
 return ((v>0)-(v<0)) * (1 if a>0 else -1)
def op(x,i):
 a,b,d=x
 return canon(d*(a+i*d),-d*b,(a+i*d)**2-5*b*b)
def diff(x,y):
 a,b,d=x;c,e,f=y
 return canon(a*f-c*d,b*f-e*d,d*f)
def comparison(x,r):
 a,b,d=x;return sign(a-r*d,b)
def follow(x,p):
 for t in p[::-1]:x=op(x,int(t))
 return x
def reverse(x):
 a,b,d=x
 return canon(d*a,-d*b,a*a-5*b*b)
def getdigit(u):
 t=reverse(u)
 for z in range(3,0,-1):
  if comparison(t,z)>=0:
   if comparison(t,z+1)>=0:return None
   return z,diff(t,(z,0,1))
 return None
def expand(x,pre,look=500):
 # Reject if the required exterior digits do not match.
 for d in pre:
  ans=getdigit(x)
  if ans is None or ans[0]!=int(d):return None
  x=ans[1]
 seen={};word=''
 st=pre
 for k in range(look):
  if x in seen:
   i=seen[x]
   q=word[i:]
   if not q or any(w in (st+q*max(4,7//len(q)+2)) for w in rules if w not in pre):return None
   # Only occurrences touching the variable continuation matter.
   r=pre+word+q*max(4,7//len(q)+2)
   if any(r.find(w,i)>=0 for w in rules for i in range(max(0,len(pre)-len(w)+1),len(pre))):return None
   return word[:i],q
  seen[x]=k
  z=getdigit(x)
  if z is None:return None
  d,x=z
  st+=str(d);word+=str(d)
  if any(st.endswith(w) for w in rules):return None
 return None
def mat(w):
 a,b,c,d=1,0,0,1
 for z in map(int,w):a,b,c,d=b,a+z*b,d,c+z*d
 return a,b,c,d
cut=int(sys.argv[1]) if len(sys.argv)>1 else 9
pool={}
for h in range(1,cut+1):
 for w in map(''.join,product(S,repeat=h)):
  if any(f in (w*max(4,7//len(w)+2)) for f in rules):continue
  a,b,c,d=mat(w);D=(a-d)**2+4*b*c
  if D%5:continue
  k=isqrt(D//5)
  if k*k*5!=D:continue
  x=canon(a-d,k,2*c)
  pool.setdefault(x,w)
print('eventual periods in Q(sqrt5)',len(pool),flush=True)
pmax=int(sys.argv[2]) if len(sys.argv)>2 else 7
seeds=[A]
base=diff(height,(3,0,1))
tested=0
for p in seeds:
 if len(p)<len(A)+pmax:
  seeds.extend(p+d for d in S if not any((p+d).endswith(f) for f in rules))
 for x,w in pool.items():
  # A finite repetition closed under all boundary checks.
  q=p+w*max(3,7//len(w)+2)
  if any(q.find(f,max(0,len(A)-len(f)+1))>=0 for f in rules):continue
  u=follow(x,p);v=diff(base,u)
  if comparison(v,0)<=0 or comparison(v,1)>=0:continue
  tested+=1
  e=expand(v,B)
  if e:
   print('exact sqrt20 centre',p,w,B+e[0],e[1],u,v,'tested',tested,flush=True)
   raise SystemExit
print('no witness within this search',tested,flush=True)
