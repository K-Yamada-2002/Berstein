"""Independent audit with Fraction, literal strings and no search imports.

A line (left, right, low/high) names an attained sum of two infinite greedy
extrema. Bracket it by appending 72 greedy digits and mapping [1/4,4/5].
Start with the proof obligation for the referenced guarded root, not an
acceptance claim about arbitrarily chosen words or numerical masks.
"""
from fractions import Fraction as Q
from functools import cache
import hashlib,json,os,sys
from pathlib import Path

D=Path(__file__).resolve().parent
B=tuple(json.loads(Path(os.environ.get('CORRIDOR_BANS',D/'ridge.json')).read_text())['bans'])
assert len(B) in (5,17) and set(B)=={b[::-1] for b in B}
J=Q(1,4),Q(4,5)
assert all(J[0]<=1/(d+x)<=J[1] for d in (1,2,3) for x in J)
assert all(1/(d+1+J[0])<1/(d+J[1]) for d in (1,2))
W=Q('4.34369025529755'), Q('4.34369025529785')
A="1221111","1113211"
BAD="1221111331111","11132113231111"

@cache
def legal(w):
 return all(b not in w for b in B)

# The ban automaton of longest proper suffix uses at most 9 digits.
# A legal next digit in every proper-prefix state gives the infinite greedy paths.
MEM=max(map(len,B))-1
assert MEM<=9
assert all(any(legal(p+d) for d in '123') for p in {b[:i] for b in B for i in range(len(b))})

@cache
def suffix(w,ismin):
 v=''
 for j in range(72):
  allowed=[d for d in '123' if legal(w+d)]
  if not allowed:raise ValueError('dead prefix')
  d=allowed[-1] if ismin==(j%2==0) else allowed[0]
  v+=d; w=(w+d)[-MEM:]
 return v

@cache
def bound(w,e):
 if not legal(w) or any(d not in '123' for d in w):raise ValueError('illegal word')
 tail=suffix(w[-MEM:],(len(w)%2==0)==(e==0))
 a,b,c,d=1,0,0,1
 for v in w+tail:
  j=int(v);a,b,c,d=b,a+j*b,d,c+j*d
 x,y=sorted((a*z+b)/(c*z+d) for z in J)
 return x,y

def verify(path,eps,control,macro=None):
 bins=[]
 for line in path.read_text().splitlines():
  l,r,e=line.split()
  if not (l.startswith(A[0]) and r.startswith(A[1])):raise ValueError('wrong root')
  if macro and not (l.startswith(macro[0]) and r.startswith(macro[1])):raise ValueError('wrong donor')
  if l.startswith(BAD[0]) and r.startswith(BAD[1]):raise ValueError('uses the excluded branch')
  if e not in ('0','1'):raise ValueError('wrong endpoint selector')
  endpoint=int(e);a,b=bound(l,endpoint);c,d=bound(r,endpoint)
  bins.append((3+b+d-eps,3+a+c+eps))
  if not bins[-1][0]<=bins[-1][1]:raise ValueError('outward precision inadequate')
 if control:bins=bins[:max(1,len(bins)//2)]
 top=W[0]
 for l,r in sorted(bins):
  if l>top:break
  top=max(top,r)
 if top<W[1]:raise ValueError('witness-neighborhood cover fails')
 return len(bins)

if __name__=='__main__':
 p=Path(sys.argv[1]);eps=Q(sys.argv[2]);assert Q(0)<eps<Q('1e-13')
 macro=("1221111332322","1113211322323") if '--single-donor' in sys.argv[3:] else None
 n=verify(p,eps,'--truncate' in sys.argv[3:],macro)
 print(n,'attained endpoints; SHA256',hashlib.sha256(p.read_bytes()).hexdigest())
