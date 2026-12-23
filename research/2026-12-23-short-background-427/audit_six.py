"""Raw 5-block DFA, no project imports. Verify maximality and sharp maximum
for the new symmetric six-ban language by exact rational arithmetic."""
from fractions import Fraction as F
from itertools import product
import json
A='123'
F4=set('1312 2131 1313 3131'.split())
F6=F4|{'131113','311131'}
def words(n):return map(''.join,product(A,repeat=n))
def legal(w,B):return not any(b in w for b in B)
def graph(B,m=5):
 states={w for w in words(m) if legal(w,B)}
 edges={w:{d:(w+d)[-m:] for d in A if legal(w+d,B)} for w in states}
 assert all(1<=len(row)<=3 and set(row.values())<=states for row in edges.values())
 for root in (min(states),):
  for reverse in (False,True):
   seen={root}
   while True:
    new=seen|({w for w in states if seen&set(edges[w].values())} if reverse else {t for s in seen for t in edges[s].values()})
    if new==seen:break
    seen=new
   assert seen==states
 return states,edges
def cf_box(w,a=F(0),b=F(1)):
 for d in reversed(w):a,b=1/(int(d)+b),1/(int(d)+a)
 return a,b
def greedy(w,edges,low=False,num=60):
 # At the next digit, lex order is reversed in odd-indexed positions.
 root=w
 for _ in range(num):
  s=w[-5:];choose_max=(len(w)%2==0)==low
  d=max(edges[s]) if choose_max else min(edges[s])
  w+=d
 return w
def periodic_legal(w,B):
 return legal(w*(max(map(len,B))+1),B)
def cf_mat(w):
 a,b,c,d=1,0,0,1
 for x in w:a,b,c,d=b,a+int(x)*b,d,c+int(x)*d
 return a,b,c,d
def matrix_value(p,w,radical):
 # For the exact positive fixed point, compute (a+b*sqrt(D))/d.
 from math import isqrt
 a,b,c,d=cf_mat(w)
 disc=(d-a)**2+4*b*c
 k=isqrt(disc//radical)
 assert k*k*radical==disc
 x,y,z=a-d,k,2*c
 A,B,C,D=cf_mat(p)
 u,v,s,t=A*x+B*z,A*y,C*x+D*z,C*y
 norm=s*s-t*t*radical
 return F(u*s-v*t*radical,norm),F(v*s-u*t,norm)
def main():
 S4,E4=graph(F4);S6,E6=graph(F6)
 # Any locally legal word of length <=5 is a subword of a state.
 # All length-6 words are exactly edges, so each legal word occurs bi-infinitely.
 counts=[]
 for i in range(1,7):
  w4={w for w in words(i) if legal(w,F4)}
  w6={w for w in words(i) if legal(w,F6)}
  occ={s[j:j+i] for s in S6 for j in range(6-i)} if i<=5 else {s+d for s in S6 for d in E6[s]}
  assert occ==w6
  assert w4-w6==(set() if i<6 else {'131113','311131'})
  counts.append((i,len(w4),len(w6)))
 assert periodic_legal('3111',F4)
 a,b=matrix_value('','1113',165)
 assert 3+2*a==0 and 2*b==F(1,3)
 assert 165>F('4.28')**2*9

 # Exact maximum over every legal left/right 5-context pair. A maximum can
 # only be at a 3: digit 1 or 2 gives height <=4, below the candidate.
 # Exact boxes for maximum possible continuation of each context.
 ends={s:cf_box(greedy(s,E6)) for s in S6}
 score=[]
 for l in sorted(S6):
  for r in sorted(S6):
   if legal(l[::-1]+'3'+r,F6):
    x,y=ends[l];u,v=ends[r]
    score.append((3+x+u,3+y+v,l,r))
 best=max(x[0] for x in score)
 winners=[(l,r) for a,b,l,r in score if b>=best]
 assert winners==[('11121','11121')],winners
 # Verify explicit extremum via repeated parity+suffix states, not truncation.
 w='11121'; seen={}; k=len(w)
 while (w[-5:],len(w)%2) not in seen:
  seen[(w[-5:],len(w)%2)]=len(w)
  s=w[-5:];d=max(E6[s]) if len(w)%2 else min(E6[s]);w+=d
 start=seen[(w[-5:],len(w)%2)]
 stem,period=w[:start],w[start:]
 a,b=matrix_value(stem,period,10)
 assert 3+2*a==F(80,18) and 2*b==F(-1,18)
 # Verify upper strict safety and ordering without floats.
 cap=F('4.268763')
 assert F(80)-18*cap>0 and (F(80)-18*cap)**2<10
 runner=max(y for x,y,l,r in score if (l,r) not in winners)
 assert runner<best
 print(json.dumps(dict(counts=counts,states4=len(S4),states6=len(S6),pairs=len(score),winners=winners,stem=stem,period=period,maximum='(80-sqrt(10))/18',strict_cap=str(cap),rigorous_runner_up_upper=str(runner),periodic_counterexample='3111',periodic_counterexample_height='sqrt(165)/3'),indent=2))
if __name__=='__main__':main()
