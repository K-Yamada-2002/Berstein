"""Full ternary outer Lagrange search; no chart bans assumed, all bounds directed."""
from collections import deque, Counter
from functools import lru_cache
from fractions import Fraction
import argparse, json, time
p=argparse.ArgumentParser()
p.add_argument('a',type=Fraction);p.add_argument('b',type=Fraction)
p.add_argument('--ban-radius',type=int,default=9)
p.add_argument('--probe-radius',type=int,default=15)
p.add_argument('--limit',type=int,default=1_000_000)
p.add_argument('--depth-tail',type=int,default=30)
p.add_argument('--proof-bans')
p.add_argument('--base-only',action='store_true')
p.add_argument('--markov',action='store_true')
p.add_argument('--joint-neighbors',action='store_true')
p.add_argument('--coupled-neighbors',action='store_true')
p.add_argument('--strip',action='store_true')
o=p.parse_args()
S=10**24
a=(o.a-3)*S; b=(o.b-3)*S
assert Fraction(18,5)<o.a<=o.b<Fraction(22,5)
a0,b0=a.numerator//a.denominator,-(-b.numerator//b.denominator)
J=(S//4,S*4//5)
A='123'
def div(x,y):return x//y
def up(x,y):return (x+y-1)//y
@lru_cache(maxsize=300000)
def box(w):
 l,h=J
 for d in reversed(w):
  z=ord(d)-48
  l,h=div(S*S,z*S+h),up(S*S,z*S+l)
 return l,h
def children(x,y,i,j,k):
 if len(y)==k or (len(x)<k and i[1]-i[0]>=j[1]-j[0]):
  return [(x+d,y)for d in A]
 return [(x,y+d)for d in A]
def bans():
 words=set(); Q=[('','')]; stats=Counter()
 while Q:
  x,y=Q.pop();stats['nodes']+=1
  if stats['nodes']>o.limit: stats['cap']=len(Q)+1;break
  w=x[::-1]+'3'+y
  if any(z in w for z in words):stats['contained']+=1;continue
  i,j=box(x),box(y)
  if i[0]+j[0]>b0:
   words.add(w);words.add(w[::-1]);continue
  if i[1]+j[1]<=b0:stats['below']+=1;continue
  if len(x)==len(y)==o.ban_radius:stats['uncertain']+=1;continue
  Q.extend(children(x,y,i,j,o.ban_radius))
 out=[]
 for w in sorted(words,key=lambda w:(len(w),w)):
  if not any(z in w for z in out):out.append(w)
 if o.proof_bans:open(o.proof_bans,'w').write('\n'.join(out)+'\n')
 return out,dict(stats)
def ac(words):
 prefix=set([''])
 for w in words:
  for n in range(1,len(w)):
   if all(z not in w[:n] for z in words):prefix.add(w[:n])
 P=sorted(prefix,key=lambda w:(len(w),w)); I={w:i for i,w in enumerate(P)}
 D=[[-1]*3 for w in P];R=[[] for w in P]
 for i,w in enumerate(P):
  for k,d in enumerate(A):
   v=w+d
   if any(v.endswith(z) for z in words):continue
   while v not in I:v=v[1:]
   j=I[v];D[i][k]=j;R[j].append((i,k))
 return P,D,R
def scc(D,R):
 n=len(D); state=[0]*n;order=[]
 for s in range(n):
  if state[s]:continue
  Q=[(s,0)];state[s]=1
  while Q:
   i,k=Q[-1]
   if k==3:
    Q.pop();order.append(i);continue
   Q[-1]=(i,k+1)
   j=D[i][k]
   if j>=0 and not state[j]:state[j]=1;Q.append((j,0))
 C=[-1]*n;L=[]
 for s in reversed(order):
  if C[s]>=0:continue
  u=len(L);C[s]=u;Q=[s];M=[]
  while Q:
   i=Q.pop();M.append(i)
   for j,_ in R[i]:
    if C[j]<0:C[j]=u;Q.append(j)
  L.append(M)
 return C,L
def tails(direction,C,D,R):
 arc=[]
 for i in range(len(C)):
  E=[(j,d)for d,j in enumerate(D[i])if j>=0] if direction else R[i]
  arc.append([(j,(d+1)*S)for j,d in E if C[j]>=0 and C[j]==C[i]])
 val=[J]*len(C)
 for _ in range(o.depth_tail):
  val=[(min(div(S*S,d+val[j][1])for j,d in E),
        max(up(S*S,d+val[j][0])for j,d in E)) if E else J for E in arc]
 return val
def scan(words):
 P,D,R=ac(words);C,parts=scc(D,R)
 I=[j for G in parts if len(G)>1 or G[0] in D[G[0]] for j in G]
 if o.markov:
  def reach(forward):
   Q=I[:];U=set(Q)
   while Q:
    i=Q.pop()
    E=[j for j in D[i] if j>=0] if forward else [j for j,d in R[i]]
    for j in E:
     if j not in U:Q.append(j);U.add(j)
   return U
  I=sorted(reach(True)&reach(False));IS=set(I)
  C=[0 if j in IS else -1 for j in range(len(C))]
 assert len(I)>=1
 before=tails(False,C,D,R);after=tails(True,C,D,R)
 @lru_cache(maxsize=120000)
 def walk(w):
  if not w:return [(i,*before[i]) for i in I]
  z=ord(w[-1])-49; out={}
  for j,x,y in walk(w[:-1]):
   d=D[j][z]
   if d<0 or C[d]!=C[j]:continue
   if d in out:
    l,r=out[d];out[d]=(min(x,l),max(y,r))
   else:out[d]=(x,y)
  return [(j,x,y) for j,(x,y) in out.items()]
 @lru_cache(maxsize=150000)
 def matrix(w):
  if not w:return 1,0,0,1
  a,b,c,d=matrix(w[:-1]);z=int(w[-1])
  return b,a+z*b,d,c+z*d
 def evaluate(w,v):
  a,b,c,d=matrix(w)
  x,y=v
  if len(w)%2:x,y=y,x
  return div(S*(a*x+b*S),c*x+d*S),up(S*(a*y+b*S),c*y+d*S)
 def delta_lower(a,b,I):
  # a and b are continuant words ending at the same exterior tail.
  # The longer prepends a contracting Mobius prefix to the shorter.
  # Then (long - short) is decreasing in the shorter's value;
  # (short - long) is increasing in that value.
  if len(a)>len(b):
   assert a.endswith(b)
   q=I[1] if len(b)%2==0 else I[0]
  else:
   assert b.endswith(a)
   q=I[0] if len(a)%2==0 else I[1]
  return evaluate(a,(q,q))[0]-evaluate(b,(q,q))[1]
 def restrict(w,I,h,sign):
  # Outer enclosure of x such that sign*(S*f_w(x/S)-h)<=0.
  a,b,c,d=matrix(w)
  p=sign*(S*a-h*c)
  q=sign*S*(h*d-b*S)
  l,r=I
  if p>0:r=min(r,-(-q//p))
  elif p<0:
   l=max(l,q//p)
  elif q<0:return None
  return (l,r) if l<=r else None
 def propagate(I,J, x,y, competitors):
  for _ in range(2):
   before=I,J
   for u,v,l,h in [(x,y,a0,b0)]+competitors:
    a,b=evaluate(u,I);c,d=evaluate(v,J)
    if a+c>h or (l is not None and b+d<l):return None
    I=restrict(u,I,h-c,1);J=restrict(v,J,h-a,1)
    if I is None or J is None:return None
    if l is not None:
     I=restrict(u,I,l-d,-1);J=restrict(v,J,l-b,-1)
     if I is None or J is None:return None
   if before==(I,J):break
  return I,J
 stats=Counter();Q=[('','')];survive=[];cover=[]
 while Q:
  x,y=Q.pop();stats['nodes']+=1
  i,j=box(x),box(y)
  if i[0]+j[0]>b0 or i[1]+j[1]<a0:stats['bare']+=1;continue
  w=x[::-1]+'3'+y
  if not o.base_only:
   results=[]
   for r,l,h in walk(w):
    incoming=(l,h);outgoing=after[r]
    u,v=evaluate(x,incoming),evaluate(y,outgoing)
    lo,hi=u[0]+v[0],u[1]+v[1]
    if not (lo<=b0 and hi>=a0):continue
    rivals=[]
    if o.joint_neighbors or o.strip:
     over=False
     for mx,d in enumerate(w):
      if d!='3' or mx==len(x):continue
      u=w[:mx][::-1];v=w[mx+1:]
      q=evaluate(u,incoming)[0]+evaluate(v,outgoing)[0]
      if q>b0:
       over=True;stats['rival_states']+=1;break
      rivals.append((u,v,None,b0))
      if o.coupled_neighbors and delta_lower(u,x,incoming)+delta_lower(v,y,outgoing)>0:
       over=True;stats['relative_rival_states']+=1;break
     if over:continue
    if o.strip:
     sharp=propagate(incoming,outgoing,x,y,rivals)
     if sharp is None:stats['strip_states']+=1;continue
     if sharp!=(incoming,outgoing):stats['strip_tightened_states']+=1
     u,v=map(lambda p:evaluate(*p),zip((x,y),sharp))
     lo,hi=u[0]+v[0],u[1]+v[1]
     if not(lo<=b0 and hi>=a0):stats['strip_height_states']+=1;continue
    results.append((max(a0,lo),min(b0,hi)))
   if not results:stats['automaton']+=1;continue
  else:results=[(max(a0,i[0]+j[0]),min(b0,i[1]+j[1]))]
  if stats['nodes']>=o.limit or len(x)==len(y)==o.probe_radius:
   stats['unresolved']+=1
   if stats['nodes']>=o.limit:stats['capped']+=1
   if len(survive)<12:survive.append([x,y])
   if len(cover)<150000:cover.extend(results)
   else:stats['cover_capped']+=1
   continue
  Q.extend(children(x,y,i,j,o.probe_radius))
 H=[]
 for l,r in sorted(set(cover)):
  if H and l<=H[-1][1]:H[-1][1]=max(H[-1][1],r)
  else:H.append([l,r])
 return dict(states=len(P),scc_sizes=sorted(map(len,parts),reverse=True)[:10],cyclic_states=len(I),
  stats=dict(stats),samples=survive,cover_intervals=len(H),cover=H[:30],all_cover_reported=len(H)<=30 and not stats['cover_capped'],excluded=not stats['unresolved'])
start=time.monotonic();W,B=bans(); bt=time.monotonic()-start
print(json.dumps(dict(window=list(map(str,(o.a,o.b))),spectrum='M' if o.markov else 'L',scale=S,ban_radius=o.ban_radius,probe_radius=o.probe_radius,
 bans=len(W),ban_stats=B,ban_elapsed=bt,test=scan(W),elapsed=time.monotonic()-start),indent=2))
