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
def check(h,l,r,a,b,rid,L,H,w,v,i,j):
 sg=(len(w)+len(v))%2;A=mul(mat(w),adj(C[i]));Bmat=orient(mul(mat(v),adj(C[j])),1,(-1)**sg)
 def root(h):return tuple((-1)**len(w)*x for x in mul(mul(tr(A),(0,1,1,3-h)),Bmat))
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

def audit_path(a,b,path):
 x,y=w,v;u,t=i,j
 for l,r,s,z,rid,L,H in path:
  assert 0<len(l)+len(r)<=int(sys.argv[4])
  for h in (a,b):check(h,l,r,s,z,rid,L,H,x,y,u,t)
  x+=l;y+=r;u,t=s,z
 return (x,y,u,t)
def merged(cover):
 out=[]
 for L,H in sorted(cover):
  assert lo<=L<H<=hi
  if out and L<=out[-1][1]:out[-1]=(out[-1][0],max(H,out[-1][1]))
  else:out.append((L,H))
 return out
stages=json.load(open(sys.argv[6]))
for e in stages:
 cover=[]
 for a,b,x,y,u,t,path in e['pieces']:
  a,b=F(a),F(b);assert len(path)==e['stage'];assert audit_path(a,b,path)==(x,y,u,t);cover.append((a,b))
 m=merged(cover);assert sum(B-A for A,B in m)/(hi-lo)==F(e['coverage'])
 print(e['stage'],len(cover),'path fragments pass',len(m),'components')
if len(sys.argv)>7:
 r=json.load(open(sys.argv[7]));cover=[(F(x[0]),F(x[1])) for x in stages[r['goal']-1]['pieces']]
 for a,b,path in r['repaired']:
  a,b=F(a),F(b);assert len(path)==r['goal'];audit_path(a,b,path);cover.append((a,b))
 m=merged(cover)
 print('repaired',len(r['repaired']),'path fragments pass',len(m),'components','coverage',str(sum(B-A for A,B in m)/(hi-lo)))
 assert bool(m==[(lo,hi)])== (not r['remaining'])
