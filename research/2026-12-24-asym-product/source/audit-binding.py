from fractions import Fraction as F
from pathlib import Path
import sys,json
R=Path(sys.argv[1]);P=Path(sys.argv[2]);B=json.load(open(R/'research/2026-12-20-width/hazel.json'))['bans']
m=json.load(open(P/'map.json'));x=list(map(int,(P/'chart').read_text().split()));N,W,D,T,Q=x[:5]
K=max(map(len,B))-1
def cf(w,a=F(0),b=F(1)):
 for d in reversed(w):a,b=1/(int(d)+b),1/(int(d)+a)
 return a,b
def extreme(prefix,lo):
 w='';ctx=prefix[-K:];par=0
 for _ in range(120):
  order='321'if lo^bool(par)else'123';d=next(v for v in order if not any(z in ctx+v for z in B))
  ctx=(ctx+d)[-K:];w+=d;par^=1
 return cf(prefix+w)
roots=['111111','1231'];ends=[(extreme(w,True),extreme(w,False))for w in roots]
width=[(b[0]-a[1],b[1]-a[0])for a,b in ends];assert width[0][0]>width[1][1]
ratio=(width[1][0]/width[0][1],width[1][1]/width[0][0])
cuts=x[5+9*N:5+9*N+W*T+1];k=-26
assert F(cuts[(W+k)*T],Q)<=ratio[0]<=ratio[1]<=F(cuts[(W+k+1)*T],Q)
i,j=m['roots'];row=(2*(i*N+j)+1)*W+k;assert row==m['row']==121903
m0,m1=[3+sum(e[0][i]for e in ends)for i in (0,1)]
M0,M1=[3+sum(e[1][i]for e in ends)for i in (0,1)]
a,b=1450,1451;lo=((D-a)*m1+a*M1)/D;hi=((D-b)*m0+b*M0)/D
t=F('4.3118997824499431300111733');guard=F('4.31189951363354')
assert guard<lo<t<hi
def dec(z,up):
 n=10**24;v=(z.numerator*n+(z.denominator-1 if up else 0))//z.denominator;return f'{v//n}.{v%n:024d}'
print(json.dumps(dict(root=row,atom=[a,b],ratio=list(map(str,ratio)),guard=str(guard),inward=[dec(lo,True),dec(hi,False)]),indent=2))
