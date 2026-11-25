"""Exact outward bounds on the rooted q gap for a necessary tail grammar."""
from fractions import Fraction as F
from functools import cache
from itertools import product
from pathlib import Path
import json,sys
J=(F('0.2637'),F('0.7914'));q=F('4.1');Q=10**24
A,B='1212312123122','2123313312121';D='123'
R=json.load(open(sys.argv[1]))
def compile_rules(R):
 global P, E
 P=sorted({''}|{w[:i] for w in R for i in range(len(w))},key=lambda w:(-len(w),w))
 ctx.cache_clear();choice.cache_clear();extrema.cache_clear()
 E={s:{d:ctx(s+d) for d in D if ok(s+d)} for s in P}
 H=set(E)
 while True:
  N={s for s in H if set(E[s].values())&H}
  if N==H:break
  H=N
 E={s:{d:t for d,t in E[s].items() if t in H} for s in H}
@cache
def ctx(w):return next(s for s in P if w.endswith(s))
def ok(w):return not any(s in w for s in R)
@cache
def mat(w):
 a,b,c,d=1,0,0,1
 for x in reversed(w):a,b,c,d=c,d,a+int(x)*c,b+int(x)*d
 return a,b,c,d
@cache
def box(w):
 a,b,c,d=mat(w)
 return tuple(sorted((a*t+b)/(c*t+d) for t in J))
@cache
def choice(k,s):
 seen={};w=''
 while (k,s) not in seen:
  seen[k,s]=len(w)
  d=(max if k else min)(E[s]);w+=d;s=E[s][d];k=not k
 p=seen[k,s]
 return w[:p],w[p:]
@cache
def extrema(w):
 out=[]
 for d in [0,1]:
  k=(len(w)%2)==d
  p,s=choice(k,ctx(w))
  ex=w+p+(s*100)[:96]
  out.append((box(ex),w+p,s))
 assert out[0][0][1]<out[1][0][0]
 return out
def combined(L,R,k):
 a,b=L[k][0],R[k][0]
 return 3+a[0]+b[0],3+a[1]+b[1]
assert ok(A[::-1]+'3'+B), 'bad fixed core'
def endpoints():
 T=[(A,B)];low=[];high=[];v=0
 while T:
  a,b=T.pop();L,R0=extrema(a),extrema(b)
  bottom=combined(L,R0,0);top=combined(L,R0,1)
  v+=1
  if top[1]<q:
   low.append((top,L[1][1:],R0[1][1:]));continue
  if q<bottom[0]:
   high.append((bottom,L[0][1:],R0[0][1:]));continue
  if len(a)+len(b)>75 or v>200000:raise ValueError('exhausted; no gap rigor')
  x=L[1][0][1]-L[0][0][0];y=R0[1][0][1]-R0[0][0][0]
  if x>=y:T.extend((a+z,b) for z in E[ctx(a)])
  else:T.extend((a,b+z) for z in E[ctx(b)])
 assert low and high
 lo=max(low,key=lambda a:a[0][1]);hi=min(high,key=lambda a:a[0][0])
 assert all(a==lo or a[0][1]<lo[0][0] for a in low)
 assert all(a==hi or hi[0][1]<a[0][0] for a in high)
 return v,lo,hi
def fmt(a):return [a[0].numerator*Q//a[0].denominator,-(-a[1].numerator*Q//a[1].denominator)]
def check(a,b):
 for rad in [3,4,5,6,7,8,9,10,12,13]:
  a0,a1=a;b0,b1=b
  L=a0+(a1*100)[:2*rad+len(a1)+1]
  R=b0+(b1*100)[:2*rad+len(b1)+1]
  word=L[::-1]+'3'+R;center=len(L)
  X=max((3+box(word[k-rad:k][::-1])[1]+box(word[k+1:k+rad+1])[1],k-center,word[k-rad:k+rad+1])
        for k in range(rad,len(word)-rad) if word[k]=='3' and k!=center)
  Y=max((3+box(word[k-rad:k][::-1])[0]+box(word[k+1:k+rad+1])[0],k-center,word[k-rad:k+rad+1])
        for k in range(rad,len(word)-rad) if word[k]=='3' and k!=center)
  if X[0]<q-F('1e-9'):return ['safe',float(X[0]),X[1],X[2]]
  if Y[0]>q+F('1e-9'):return ['unsafe',float(Y[0]),Y[1],Y[2]]
 return ['unresolved',float(X[0]),float(Y[0])]
if __name__=='__main__':
 W=[]
 for i in range(40):
  compile_rules(R)
  assert ok(A[::-1]+'3'+B)
  v,lo,hi=endpoints()
  print(i,'prefix pairs visited',v,'extrema',fmt(lo[0]),fmt(hi[0]),flush=True)
  side=[check(*p[1:]) for p in [lo,hi]]
  print(side,flush=True)
  if all(x[0]=='safe' for x in side):
   assert q-F('1e-9')<lo[0][0]<hi[0][1]<q+F('1e-9')
   r=dict(bans=W,left_endpoint=lo[1:],right_endpoint=hi[1:],
      left_dyad=fmt(lo[0]),right_dyad=fmt(hi[0]))
   Path('alternate-gap.json').write_text(json.dumps(r,indent=2)+'\n')
   print(r)
   break
  if all(x[0]!='unsafe' for x in side):raise ValueError('no additional veto, not certified')
  V={z for a in side if a[0]=='unsafe' for z in (a[3],a[3][::-1])}
  assert max(map(len,V))<=27 and not set(R)&V
  W+=sorted(V)
  R.extend(sorted(V))
 else: raise ValueError('iteration cap')
