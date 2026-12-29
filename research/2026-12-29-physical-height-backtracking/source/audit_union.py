"""Independent exact rational replay of the compact positive coverage certificates."""
from interval_index import *
from fractions import Fraction as F
p=json.load(open(sys.argv[3]))[0];lo,hi=map(F,open(sys.argv[4]).read().split());report=json.load(open(sys.argv[5]))
row=p['row'];i=row//(2*W*N);j=row//(2*W)%N;sg=row//W%2;atom=p['atom']
def actual(T):
 g,p0,q,z=root_form(p['word_left'],p['word_right'],i,j,sg,T)
 return (p0,q,g,-z)
def legal(s,w,u):
 assert w in words(s,len(w))
 for digit in w:s=E[s][int(digit)-1];assert s>=0
 assert u in (s,part[s],second[s])
def inband(i,j,sg,P,Q,G,Z,r,a,b):
 assert P>0 and Q>0
 assert abs(G)*S<=R[j]*P+R[i]*Q
 assert r//W%2==sg
 x=r//(2*W*N);y=r//(2*W)%N;k=r%W
 if (x,y)!=(i,j):
  assert (x,y)==(j,i)
  P,Q=Q,P;G*=(-1)**sg;Z*=(-1)**sg
 elif Q>P and i==j:
  P,Q=Q,P;G*=(-1)**sg;Z*=(-1)**sg
 assert P>=Q and cuts[k]*(P+Q)<=Q*S<=cuts[k+1]*(P+Q)
 assert (a,b) in runs(r)
 u,v=2*a-D,2*b-D
 assert (P+Q)*u*(2*D)+G*u*u<=Z*(2*D)**2<=(P+Q)*v*(2*D)+G*v*v
for T in (lo,hi):
 P,Q,G,Z=actual(T);Tsum=P+Q;k=row%W
 assert P>abs(G) and Q>abs(G) and P*Q+G*Z>0
 assert cuts[k]*Tsum<=Q*S<=cuts[k+1]*Tsum
 assert S*abs(G)<=R[j]*P+R[i]*Q
 u,v=2*atom-D,2*(atom+1)-D
 assert Tsum*u*(2*D)+G*u*u<=Z*(2*D)**2<=Tsum*v*(2*D)+G*v*v
for depth,entry in report.items():
 cover=[]
 for L,H,d,w,v,u,t,r,a,b in entry['certificate']:
  L,H=F(L),F(H);w=w.replace('-','');v=v.replace('-','')
  assert len(w)+len(v)==d<=int(depth) and (d or (i,j)!=(u,t))
  legal(i,w,u);legal(j,v,t)
  f=sg^(d%2);l0,l1=[image(i,u,w,k,1) for k in (0,1)];r0,r1=[image(j,t,v,k,1,(-1)**sg,(-1)**f) for k in (0,1)]
  for x in (L,H):
   P,Q,G,Z=actual(lo+(hi-lo)*x)
   def val(A,B):
    a,b=A;c,d=B
    return (-1)**len(w)*(G*a*c+P*a*d+Q*b*c-Z*b*d)
   A,B,C,E0=val(l0,r0),val(l1,r0),val(l0,r1),val(l1,r1)
   inband(u,t,f,B-A,C-A,E0-B-C+A,-A,r,a,b)
  cover.append((L,H))
 merged=[]
 for L,H in sorted(cover):
  if merged and L<=merged[-1][1]:merged[-1]=(merged[-1][0],max(H,merged[-1][1]))
  else:merged.append((L,H))
 assert merged==[tuple(map(F,I)) for I in entry['fractions']]
 print(depth,len(cover),'exact independent corner replay PASS',len(merged),'components')
