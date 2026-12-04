from fractions import Fraction as F
from pathlib import Path
from math import floor
import json,sys
graph,root,g,desired=sys.argv[1:5];g=int(g);want=F(desired);S=2**48
r=Path(graph).read_text().splitlines();n,e,L,H,T,P,_=map(int,r[0].split()[1:])
i=1+T+P+H-L+2;D=[]
for j in range(n):
 a,lo,hi,anc,p=map(int,r[i+1].split());i+=2
 eps=[tuple(F(int(z),S)for z in x.split())for x in r[i:i+p]];i+=p
 u,v=map(int,r[i].split()[-2:]);i+=e
 assert u==anc
 D.append((eps[u],eps[v]))
def cf(w,q):
 for c in reversed(w):q=1/(int(c)+q)
 return q
a,b=divmod(g,n);A,B=root.split('/')
s=tuple(tuple(sorted(cf(w,t)for t in q)for q in D[i])for w,i in [(A,a),(B,b)])
low=tuple(3+s[0][0][j]+s[1][0][j]for j in range(2));high=tuple(3+s[0][1][j]+s[1][1][j]for j in range(2))
x=(want-sum(low)/2)/((sum(high)-sum(low))/2);k=floor(x*S)
t=F(k,S);q=tuple((1-t)*a+t*b for a,b in zip(low,high))
print(json.dumps(dict(knot=k,as_float=float(t),height_bracket=list(map(str,q)),height=list(map(float,q)),target=desired)))
