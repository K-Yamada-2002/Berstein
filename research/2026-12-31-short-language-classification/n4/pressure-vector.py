'''Exact interval DP for q-continuant pressure. Weights (d+r)^(-2s).
Every state and past mesh bin is bounded at every step; no floating certificate.
'''
from fractions import Fraction as F
from functools import lru_cache
from math import gcd
import sys,json,time
M=int(sys.argv[2]) if len(sys.argv)>2 else 96
B=int(sys.argv[3]) if len(sys.argv)>3 else 96
S=10**12
@lru_cache(None)
def trans(s):
 p=2*s;nn,dd=p.numerator,p.denominator
 def root(x):
  lo,hi=0,S+1; numerator=x.numerator**nn * S**dd;den=x.denominator**nn
  while hi-lo>1:
   m=(lo+hi)//2
   if m**dd*den<=numerator:lo=m
   else:hi=m
  assert lo**dd*den<=numerator<(lo+1)**dd*den
  return lo
 T=[]
 for i in range(M):
  row=[]
  for d in (1,2,3):
   l,h=1/(d+F(i+1,M)),1/(d+F(i,M)); wlo,whi=root(l),root(h)+1
   j0=max(0,(l*M).__ceil__()-1);j1=min(M-1,(h*M).__floor__())
   ix=tuple(range(j0,j1+1));assert ix and all(F(j,M)<=h and F(j+1,M)>=l for j in ix)
   row.append((wlo,whi,ix))
  T.append(row)
 return T

def check(v,s):
 A=set(v['edges']);K=len(next(iter(A)))-1;U=sorted({w[:-1]for w in A});I={w:i for i,w in enumerate(U)}
 E=[[(int(d)-1,I[(w+d)[1:]])for d in '123' if w+d in A]for w in U]
 T=trans(s);low=[[S]*M for w in U];high=[[S]*M for w in U]
 for step in range(B):
  L=[];H=[]
  for e in E:
   ll=[];hh=[]
   for i in range(M):
    a=b=0
    for d,j in e:
     x,y,k=T[i][d];a+=x*min(low[j][r]for r in k)//S;b+=(y*max(high[j][r]for r in k)+S-1)//S
    ll.append(a);hh.append(b)
   L.append(ll);H.append(hh)
  # Exact positive-vector test; normalization only proposes next vector.
  l=min(L[j][i]*S//low[j][i] for j in range(len(U))for i in range(M))
  h=max((H[j][i]*S+high[j][i]-1)//high[j][i]for j in range(len(U))for i in range(M))
  if (step+1)%4==0 and (l>S or h<S):break
  a=max(map(max,L));b=max(map(max,H));assert a and b
  low=[[max(1,v*S//a)for v in row]for row in L]
  high=[[max(1,v*S//b)for v in row]for row in H]
 return dict(s=str(s),steps=step+1,min_ratio=l,max_ratio=h,result=1 if l>S else -1 if h<S else 0)
X=json.load(open(sys.argv[1]));answers=[]
for v in X:
 a=[]
 # scan .01 increments and then refine .001 between reliable signs (or unknown bounds)
 lo,hi=F(1,2),F(4,5)
 for j in range(10):
  s=F(int((lo+hi)*500),1000)
  if not lo<s<hi:break
  r=check(v,s);a.append(r);print('pressure',v['mask'],r,flush=True)
  if r['result']>0:lo=s
  elif r['result']<0:hi=s
  else:
   # unknown leaves an interval; try both farther by .005 and stop this refinement
   for q in [s-F(5,1000),s+F(5,1000)]:
    if lo<q<hi:
     r=check(v,q);a.append(r);print('pressure',v['mask'],r,flush=True)
     if r['result']>0:lo=max(lo,q)
     elif r['result']<0:hi=min(hi,q)
   break
 answers.append(dict(mask=v['mask'],lower=str(lo),upper=str(hi),receipts=a))
json.dump(dict(mesh=M,max_steps=B,scale=S,answers=answers),open(sys.argv[1].replace('maximal-','pressure-vector-'),'w'),indent=2)
