from math import isqrt
from itertools import product
from pathlib import Path
import json,time,hashlib
D=json.load(open('source/ordinary.json'));bands=[[tuple(map(int,line.split('|')[0].split()[i:i+2])) for i in range(0,len(line.split('|')[0].split()),2)] for line in Path('source/ordinary.txt').read_text().splitlines()]
assert len(bands)==2400 and D['grid']==36 and D['labels'][3]=='2'
U=D['unit'];cuts=D['cuts'];R=D['radii'];C=D['charts']
# Independent matrix coefficient derivation via the cross-multiplied equality.
def coeff(a,b,c,d,i,j):
 e,f,g,h=C[i];u,v,w,z=C[j]
 # C_j M adj(C_i): P, -Z, G, Q. Direct integer dot products.
 r,s,t,k=a*h-b*g,b*e-a*f,c*h-d*g,d*e-c*f
 return u*r+v*t,w*s+z*k,w*r+z*t,-u*s-v*k
def accept(a,b,c,d,i,j):
 p,q,g,z=coeff(a,b,c,d,i,j)
 if p<q:p,q,g,z,i,j=q,p,-g,-z,j,i
 s=p+q
 if q<=0 or U*abs(g)>R[j]*p+R[i]*q:return False
 for k in range(12):
  if cuts[k]*s<=U*q<=cuts[k+1]*s:
   for l,r in bands[240*i+24*j+12+k]:
    lo,hi=l-18,r-18
    if 36*lo*s+g*lo*lo<=1296*z<=36*hi*s+g*hi*hi:return True
 return False
def cone():
 assert all(any(l<=9 and r>=27 for l,r in bands[804+k])for k in (10,11))
 assert cuts[-1]*2==U
 vals=[]
 for e,b,c in product((0,30),(-30,30),(0,2)):
  p,q,g,z=coeff(500-e,b,c,500+e,3,3);s=p+q
  m=(U*min(p,q)-cuts[10]*s,R[3]*s-U*abs(g),4*s-16*abs(z)-abs(g))
  assert s>0 and all(v>=0 for v in m)
  vals.append([e,b,c,*m])
 return vals
def candidates(n):
 s=isqrt(4*n-1)+1;delta=isqrt(s*s-4*n);a=(s-delta)//2
 for p in range(a-2,a+3):
  for q in range(s-p-1,s-p+2):yield p,q,3,3
 # Extremal slack varies with trace and phase; choose rank-one primitive representative.
 m=isqrt(n)
 for k in range(max(1,m//2),2*m+3):
  for l in range(max(1,n//k-2),n//k+4):
   yield k,l,3,3
 for k in range(max(1,m//2),2*m+3):
  for l in range(max(1,n//k-2),n//k+4):
   for i,j in product(range(10),repeat=2):
    if (i,j)!=(3,3):yield k,l,i,j
t=time.monotonic();count=other=last=0
with open('contacts90k.txt','w') as fout:
 for n in range(1,90001):
  for a,d,i,j in candidates(n):
   count+=1
   if accept(a,a*d-n,1,d,i,j):
    fout.write(f'{n} {a} {d} {i} {j}\n')
    if (i,j)!=(3,3):other+=1;last=n
    break
  else:raise RuntimeError(n)
print(json.dumps(dict(rows=90000,trials=count,other=other,last_other=last,corners=cone(),sha=hashlib.sha256(Path('contacts90k.txt').read_bytes()).hexdigest(),seconds=time.monotonic()-t),indent=2))
