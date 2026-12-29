from fractions import Fraction as F
from math import lcm
import json,sys
def mul(A,B):
 a,b,c,d=A;e,f,g,h=B;return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h
def adj(A):a,b,c,d=A;return d,-b,-c,a
def tr(A):a,b,c,d=A;return a,c,b,d
def orient(A,a,b):
 x,y,z,w=A;return a*b*x,a*y,b*z,w
def mat(w):
 A=(1,0,0,1)
 for d in map(int,w):A=mul(A,(0,1,1,d))
 return A
q=json.load(open(sys.argv[1]));p=json.load(open(sys.argv[2]))[0];eps=F(sys.argv[3])
N=len(q['charts']);W=len(q['cuts'])-1;D=q['grid'];S=q['unit'];row=p['row'];a=p['atom']
i,j,sg=row//(2*W*N),row//(2*W)%N,row//W%2;k=row%W
w,v=p['word_left'],p['word_right'];T=F(p['height'])
assert set(w+v)<=set('12') and (len(w)+len(v))%2==sg
for word,st in ((w,i),(v,j)):
 assert not any(b in word for b in q['bans'])
 h=q['labels'].index(word[0])
 for digit in word[1:]:h=q['edges'][h][int(digit)-1];assert h>=0
 assert st in (h,q['partial'][h],q['second'][h])
 rho=F(mat(word)[2],mat(word)[3]);l,r=map(lambda x:F(x,2**40),q['shapes'][st]);assert l<=rho<=r
U=mul(mat(w),adj(q['charts'][i]));V=orient(mul(mat(v),adj(q['charts'][j])),1,(-1)**sg)
def root(T):return tuple((-1)**len(w)*x for x in mul(mul(tr(U),(0,1,1,3-T)),V))
guard=F('4.281744192888377')+max(F(1,mat(w)[3]**2),F(1,mat(v)[3]**2));assert guard<T-eps
h0=root(T-eps);h1=root(T+eps);den=lcm(*(F(x).denominator for x in h0+h1))
for H in (h0,h1):
 g,p0,q0,z=H;tot=p0+q0;z=-z
 assert p0>abs(g) and q0>abs(g) and p0*q0+g*z>0
 assert q['cuts'][k]*tot<=q0*S<=q['cuts'][k+1]*tot
 assert S*abs(g)<=q['radii'][j]*p0+q['radii'][i]*q0
 l,r=F(a,D)-F(1,2),F(a+1,D)-F(1,2)
 assert tot*l+g*l*l<=z<=tot*r+g*r*r
print(' '.join(map(str,(i,j,sg,*[int(x*den) for x in h0+h1]))))
print('13313 211113 6 8')
