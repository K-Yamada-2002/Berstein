"""Independent classification of symmetric local extensions S6⊆Y⊆F4.
No repository arithmetic used. Fix max length <=7."""
from fractions import Fraction as F
from audit_six import A,F4,F6,words,legal,graph,cf_box,matrix_value,periodic_legal
import json
F5=F4|{'1311131'}
S=F6
W={w for w in words(7) if legal(w,F4) and not legal(w,S)}
orbits=sorted({min(w,w[::-1]) for w in W})
assert orbits==['1131113','1311131','1311132','1311133']
def bans(mask):return F4|{x for j,w in enumerate(orbits) if mask>>j&1 for x in (w,w[::-1])}
# Every F-legal occurrence of 131113 must be preceded by 1
# (other predecessors are ruled out by 2131 or 3131).
assert [d for d in A if legal(d+'131113',F4)]==['1']
# This proves equality of language mask1 and S6. Mask14
# simply forbids all possible right continuations (1,2,3).
assert all(not legal('131113'+d,bans(14)) for d in A)
# Masks not forbidding either orbit 0 or orbit 1 retain periodic3111.
assert periodic_legal('3111',bans(12))
# Every mask without orbit 0 and not mask14 is subset of 6,10,12.
unsafe27={n for n in range(16) if not n&1 and n!=14}
assert unsafe27=={n for n in range(16) if any(n&m==n for m in (6,10,12))}
def actual_witness(mask,stem,period):
 B=bans(mask)
 s=stem+period*30
 # finite test with more than max ban length in both periodic tails
 assert legal(s[::-1]+'3'+s,B)
 l,h=cf_box(s)
 assert 3+2*l>F('4.275')
 return {'mask':mask,'stem':stem,'period':period,'lower':str(3+2*l)}
w=[actual_witness(6,'11133313','2313'),actual_witness(10,'111323','1323'),actual_witness(12,'111','3111')]
# Raw length-6 states and exact max of five-word background.
states,edges=graph(F5,6)
def extremum(w):
 while len(w)<66:
  d=max(edges[w[-6:]]) if len(w)%2 else min(edges[w[-6:]])
  w+=d
 return cf_box(w)
ends={s:extremum(s) for s in states}
score=[]
for l in sorted(states):
 for r in sorted(states):
  if legal(l[::-1]+'3'+r,F5):
   a,b=ends[l];c,d=ends[r];score.append((3+a+c,3+b+d,l,r))
best=max(x[0] for x in score)
winners=[(l,r)for a,b,l,r in score if b>=best]
assert winners==[('111323','111323')],winners
seq='111323'; seen={}
while (seq[-6:],len(seq)%2) not in seen:
 seen[(seq[-6:],len(seq)%2)]=len(seq)
 seq+=max(edges[seq[-6:]]) if len(seq)%2 else min(edges[seq[-6:]])
k=seen[(seq[-6:],len(seq)%2)]
stem,period=seq[:k],seq[k:]
a,b=matrix_value(stem,period,10)
assert 3+2*a==F(16,3) and 2*b==F(-1,3)
assert (16-3*F('4.28'))**2<10 and 16-3*F('4.28')>0
assert (16-3*F('4.27'))**2>10
print(json.dumps(dict(orbits=orbits,exact_maximum='(16-sqrt(10))/3',states=len(states),pairs=len(score),winners=winners,stem=stem,period=period,witnesses=w,strict_maximal_language_428=2,strict_maximal_language_427='S6 (equivalent masks 1,14)'),indent=2))
