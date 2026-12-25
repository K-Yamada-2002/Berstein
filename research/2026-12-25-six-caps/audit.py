"""Independent audit of six-local *all ternary* safe extensions.
Recompute actual words by edge pruning, verify each high witness by finite
continuants, enumerate the witness-hitting lattice independently, and compare
all central-edge maxima by exact greedy periodic CFs (not interval DP)."""
import sys,itertools,json
from pathlib import Path
from fractions import Fraction as F
from math import isqrt
from collections import defaultdict
from functools import lru_cache
P=Path(sys.argv[1]);rec=json.loads(P.read_text());L=rec['length'];assert L==6
cap=F(rec['cap']);A='123';base=set(rec['base']);U=set(rec['universal']);M=rec['orbits'];must=rec['mandatory_mask']
assert U=={'1313','3131'} and set(base)=={'131113','1312','1313','2131','311131','3131'}
allwords=lambda n:set(map(''.join,itertools.product(A,repeat=n)))
def legal(w,bans):return all(v not in w for v in bans)
def matrix(w):
 p,q,r,s=0,1,1,0
 for x in w:p,q,r,s=p*int(x)+q,p,r*int(x)+s,r
 return p,q,r,s
def image(w,lo=F(0),hi=F(1)):
 p,q,r,s=matrix(w);f=lambda t:(p+q*t)/(r+s*t);return tuple(sorted((f(lo),f(hi))))
def heightbox(word,center):
 assert word[center]=='3';l=image(word[:center][::-1],F(1,4),F(4,5));r=image(word[center+1:],F(1,4),F(4,5));return 3+l[0]+r[0],3+l[1]+r[1]
# Any infinite ternary tail x is in [1/4,4/5]: after at least
# one digit it is in [1/4,1], then next digit gives <=4/5.
assert heightbox('1313',1)[0]>cap and heightbox('3131',2)[0]>cap

def trim(bans,n=6):
 E={w for w in allwords(n)if legal(w,bans)}
 while True:
  V={w[:-1]for w in E}&{w[1:]for w in E};N={w for w in E if w[:-1]in V and w[1:]in V}
  if N==E:return E
  E=N
Eb=trim(base);assert Eb=={w for w in allwords(6)if legal(w,base)}
assert len(Eb)==649
assert M==sorted({min(w,w[::-1])for w in allwords(L)if legal(w,U)and w not in Eb})
idx={w:i for i,w in enumerate(M)}
def mask_orbits(w):return min(w,w[::-1])
def bans(mask):return U|{v for j,w in enumerate(M)if mask>>j&1 for v in (w,w[::-1])}
checkmask=0
for x in rec['mandatory']:
 i=idx[x['word']];assert i==x['index'];v=heightbox(x['word'],x['center'])[0];assert v==F(x['lower'])and v>cap;checkmask|=1<<i
assert checkmask==must
# Universal mandatory words may be absent from a syntactic description
# without changing its bi-infinite language. We classify canonical actual
# languages, so every such word can be included in the ban mask.
D={x['mask']:x for x in rec['certificate']};assert len(D)==len(rec['certificate']);mins=rec['minimal_masks']
for mask,r in D.items():
 assert mask&must==must
 if r['safe']:
  assert mask in mins;continue
 tape=r['witness']; assert all(p for s,p in tape)
 # All length-six factors of the infinite word, including joins, appear
 # after repeating each period at least six times.
 w=(tape[0][0]+tape[0][1]*(L+1))[::-1]+'3'+tape[1][0]+tape[1][1]*(L+1)
 assert legal(w,bans(mask))
 hit=sorted({idx[a]for j in range(len(w)-L+1) if (a:=mask_orbits(w[j:j+L]))in idx})
 assert hit==r['hit'] and hit and all(not mask>>i&1 for i in hit)
 h=3+sum(image((s+p*88)[:88])[0]for s,p in tape)
 assert h==F(r['lower']) and h>cap
# Verify every leaf of a complete recursive split proof. If a proposed
# safe mask realizes the stored witness, it must omit at least one factor
# orbit; branch on adding its ban. The recursion is finite and exhaustive.
stack=[must];seen=set();covered=0;leaf_masks=set()
while stack:
 k=stack.pop()
 if k in seen:continue
 seen.add(k)
 if any(k&m==m for m in mins):covered+=1;continue
 assert k in D and not D[k]['safe'],k
 stack+= [k|(1<<j)for j in D[k]['hit']]
assert all(any(m&n==n for n in mins if m!=n)==False for m in mins)
# Capped exact periodic path on a raw graph. No DP or original automaton.
# For each central edge, independently choose maximum tails by alternating
# lexicographic order. A set of current states accounts for reverse ties.
def edges(W):
 G=defaultdict(list);R=defaultdict(list)
 for w in sorted(W):
  i,j=w[:-1],w[1:];d=w[-1];G[i].append((d,j));R[j].append((d,i))
 assert set(G)==set(R)
 return G,R

def extremal(G,state):
 S=frozenset([state]);seen={};word=''
 while (S,len(word)%2)not in seen:
  seen[S,len(word)%2]=len(word)
  A={d for q in S for d,v in G[q]};d=min(A)if len(word)%2==0 else max(A)
  word+=d;S=frozenset(v for q in S for e,v in G[q]if e==d)
 k=seen[S,len(word)%2];return word[:k],word[k:]


def algebraic(w,p):
 # Return exact a+b sqrt(s) for a stem and period. The positive fixed
 # point of the period map solves its elementary quadratic.
 b,a,d,c=matrix(p);disc=(d-a)**2+4*c*b
 s=disc;u=1;k=2
 while k*k<=s:
  while s%(k*k)==0:s//=k*k;u*=k
  k+=1
 assert s>1 and s*u*u==disc
 x,y=F(a-d,2*c),F(u,2*c)
 b,a,d,c=matrix(w);X,Y=a*x+b,a*y;V,W=c*x+d,c*y
 norm=V*V-s*W*W;assert norm
 return (X*V-s*Y*W)/norm,(Y*V-X*W)/norm,s
# Recompute maximum over every 3 edge by direct rational endpoints.
@lru_cache(None)
def maxima(W,safe=True):
 G,R=edges(W);LF={q:extremal(R,q)for q in R};RF={q:extremal(G,q)for q in G}
 def b(p):s,t=p;return image((s+t*72)[:72])
 l={q:b(p)for q,p in LF.items()};r={q:b(p)for q,p in RF.items()}
 C=[(3+l[i][0]+r[j][0],3+l[i][1]+r[j][1],i,d,j)for i,es in G.items()for d,j in es if d=='3']
 low=max(c[0]for c in C);high=max(c[1]for c in C)
 assert high-low<F(1,10**25)
 if safe:assert high<cap
 winners=[dict(edge=i+d,left=LF[i],right=RF[j])for a,b,i,d,j in C if b>=low]
 expr=set()
 for rec in winners:
  a,b,s=algebraic(*rec['left']);c,d,t=algebraic(*rec['right'])
  assert s==t
  expr.add((3+a+c,b+d,s))
 assert len(expr)==1
 A,B,S=next(iter(expr))
 Q=10**80;root=isqrt(S*Q*Q)
 a,b=sorted((A+B*F(root,Q),A+B*F(root+1,Q)))
 # To identify the exact max, all nonwinners are strictly below the
 # realized winner lower enclosure; each tied winner gives this expression.
 assert low<=a<=b<=high
 if safe:assert b<cap
 return dict(algebraic=[str(A),str(B),S],states=len(G),central3=len(C),words=len(W),lower=str(low),upper=str(high),winners=winners)
Ls=[trim(bans(m))for m in mins];assert all(Eb<=s for s in Ls)
records=[]
for k,s in zip(mins,Ls):records.append(dict(mask=k,actual_contains=[j for j,t in zip(mins,Ls)if t<=s],**maxima(frozenset(s))))
maxs={frozenset(s)for s in Ls if not any(s<t for t in Ls)}
out=[]
for Y in sorted(maxs,key=lambda y:(len(y),sorted(y))):
 parts=[{''}]+[{w[i:i+n]for w in Y for i in range(L-n+1)}for n in range(1,L+1)]
 B=[w for n in range(1,L+1)for w in allwords(n)-parts[n] if w[:-1]in parts[n-1] and w[1:]in parts[n-1]]
 assert trim(B)==Y=={w for w in allwords(L) if legal(w,B)} and set(B)=={w[::-1]for w in B}
 out.append(dict(masks=[m for m,s in zip(mins,Ls)if s==Y],bans=sorted(B),new_actual_words=sorted(Y-Eb),**maxima(Y)))
F4={'1312','1313','2131','3131'}
E5={w[:5]for w in Eb}|{w[1:]for w in Eb}
assert E5==trim(F4,5)
G,R=edges(trim(F4));F4W=None
for i,es in G.items():
 for d,j in es:
  if d!='3':continue
  p,q=extremal(R,i),extremal(G,j)
  h=3+sum(image((s+t*80)[:80])[0]for s,t in (p,q))
  if h>cap:F4W=dict(left=p,right=q,lower=str(h));break
 if F4W:break
F4L=frozenset(trim(F4));F4cap=maxima(F4L,False)
for mr,Y in zip(out,sorted(maxs,key=lambda y:(len(y),sorted(y)))):
 mr["F4_added"]=sorted(Y-F4L);mr["F4_removed"]=sorted(F4L-Y)
print(json.dumps(dict(F4_cap=F4cap,cap=str(cap),universal_1313_lower=str(heightbox('1313',1)[0]),mandatory=rec['mandatory'],certificate_records=len(D),verified_high_witnesses=sum(not x['safe']for x in D.values()),complete_branch_nodes=len(seen),safe_branch_leaves=covered,syntactic_safe_superset_count=sum(any(k&m==m for m in mins)for k in range(1<<len(M)) if k&must==must),safe_roles=records,maximal=out,old_words=len(Eb),no_5_local_safe=bool(F4W),F4_exceeds=F4W),indent=2))
