"""Oracle diagnostic: narrow only the entry's two shape enclosures."""
from fractions import Fraction as F
from pathlib import Path
import json,sys
source,entry,target=sys.argv[1:]
p=Path(source).read_text().splitlines()
h=p[0].split();N,E,L,H,T,P=map(int,h[1:7])
e=json.load(open(entry));assert len(e['chain'])==1
_,_,w,v,G,*_ =e['chain'][0]
i,j=divmod(G,N);assert i!=j
Q=2**48
def shape(w):
 a,b,c,d=1,0,0,1
 for z in reversed(w):a,b,c,d=c,d,a+int(z)*c,b+int(z)*d
 y=F(c,d)*Q
 return y.numerator//y.denominator,(y.numerator+y.denominator-1)//y.denominator
right=1+T+P+H-L+2;record=[]
for k in range(N):
 r=p[right+1].split();n=int(r[-1])
 if k in (i,j):
  a,b=shape(w if k==i else v)
  assert int(r[1])<=a<=b<=int(r[2])
  record.append(dict(side=k,text=w if k==i else v,old=r[1:3],fixed=[a,b]))
  r[1:3]=map(str,(a,b));p[right+1]=' '.join(r)
 right+=2+n+E
assert right==len(p);Path(target).write_text('\n'.join(p)+'\n')
print(json.dumps(dict(geometry=G,replaced_shape_bounds=record,diagnostic_only=True)))
