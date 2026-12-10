"""Independent periodic all-rotation square test, no constant-tail approximation lemma."""
from pathlib import Path
from sys import argv
import json
D=10**15
def mul(A,B):
 a,b,c,d=A;e,f,g,h=B
 return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h
def check(line,pad):
 i,w=line.split();w+="2"*pad;N=len(w)
 X=[(int(c),1,1,0)for c in w]
 pref=[(1,0,0,1)];suff=[None]*N+[(1,0,0,1)]
 for p in X:pref.append(mul(pref[-1],p))
 for j in reversed(range(N)):suff[j]=mul(X[j],suff[j+1])
 a,b,c,d=pref[-1];det=(-1)**N;assert a*d-b*c==det
 m=min(mul(suff[j],pref[j])[2] for j,z in enumerate(w)if z=='3')
 l=4099995000000000+200000*int(i);h=l+200000
 k=m*m
 assert l>36*10**14
 return l*l*k<((a+d)**2-4*det)*D*D<h*h*k,N
for name in argv[1:]:
 p=Path(name);lines=p.read_text().splitlines()[1:]
 assert len(lines)==50000
 receipts=[]
 for n in (3,6,9,12):
  miss=0;leng=0
  for l in lines:
   ok,z=check(l,n);miss+=not ok;leng=max(leng,z)
  receipts.append(dict(pad=n,miss=miss,max_digits=leng))
  if miss==0:break
 print(json.dumps(dict(file=p.name,bins=len(lines),results=receipts)),flush=True)
