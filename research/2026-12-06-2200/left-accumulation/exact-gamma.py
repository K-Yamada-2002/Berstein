"""Check the radical equality directly from continued-fraction period matrices."""
from fractions import Fraction as F
import json,sys
j=json.load(open(sys.argv[1]))
def matrix(w):
 a,b,c,d=1,0,0,1
 for v in map(int,w):a,b,c,d=b,a+b*v,d,c+d*v
 return a,b,c,d
def square_free(D):
 q=1;z=2
 while z*z<=D:
  while D%(z*z)==0:q*=z;D//=z*z
  z+=1
 return q,D
def expr(w,p):
 a,b,c,d=matrix(p);k,D=square_free((a-d)**2+4*b*c)
 x=F(a-d,2*c);y=F(k,2*c)
 a,b,c,d=matrix(w)
 u,v=a*x+b,a*y
 z,s=c*x+d,c*y
 norm=z*z-D*s*s
 return (u*z-v*s*D)/norm,(v*z-u*s)/norm,D
L,R=map(lambda z:expr(*z),(j['left'],j['right']))
parts={}
for a,b,D in [L,R]:parts[D]=parts.get(D,0)+b
assert 3+L[0]+R[0]==F(1345911311,615483554)
assert parts=={10:F(-1,446326),252590:F(6,1379)}
print(json.dumps({'checked':True,'rational':str(3+L[0]+R[0]),
 'radicals':{k:str(v)for k,v in parts.items()},
 'left':list(map(str,L)),'right':list(map(str,R))},indent=2))
