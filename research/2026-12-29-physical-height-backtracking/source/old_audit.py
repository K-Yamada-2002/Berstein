"""Independent direct matrix and literal-graph re-evaluation of old-chart certificates."""
from old_lost_root import *
p=next(x for x in json.load(open(sys.argv[3])) if x['row']==429 and x['atom']==56)
row=p['row'];w,v=p['stem'];T=F(p['height'])
def decode(r):return r//K//W//2//N,r//K//W//2%N,r//K//W%2,r//K%W,r%K
i,j,sg,k,gb=decode(row);lo,hi=map(F,p['entrance'])
A=mul(mat(w),adj(C[i]));Bmat=orient(mul(mat(v),adj(C[j])),1,(-1)**sg)
def branch(i,w,t):
 assert w in words(i,len(w))
 j=i
 for c in w:j=E[j][int(c)-1];assert j>=0
 assert t==j
 return mul(mul(C[i],mat(w)),adj(C[t]))
def root(h):return tuple((-1)**len(w)*x for x in mul(mul(tr(A),(0,1,1,3-h)),Bmat))
def check(h,l,r,a,b,rid,L,H):
 f=sg^((len(l)+len(r))%2)
 U=branch(i,l,a);V=orient(branch(j,r,b),(-1)**sg,(-1)**f)
 g,P,Q,Z=tuple((-1)**len(l)*x for x in mul(mul(tr(U),root(h)),V));Z=-Z
 ii,jj,ff,kk,gg=decode(rid);assert ff==f
 if (a,b)!=(ii,jj) or a==b and Q>P:
  assert (b,a)==(ii,jj);P,Q=Q,P;g*=(-1)**f;Z*=(-1)**f
 assert P>=Q>0
 tot=P+Q;rad=R[jj]*P+R[ii]*Q;x,y=HULL[ii];u,v=HULL[jj]
 if f:u,v=-v,-u
 l0,h0=F(L,D)-F(1,2),F(H,D)-F(1,2)
 assert cuts[kk]*tot<=Q*S<=cuts[kk+1]*tot
 assert (2*gg-K)*rad<=S*K*g<=(2*gg+2-K)*rad
 assert tot*l0+g*l0*l0<=Z<=tot*h0+g*h0*h0
 assert P*x+Q*u+g*x*u+tot*F(1,10**8)<=Z<=P*y+Q*v+g*y*v-tot*F(1,10**8)
 assert all(masks[rid]>>k&1 for k in range(L,H))
report=json.load(open(sys.argv[6]))
for dep,r in report.items():
 intervals=[]
 for L,H,d,w0,v0,u,t,rid,a,b in r['certificate']:
  L,H=F(L),F(H);w0=w0.replace('-','');v0=v0.replace('-','')
  assert len(w0)+len(v0)==d<=int(dep)
  for x in (L,H):check(lo+(hi-lo)*x,w0,v0,u,t,rid,a,b)
  intervals.append((L,H))
 merged=[]
 for L,H in sorted(intervals):
  if merged and L<=merged[-1][1]:merged[-1]=(merged[-1][0],max(H,merged[-1][1]))
  else:merged.append((L,H))
 assert merged==[tuple(map(F,x)) for x in r['fractions']]
 print(dep,len(intervals),'independent exact matrix PASS',len(merged),'components')
