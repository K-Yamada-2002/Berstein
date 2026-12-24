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
P=Path(sys.argv[1]);rec=json.loads(P.read_text());L=rec['length'];assert L==7
cap=F(rec['cap']);A='123';base=set(rec['base']);U=set(rec['universal']);M=rec['orbits'];must=rec['mandatory_mask']
assert U=={'1313','3131'} and base==set(json.loads(Path(sys.argv[2]).read_text())['bans'])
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
Eb=trim(base,L);assert Eb=={w for w in allwords(L)if legal(w,base)}
assert len(Eb)==1916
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
 # Matrix [a b;c d] for map t -> (a*t+b)/(c*t+d), from continuants.
 b,a,d,c=matrix(p);delta=(d-a)**2+4*c*b;u=isqrt(delta//10);assert 10*u*u==delta and c>0
 x,y=F(a-d,2*c),F(u,2*c)
 b,a,d,c=matrix(w);X,Y=a*x+b,a*y;V,W=c*x+d,c*y;norm=V*V-10*W*W;assert norm
 return (X*V-10*Y*W)/norm,(Y*V-X*W)/norm
Q=10**80;lo=F(80*Q-isqrt(10*Q*Q)-1,18*Q);B=(F(40,9),F(-1,18));assert F(80*Q-isqrt(10*Q*Q),18*Q)<cap
@lru_cache(None)
def maxima(W):
 G,R=edges(W);LF={q:extremal(R,q)for q in R};RF={q:extremal(G,q)for q in G}
 def b(p):s,t=p;return image((s+t*100)[:100])
 l={q:b(p)for q,p in LF.items()};r={q:b(p)for q,p in RF.items()};ties=[];strict=0
 for i,es in G.items():
  for d,j in es:
   if d!='3':continue
   high=3+l[i][1]+r[j][1]
   if high<lo:strict+=1;continue
   x,y=algebraic(*LF[i]);u,v=algebraic(*RF[j]);assert (3+x+u,y+v)==B,(i,j,LF[i],RF[j],x,y,u,v)
   ties.append(dict(edge=i+d,left=LF[i],right=RF[j],coeff=list(map(str,B))))
 assert ties
 return dict(states=len(G),central3_strict=strict,central3_ties=ties,words=len(W))
Ls=[trim(bans(m),L)for m in mins];assert all(Eb<=s for s in Ls)
records=[]
for k,s in zip(mins,Ls):records.append(dict(mask=k,actual_contains=[j for j,t in zip(mins,Ls)if t<=s],**maxima(frozenset(s))))
assert all(s==Eb for s in Ls)
optional=[1<<j for j in range(len(M))if not must>>j&1]
assert len(optional)==18
count=0
for i in range(1<<len(optional)):
 mask=must|sum(b for j,b in enumerate(optional)if i>>j&1)
 count+=any(mask&m==m for m in mins)
print(json.dumps(dict(cap=str(cap),base=sorted(base),universal_1313_lower=str(heightbox('1313',1)[0]),mandatory=rec['mandatory'],certificate_records=len(D),verified_high_witnesses=sum(not x['safe']for x in D.values()),complete_branch_nodes=len(seen),safe_branch_leaves=covered,syntactic_safe_superset_count=count,safe_roles=records,no_strict_7_local_extension=True,actual_words=len(Eb),exact_cap=['40/9','-1/18','sqrt(10)']),indent=2))
