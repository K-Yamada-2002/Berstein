"""Finite ingredients for rigorous all-k formula of the single forbidden
pair around Hazel11's unique extremal word. Uses old suffix graph; the
independent active-prefix DP in chain-independent.py is a separate check
of every finite reported stage including the two-pair 47-local maximum.
"""
import json
from pathlib import Path
from fractions import Fraction as F
from collections import deque
from math import isqrt
from scan import graph
from sft_envelope import reverse
from finite_type import step
from exact_cap import periodic,outer,expression,equal
from language import cf_matrix
B=json.loads(Path('hazel-cap.json').read_text())['bans']
G=graph(B);R=reverse(G)
L='1123';RR='121123';P='1323'
DST=[('2','3132'),('12131133','1323'),('1333','1323'),('132213112','3132')]
def digits(w):return tuple(map(int,w))
def ep(w,t):return digits(w),digits(t)
def expr(w,t):return expression(ep(w,t))
def eq_from(A,s,H,t):
 q=deque([(frozenset(s),frozenset(t))]);seen=set(q)
 while q:
  a,b=q.popleft()
  for d in (1,2,3):
   u,v=step(A,a,d),step(H,b,d)
   assert bool(u)==bool(v)
   if u and (u,v)not in seen:seen.add((u,v));q.append((u,v))
 return len(seen)
def follow(H,s,w):
 for d in w:s=step(H,s,int(d));assert s
 return s
# q,qprev comparison for the two even CF stems.
lmat,rmat=cf_matrix(digits(L)),cf_matrix(digits(RR))
assert len(L)%2==len(RR)%2==0 and lmat[2]<rmat[2]and lmat[3]<rmat[3]
# Feasible max arms and full continuation language after the stems.
edges=[((2,1,1),3,(2,1,1,3)),((2,1),3,(2,1,3))]
langs=[]
for v,d,u in edges:
 lp,rp=(L,RR)if v==(2,1,1)else(RR,L)
 assert equal(periodic(R,v),ep(lp,P))and equal(periodic(G,u),ep(rp,P))
 langs.append(dict(edge=[str(v),d,str(u)],left_stem=lp,right_stem=rp,
  left_equiv=eq_from(R,follow(R,{v},lp),G,{(3,)}),
  right_equiv=eq_from(G,follow(G,{u},rp),G,{(3,)})))
# Only these two old edges can compete even with k=5.
reflo=3+outer(ep(L,P))[0]+outer(ep(RR+'2','3132'))[0]
strict=[]
for v,E in G.items():
 for d,S in E.items():
  for u in S:
   if(v,d,u)in edges:continue
   hi=d+outer(periodic(R,v))[1]+outer(periodic(G,u))[1]
   assert hi<reflo;strict.append((hi,v,d,u))
assert len(strict)==80
# Greedy alternate tail after last allowed mismatch. The maximal tail is
# periodic on the forward graph beginning at literal prefix state (3,).
s=(3,);branch=[]
def greedy_from(H,S,par):
 S=frozenset(S);seen={};word=[]
 while(S,par)not in seen:
  seen[S,par]=len(word)
  choices={d for v in S for d in H[v]};a=(min if par==0 else max)(choices)
  word.append(a);S=step(H,S,a);par^=1
 z=seen[S,par];return tuple(word[:z]),tuple(word[z:])
for i,(d,(D,T))in enumerate(zip(digits(P),DST)):
 opts=sorted(G[s],reverse=bool(i%2));assert opts[0]==d and len(opts)>1
 alt=opts[1];post=greedy_from(G,G[s][alt],(i+1)%2)
 p=(digits(P[:i])+(alt,)+post[0],post[1])
 assert equal(p,ep(D,T))
 branch.append(dict(phase=i,state=str(s),options=opts,alternative=alt,stem=D,period=T))
 s=next(iter(G[s][d]))
assert s==(3,)
# Across the entire candidate word, only the central old 9-letter bad core
# (offset -3) can occur. Every window of length <=9 of a run of r copies
# of a length-4 period lies in a pure periodic segment, at one seam, or
# at both seams when r<=2. r=3 covers all separate seam windows.
core='211312112';window_checks=[]
hazard=(L+P*6)[::-1]+'3'+RR+P*6
hazard_center=len(L+P*6)
old_core_occ=[(i-hazard_center,hazard[i:i+9])for i in range(len(hazard)-8)if hazard[i:i+9]in(core,core[::-1])]
assert old_core_occ==[(-3,core)] and all(w not in hazard for w in B)
for e,(D,T) in enumerate(DST,1):
 for r in range(4):
  l=L+P*6;rr=RR+P*r+D+T*6;z=l[::-1]+'3'+rr;center=len(l)
  for b in B:assert b not in z
  occ=[(i-center,z[i:i+9])for i in range(len(z)-8)if z[i:i+9]in(core,core[::-1])]
  assert occ==[(-3,core)],(e,r,occ)
  window_checks.append(dict(e=e,r=r,core_occurrences=occ,old_bans_absent=True))
# For k=m+4, cap_k=3+F_L(z)+F_R(F_P^r(v_e)).
# Evaluate exactly in Q(sqrt(10)), and compare to previously independently
# verified finite chain, as well as the first unsafe single-pair case.
chain={r['length']:r for r in map(json.loads,Path('chain.jsonl').read_text().splitlines())if r['type']=='max-candidate'}
cut=F('4.3118997824499431300111733')
hazel=expr(L,P),expr(RR,P)
assert hazel[0][2]==hazel[1][2]==10
def expr_cap(k):
 m=k-4;r,e=divmod(m-1,4);D,T=DST[e]
 a,b,c=expr(RR+P*r+D,T);assert c==10
 return 3+hazel[0][0]+a,hazel[0][1]+b
def radical_sign(a,b):
 if not b:return (a>0)-(a<0)
 if not a:return (b>0)-(b<0)
 if a*b>0:return (a>0)-(a<0)
 z=a*a-10*b*b;assert z
 return ((a>0)-(a<0))if z>0 else ((b>0)-(b<0))
def exact_bounds(a,b,d=10,precision=100):
 scale=10**precision;v=isqrt(d*scale*scale);l,h=F(v,scale),F(v+1,scale)
 return min(a+b*l,a+b*h),max(a+b*l,a+b*h)
values=[]
C=(3+hazel[0][0]+hazel[1][0],hazel[0][1]+hazel[1][1])
assert C==(F(13369,2769),F(-452,2769))
for k in range(5,26):
 a,b=expr_cap(k);n=2*k+3;dl,dh=exact_bounds(C[0]-a,C[1]-b)
 tl,th=exact_bounds(a-cut,b)
 assert radical_sign(C[0]-a,C[1]-b)>0
 if n in chain and n<=45:
  z=chain[n]['exact']['exact'];assert (a,b)==(F(z[0]),F(z[1][0]))and z[1][1]==10
 safe=radical_sign(a-cut,b)<0
 assert safe==(k<=21)
 values.append(dict(length=n,k=k,r=(k-5)//4,e=(k-5)%4+1,cap=[str(a),str(b),10],deficit=[str(C[0]-a),str(C[1]-b),10],deficit_lower=str(dl),deficit_upper=str(dh),cutoff_difference_lower=str(tl),cutoff_difference_upper=str(th),cutoff_difference=float(tl),safe=safe))
# At n=47 the two unsafe context orbits have concrete distinct maxima.
# The unmodified hazard and the single-pair optimum exhibit them.
L0=L+P*20;R0=RR+P*20;k=22
m=k-4;r,e=divmod(m-1,4);D,T=DST[e];V=RR+P*r+D+T*20
U=L0[:k][::-1]+'3'+R0[:k+2];A=L0[:k][::-1]+'3'+V[:k+2]
canon=lambda w:min(w,w[::-1])
stage=chain[47]
c=next(t for t in map(json.loads,Path('chain.jsonl').read_text().splitlines())if t['type']=='start' and t['length']==47)['contexts']
assert {c[i]for i in stage['bad']}=={canon(U),canon(A)}
# Every variant's unique old core is central; both words therefore satisfy
# their respective singleton-context language globally. For k=22 the
# variant attains C_22, the hazard attains C. Both strictly exceed cut.
assert radical_sign(C[0]-cut,C[1])>0
d0,d1=expr_cap(22);assert radical_sign(d0-cut,d1)>0
x=max(strict)
print(json.dumps(dict(old_states=len(G),old_edges=len(strict)+len(edges),strict_edge_count=len(strict),max_nonextremal_upper=str(x[0]),max_nonextremal_dec=float(x[0]),equal_languages=langs,left_matrix=lmat,right_matrix=rmat,phase_branches=branch,window_checks=window_checks,old_core_occurrence=old_core_occ,tail_fixed_point=['-4/3','2/3',10],variant_expr=[list(map(str,expr(d,t)))for d,t in DST],values=values,unsafe47=dict(hazard_context=canon(U),variant_context=canon(A),hazel_cap=[str(C[0]),str(C[1]),10],single_pair_cap=[str(d0),str(d1),10])),indent=2))
