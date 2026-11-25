"""Independent exact cap and fixed-core checks for the retuned W17 language."""
from fractions import Fraction as F
from functools import cache
from itertools import product
from collections import deque
import json,sys
from pathlib import Path
J=F('0.2637'),F('0.7914');D='123';K=6
UP=F('4.0999');B=(F('4.0999999998'),F('4.1000000002'))
R=json.load(open('retune-2212132-12132123.json'))
old=json.load(open('safe-rule-5-8.json'))
relaxed=sorted(set(old)-set(R));extras=sorted(set(R)-set(old))
P=sorted({w[:i] for w in R for i in range(len(w))},key=lambda w:(-len(w),w))
assert set(R)=={w[::-1] for w in R} and len(R)==17
assert all(any(w in z and len(z)>len(w) for w in relaxed) for z in extras)
@cache
def mat(w):
 a,b,c,d=1,0,0,1
 for z in w:a,b,c,d=b,a+int(z)*b,d,c+int(z)*d
 return a,b,c,d
@cache
def hull(w):
 a,b,c,d=mat(w)
 return tuple(sorted((a*t+b)/(c*t+d) for t in J))
@cache
def ctx(w):return next(s for s in P if w.endswith(s))
@cache
def free(w):return all(s not in w for s in R)
@cache
def ht(a,b,center=3):return center+hull(a)[1]+hull(b)[1]
# Floor-free Fraction replay of all legal windows above a safe conservative
# threshold, bypassing the producer's selection and greedy extrema.
W=sorted(((hull(''.join(w))[1],''.join(w)) for w in product(D,repeat=K) if free(''.join(w))),reverse=True)
n=0
for h,a in W:
 for k,b in W:
  if 3+h+k<UP:break
  n+=1;assert not free(a[::-1]+'3'+b),(a,b)
assert all(J[0]<=hull(d)[0]<=hull(d)[1]<=J[1] for d in D)
T={s:{d:ctx(s+d) for d in D if free(s+d)} for s in P}
end=ctx('2'*20)
assert T[end]['2']==end
caps={end:''}
while True:
 oldN=len(caps)
 Z={s:d+caps[t] for s,x in T.items() if s not in caps for d,t in x.items() if t in caps}
 if not Z:break
 caps.update(Z)
assert set(caps)==set(T)
roots=[('12123121231211','2123313312111'),('1212312123122','2123313312121')]
for l,r in roots:
 w=l[::-1]+'3'+r;mid=len(l)
 assert free(l[-K:]) and free(r[-K:])
 caps3=[ht(w[:i][::-1],w[i+1:]) for i,z in enumerate(w) if i!=mid and z=='3']
 assert max(caps3)<UP
 print('rule*, core',l,r,'uniform fixed competitor cap',float(max(caps3)))
for p in P:
 assert free(p+caps[p]+'2'*30) and ctx(p+caps[p]+'2'*30)==end
print('raw-J bulk rejected dangerous corners',n,'contexts',len(P),'max cap',max(map(len,caps.values())))

def arm_cap(p):
 return p+caps[ctx(p)]+'2'*64
def component(p,u):
 # Continuous function of a still-free ternary endpoint.
 return hull(p+u)
def point_search():
 for a,b in roots:
  T=[('','')];v=0
  while T:
   l,r=T.pop();v+=1
   if v>350000:break
   A=component(a,l);C=component(b,r)
   if 3+A[1]+C[1]<B[0] or 3+A[0]+C[0]>B[1]:continue
   if any(s in u[-len(s)+1:]+w for s in relaxed for u,w in ((a,l),(b,r))):
    o,p=arm_cap(a+l),arm_cap(b+r)
    e=(3+hull(o)[0]+hull(p)[0],3+hull(o)[1]+hull(p)[1])
    if B[0]<=e[0]<=e[1]<=B[1]:
     return [a,b],[l+caps[ctx(a+l)],r+caps[ctx(b+r)]],v
   if len(l)+len(r)>=46:continue
   left=A[1]-A[0]>=C[1]-C[0]
   for d in D:
    if left and free(ctx(a+l)+d):T.append((l+d,r))
    if not left and free(ctx(b+r)+d):T.append((l,r+d))
 raise ValueError('search budget exhausted; no point gain claimed')

def verify(w):
 a,b=w['core'];l,r=w['extension'];assert (a,b) in roots
 assert all(free(ctx(x)+y+'2'*30) for x,y in ((a,l),(b,r)))
 actual=[s for s in relaxed if any(s in u[-len(s)+1:]+v for u,v in ((a,l),(b,r)))]
 assert actual
 A,C=hull(a+l+'2'*64),hull(b+r+'2'*64)
 lo,hi=3+A[0]+C[0],3+A[1]+C[1]
 assert B[0]<=lo<=hi<=B[1]
 k=10**24
 print('removed ban occurs:',actual,'height interval at 24 decimal digits:',lo.numerator*k//lo.denominator,-(-hi.numerator*k//hi.denominator))
if len(sys.argv)==1:
 verify(json.load(open('longer-ban-point.json')))
elif sys.argv[1:] == ['--discover']:
 core,extension,x=point_search();w={'core':core,'extension':extension}
 verify(w);print('visited',x);Path('longer-ban-point.json').write_text(json.dumps(w,indent=2)+'\n')
else:raise ValueError('usage: longer-ban-certificate.py [--discover]')
