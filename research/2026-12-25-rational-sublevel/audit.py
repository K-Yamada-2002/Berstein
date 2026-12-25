#!/usr/bin/env python3
"""Independent matched return audit: all 6184 rational rows.
No imports from the prior certificate checker; verifies all near-stem
centres by explicit finite prefixes, rather than special F/S/Y/X cases.
Also computes a new quantitative sandwich state lower bound.
"""
from fractions import Fraction as F
from collections import Counter
from math import gcd,isqrt
from itertools import product
from pathlib import Path
from functools import lru_cache
import gzip,json,sys,hashlib
J=F(5,19),F(19,24)
RULES={'F':('131','2132','2312','2313','3132'), 'S':('131',)}
DIG='123'

def mm(a,b):
 return tuple(sum(a[2*i+k]*b[2*k+j] for k in range(2)) for i in range(2) for j in range(2))
def matrix(w):
  M=(1,0,0,1)
  for d in reversed(w):M=mm((0,1,1,int(d)),M)
  return M
def tr(a):return a[0],a[2],a[1],a[3]
def det(a):return a[0]*a[3]-a[1]*a[2]
def cf(w,x):
 M=matrix(w);return (M[0]*x+M[1])/(M[2]*x+M[3])
def hull(w):
 a,b=map(lambda z:cf(w,z),J)
 return min(a,b),max(a,b)
def height(w,i):
 return int(w[i])+hull(w[:i][::-1])[1]+hull(w[i+1:])[1]
def words(r):
 return map(''.join,product(DIG,repeat=r))
def legal(w,bans):
 return all(b not in w for b in bans)
def prefixes(a,b,n):
 q=[''];out=set()
 while q:
  w=q.pop()
  if len(w)>=n:out.add(w[:n]);continue
  q += [w+a,w+b]
 return out

def bulk_check(r,bans):
 # universal outside-stem bound for any admissible radius r window.
 return max(3+hull(w[:r][::-1])[1]+hull(w[r+1:])[1]
            for w in words(2*r+1) if w[r]=='3' and legal(w,bans))

def pads_check(bans):
 # Every cut sufficiently far along the legal part of a return arm
 # can be continued with a short pad and an all-2 tape. Both seams at
 # once are checked on full suffixes, not automaton-state abbreviations.
 m=max(map(len,bans))
 assert set(bans)=={w[::-1] for w in bans}
 pads={}
 for w in words(m-1):
  if not legal(w,bans):continue
  p=next(p for p in ('','1','2','3','11','22','33')if legal(w+p+'2'*m,bans))
  pads[w]=p
 for w,p in pads.items():
  for z,q in pads.items():
   assert legal(w+p+'2'*m+(z+q)[::-1],bans)
 return dict(suffixes=len(pads),joins=len(pads)**2,pads=pads)


def stem_check(stem,a,b,opp,r,bans,q):
 ctx=lambda s:max((x[:i] for x in bans for i in range(len(x)) if s.endswith(x[:i])),key=len)
 s=ctx(stem)
 for p in (a,b):
  assert legal(s+p,bans)
  assert ctx(stem+p)==s
 # Test every 3 in stem and up to r further digits. More distant windows
 # are entirely within added returns; have no newly completed bans.
 h=F(0)
 for ext in prefixes(a,b,2*r):
  arm=stem+ext
  w=opp[::-1]+'3'+arm; j=len(opp)+1
  for k in range(len(stem)+r):
   if arm[k]=='3':
    h=max(h,height(w,j+k))
 return h

def row(z,bulks):
 q,kind,u,v,a,b,c,d=z.split();q=F(q)
 assert kind in ('F','S','X','Y')
 lang='F' if kind in ('F','Y') else 'S'
 bans=RULES[lang];radius=2 if lang=='F' else 1
 assert all(p and set(p)<=set(DIG) for p in (u,v,a,b,c,d))
 # distinct infinite left tails, first differing return choice
 assert a[0]!=c[0]
 assert len(u) and len(v)
 # Direct complete finite guard; not just exceptional 131 centres
 guard=max(F(2)+2*J[1],bulks[lang],stem_check(u,a,c,v,radius,bans,q),stem_check(v,b,d,u,radius,bans,q))
 assert guard<q,(q,kind,guard)
 # Fix the first six copies of one paired return. The two independently
 # selected exact witnesses' left values lie in this one cylinder, so
 # every hybrid height differs from q by less than the noncentral margin.
 # (The graph/memory estimates do not impose this six-return prefix.)
 lo,hi=hull(u+a*6)
 assert hi-lo<q-guard

 # Original equation H(x,y)= n(x+y) -(a-3n), conjugated by stems.
 n=q.denominator;H=mm(mm(tr(matrix(u)),(0,n,n,3*n-q.numerator)),matrix(v))
 assert abs(det(H))==n*n
 for l,r in ((a,b),(c,d)):
  assert abs(det(matrix(l)))==abs(det(matrix(r)))==1
  G=mm(mm(tr(matrix(l)),H),matrix(r))
  assert G==H or G==tuple(-x for x in H)
 # Both positive branches contract J; concatenations preserve equation.
 # For quantitative sandwich splicing use a lower bound for the derivative
 # of the entire stem + k common return words:
 # diameter between two disjoint first digits >= gamma.
 x0,x1=sorted((int(a[0]),int(c[0])))
 gamma=hull(str(x0))[0]-hull(str(x1))[1]
 assert gamma>0
 U=matrix(u);A=matrix(a);C=matrix(c)
 stem_cost=U[2]+U[3]
 branch_cost=max(A[2]+A[3],C[2]+C[3])
 # Exact separation of the two complete first-return cylinders gives
 # a better lower bound than first-digit hulls alone.
 A0,A1=hull(a);C0,C1=hull(c)
 gamma=max(A0-C1,C0-A1)
 assert gamma>0
 # For positive CF matrices the top row is componentwise <= bottom.
 # Thus norm(w)=c+d is submultiplicative and min derivative on J >= 1/norm(w)^2.
 for G in (U,A,C):
  assert 0<=G[0]<=G[2] and 0<=G[1]<=G[3]
 assert stem_cost>0 and branch_cost>=2
 sample=(u,v,a,b,c,d,stem_cost,A[2]+A[3],C[2]+C[3],gamma)
 return q,kind,guard,sample

def quantitative(sample,n):
 u,v,a,b,c,d,U,A,C,gamma=sample
 eps=F(1,10**n)
 # Antichain: split any node with product of return costs R such
 # that gamma/(U*R)^2 > eps. Stop at all other nodes.
 bound=gamma/(eps*U*U)
 R=isqrt((bound.numerator-1)//bound.denominator)
 assert R*R<bound and (R+1)**2>=bound
 @lru_cache(maxsize=None)
 def count(r):
  if r<1:return 1
  return count(r//A)+count(r//C)
 states=count(R)
 # Memory obstruction: repeat either return pair as common prefix.
 # All crossing words of length up to shared left + shared right + 2
 # occur in an exact level-t witness, so ban length > that.
 candidates=[]
 for l,r in ((a,b),(c,d)):
  G=matrix(u);M=matrix(l);k=0;prev=None
  while gamma/((G[2]+G[3])**2)>eps:
   prev=(len(u)+len(v)+k*(len(l)+len(r))+3,k,l,r,G[2]+G[3])
   k+=1;G=mm(G,M)
  if prev:candidates.append(prev)
 mem=max(candidates,default=(0,0,'','',0))
 return dict(eps_power=n,states=states,split_product_bound=R,min_ban_length=mem[0],repeat=mem[1],repeat_pair=[mem[2],mem[3]],continuant=mem[4])


def main():
 path=Path(sys.argv[1])
 raw=gzip.decompress(path.read_bytes())
 data=raw.decode().splitlines()
 expected={F(i,j)for j in range(1,221)for i in range((41*j+9)//10,(113*j)//25+1)}
 bulks={x:bulk_check(2 if x=='F' else 1,b)for x,b in RULES.items()}
 padding={x:pads_check(b)for x,b in RULES.items()}
 assert set(RULES['F'])=={x[::-1]for x in RULES['F']}
 assert all(J[0]<=hull(x)[0] and hull(x)[1]<=J[1] for x in DIG)
 rec=[]
 for z in data:
  q,kind,guard,sample=row(z,bulks)
  assert q in expected
  expected.remove(q)
  rec.append((q,kind,guard,sample))
 assert not expected
 stats=dict(sha256=hashlib.sha256(raw).hexdigest(),rows=len(rec),kinds=dict(Counter(a[1]for a in rec)),bulk={a:str(b)for a,b in bulks.items()},min_margin=str(min(q-g for q,_,g,_ in rec)))
 samples=[]
 for q,kind,g,sample in rec:
  if F('4.29')<=q<=F('4.31189'):
   u,v,a,b,c,d,U,A,C,gamma=sample
   powers=[quantitative(sample,n)for n in (10,20,40,80)]
   samples.append(dict(q=str(q),lang=kind,guard=str(g),stem=[u,v],returns=[[a,b],[c,d]],stem_cost=U,return_costs=[A,C],gamma=str(gamma),powers=powers))
 stats["padding"]=padding
 stats["target_count"]=len(samples)
 stats["target_digest"]=hashlib.sha256(json.dumps(samples,sort_keys=True,separators=(",",":")).encode()).hexdigest()
 stats["max_states"]={str(n):list(max((x["powers"][i]["states"],x["q"]) for x in samples)) for i,n in enumerate((10,20,40,80))}
 stats["max_memory"]={str(n):list(max((x["powers"][i]["min_ban_length"],x["q"]) for x in samples)) for i,n in enumerate((10,20,40,80))}
 stats["examples"]=[x for x in samples if x["q"] in ("43/10","73/17","340/79")]
 if "--full" in sys.argv[2:]:stats["target_samples"]=samples
 print(json.dumps(stats,indent=2))
if __name__=='__main__':main()
