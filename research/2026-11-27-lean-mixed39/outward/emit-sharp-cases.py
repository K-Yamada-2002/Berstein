"""Propose radius-18 tree data; Lean checks all branches and only the
two explicitly listed exceptional bulk pairs may be discarded."""
from fractions import Fraction as F
from functools import cache
from pathlib import Path
W=['1313','3131','21312','311131213','312131113','131212131','3121213','13111312121213']
V=[w[::-1] for w in W]
E={('121212131113231322','111312121212131113'),
   ('121212131113231323','111312121212131113')}
fixed={-i:d for i,d in enumerate('11133',1)}|{i:d for i,d in enumerate('12132',1)}|{0:'3'}
R=18
T=F(5466845879195051613,1250000000000000000)

def legal(w,B):return all(b not in w for b in B)

@cache
def box(w):
 x,y=F(1,4),F(4,5)
 for d in reversed(w):x,y=1/(int(d)+y),1/(int(d)+x)
 return x,y

def bad(l,r,k,refl):
 w=l[::-1]+'3'+r
 if k is None:
  return not legal(w,V if refl else W) or (r,l) in E if refl else not legal(w,W) or (l,r) in E
 j=k-len(l);i=-j
 if any(fixed.get(j+n,d)!=d for n,d in enumerate(w)):return True
 if i<0:return not legal(w,W)
 if i>=len(w):return not legal(w,V)
 return not legal(w[:i],V) or not legal(w[i+1:],W)

def tree(l,r,k,refl):
 x,y=box(l);u,v=box(r)
 if bad(l,r,k,refl) or 3+y+v<=T:return '.'
 assert len(l)<R or len(r)<R,(l,r,k,refl)
 if len(r)==R or len(l)<R and y-x>=v-u:
  return 'L'+''.join(tree(l+d,r,k,refl) for d in '123')
 return 'R'+''.join(tree(l,r+d,k,refl) for d in '123')

print('import OutwardSharpTree\nnamespace Berstein.OutwardGuard\nset_option maxRecDepth 8000\nset_option maxHeartbeats 0')
for refl,k in [(False,None),(True,None)]+[(False,i) for i in range(-R,R+1) if i]:
 name=('minus' if refl else 'plus')+'Bulk' if k is None else f'p{k}' if k>0 else f'm{-k}'
 b='(bulkBad '+str(refl).lower()+')' if k is None else f'(reject profile (some ({k})))'
 print(f'def sharpTree_{name} : String := "{tree("","",k,refl)}"')
 print(f'theorem sharpCase_{name} : validate {b} sharpTree_{name} = true := by decide +kernel')
print('#print axioms sharpCase_plusBulk\n#print axioms sharpCase_minusBulk\nend Berstein.OutwardGuard')
