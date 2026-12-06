"""Emit all-branches tree data; checker independently validates every leaf."""
from fractions import Fraction as F
from functools import cache
from pathlib import Path
import json
W=['1313','3131','21312','311131213','312131113','131212131','3121213','13111312121213']
V=[w[::-1]for w in W]; a,b='11133','12132';T=F('4.37347670336')
def valid(w,Q):return all(q not in w for q in Q)
fixed={-i:d for i,d in enumerate(a,1)}|{i:d for i,d in enumerate(b,1)}|{0:'3'}
@cache
def box(w):
 x,y=F(1,4),F(4,5)
 for d in reversed(w):x,y=1/(int(d)+y),1/(int(d)+x)
 return x,y
def impossible(l,r,k,B):
 w=l[::-1]+'3'+r
 if k is None:return not valid(w,B)
 start=k-len(l);z=-start
 if any(fixed.get(start+i,d)!=d for i,d in enumerate(w)):return True
 if z<0:return not valid(w,W)
 if z>=len(w):return not valid(w,V)
 return not valid(w[:z],V) or not valid(w[z+1:],W)
def tree(l,r,k,B):
 x,y=box(l);u,v=box(r)
 if impossible(l,r,k,B) or 3+y+v<=T:return '.'
 assert len(l)<20 or len(r)<20,(l,r,k)
 if len(r)==20 or len(l)<20 and y-x>=v-u:return 'L'+''.join(tree(l+d,r,k,B)for d in '123')
 return 'R'+''.join(tree(l,r+d,k,B)for d in '123')
rows=[('plusBulk','none',W,'profile'),('minusBulk','none',V,'(reversed profile)')]+[(f'm{-j}'if j<0 else f'p{j}',f'(some ({j}))',W,'profile') for j in range(-20,21) if j]
def ls(w):return '['+','.join(w)+']'
p=['import OutwardGuard','namespace Berstein.OutwardGuard','open Berstein.GuardCases','set_option maxRecDepth 6000','set_option maxHeartbeats 0',
 f'def profile : Profile := ⟨{ls(a)}, {ls(b)}, [{",".join(ls(z)for z in W)}], {T.numerator}/{T.denominator}⟩']
Path('Cases.json').write_text(json.dumps([dict(tag=t,ctr=c,profile=pf,encoded=tree('','',None if c=='none'else int(c[7:-2]),B))for t,c,B,pf in rows],indent=2)+'\n')
for z in json.load(open('Cases.json')):
 tag,zarg,q,t=z['tag'],z['ctr'],z['profile'],z['encoded']
 p+=[f'def tree_{tag} : String := "{t}"',
     f'theorem case_{tag} : checked {q} 20 {zarg} tree_{tag} = true := by decide +kernel',
     f'#print axioms case_{tag}']
p+=['end Berstein.OutwardGuard','']
Path('OutwardCases.lean').write_text('\n'.join(p))
