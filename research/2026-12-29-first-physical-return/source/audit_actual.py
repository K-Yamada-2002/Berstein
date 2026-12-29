from fractions import Fraction as F
from pathlib import Path
import json,sys
from audit_support import mat
q=json.load(open(sys.argv[1]));N=len(q['charts']);W=len(q['cuts'])-1;D=q['grid'];S=q['unit']
M=list(map(int,open(sys.argv[2])));pts=json.load(open(sys.argv[3]))
def mul(A,B):
 a,b,c,d=A;e,f,g,h=B;return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h
def tr(A):a,b,c,d=A;return a,c,b,d
def adj(A):a,b,c,d=A;return d,-b,-c,a
def orient(A,a,b):
 x,y,z,w=A;return a*b*x,a*y,b*z,w
def norm(A):g,p,Q,z=A;assert p+Q>0;return F(p,p+Q),F(Q,p+Q),F(g,p+Q),F(-z,p+Q)
def state(w,t):
 assert not any(b in w for b in q['bans'])
 j=q['labels'].index(w[0]);assert j>=0
 for d in w[1:]:j=q['edges'][j][int(d)-1];assert j>=0
 assert t in (j,q['partial'][j],q['second'][j])
 p=F(mat(w)[2],mat(w)[3]);a,b=map(lambda z:F(z,2**40),q['shapes'][t]);assert a<=p<=b
 return j
def root_form(w,v,i,j,sg,T):
 U=mul(mat(w),adj(q['charts'][i]));V=orient(mul(mat(v),adj(q['charts'][j])),1,(-1)**sg)
 H=mul(mul(tr(U),(0,1,1,3-T)),V)
 sign=(-1)**len(w);return tuple(sign*k for k in H)
def branch(i,w,t):
 j=i
 for d in w:j=q['edges'][j][int(d)-1];assert j>=0
 assert t in (j,q['partial'][j],q['second'][j])
 return mul(mul(q['charts'][i],mat(w)),adj(q['charts'][t]))
def move_form(H,i,j,sg,l,r,a,b):
 A=branch(i,l,a);B=orient(branch(j,r,b),(-1)**sg,(-1)**(sg+len(l)+len(r)))
 sign=(-1)**len(l);return tuple(sign*k for k in mul(mul(tr(A),H),B))
def cell(H,i,j,sg,row=None,atom=None):
 P,Q,G,Z=norm(H)
 if Q>F(1,2):
  i,j=j,i;P,Q=Q,P;G*=(-1)**sg;Z*=(-1)**sg
 if S*abs(G)>q['radii'][j]*P+q['radii'][i]*Q:return []
 out=[]
 for k in range(W):
  if F(q['cuts'][k],S)<=Q<=F(q['cuts'][k+1],S):
   rr=(((i*N+j)*2+sg)*W+k)
   if row is not None and rr!=row:continue
   for a in range(D):
    if atom is not None and atom!=a:continue
    l,h=F(a,D)-F(1,2),F(a+1,D)-F(1,2)
    if l+G*l*l<=Z<=h+G*h*h:
     out.append((rr,a,(M[rr]>>a)&1))
 return out
cap=F('4.281744192888377');assert cap*cap>F(165,9)
pad={3} # state labelled 2 edge to self
while True:
 old=set(pad)
 pad|={i for i,row in enumerate(q['edges']) if any(j in pad for j in row)}
 if pad==old:break
assert len(pad)==N and q['edges'][3][1]==3
out=[]
for p in pts:
 row,atom=p['row'],p['atom'];sg=(row//W)%2;j=(row//(2*W))%N;i=row//(2*W*N)
 w,v=p['word_left'],p['word_right'];assert set(w+v)<=set('12');assert (len(w)+len(v))%2==sg
 state(w,i);state(v,j)
 T=F(p['height']);H=root_form(w,v,i,j,sg,T);P,Q,G,Z=norm(H)
 assert (Q,G,Z)==tuple(map(F,(p['Q'],p['G'],p['Z'])))
 assert cell(H,i,j,sg,row,atom)
 guard=cap+max(F(1,mat(w)[3]**2),F(1,mat(v)[3]**2))
 out.append(dict(row=row,atom=atom,height=str(T),words=[w,v],guard=str(guard),guarded=guard<T))
print(json.dumps(out,indent=2))
