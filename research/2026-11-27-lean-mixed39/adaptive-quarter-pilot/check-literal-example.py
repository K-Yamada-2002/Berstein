"""Independent rational replay for a single interior point of the Lean row.
Given the pinned row export, it brackets the infinite CFs with 90 digits,
selects the actual quarter and finds a covering child with a stored byte mask.
The Lean theorem is stronger: it covers every point of this physical atom.
"""
from fractions import Fraction as F
import hashlib
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent
def numbers(s):
    return [int(x) for x in re.findall(r'\d+', s)]
def table(path, head, tail, regex, convert):
    s = (ROOT/path).read_text().split(head,1)[1].split(tail,1)[0]
    return {int(i): convert(*args) for i,*args in re.findall(regex, s)}
tails=table('AdaptiveTailPrefix.lean','def tailDigits','def tailWord',
    r'\| (\d+) => some \{ pre := (\[[^\]]*\]), period := (\[[^\]]*\])',
    lambda pre,per:(numbers(pre),numbers(per)))
moves=table('AdaptiveTransportData.lean','def sampleMoves','theorem',
    r'\| (\d+) => \((\d+), (\d+)\)', lambda a,b:(int(a),int(b)))
words=table('AdaptivePhysicalSample.lean','def moveDigits','def wordMatrix',
    r'\| (\d+) => some (\[[^\]]*\])', numbers)
children=table('AdaptiveDerivative.lean','def derivMove','noncomputable',
    r'\| (\d+) => some .*?pre := (\[[^\]]*\]), period := (\[[^\]]*\])',
    lambda pre,per:(numbers(pre),numbers(per)))
def point(x): return F(x),F(x)
def box(*xs): return min(xs),max(xs)
def add(x,y): return x[0]+y[0],x[1]+y[1]
def sub(x,y): return x[0]-y[1],x[1]-y[0]
def mul(x,y): return box(*(a*b for a in x for b in y))
def div(x,y):
    assert y[0]>0
    return mul(x,(1/y[1],1/y[0]))
def sq(x): return mul(x,x)
def matrix(w):
    a,b,c,d=1,0,0,1
    for z in w: a,b,c,d=b,a+z*b,d,c+z*d
    return a,b,c,d
def tail(desc):
    pre,repeat=desc
    a,b,c,d=matrix((pre+repeat*90)[:90])
    return box(*((a*x+b)/(c*x+d) for x in (F(1,4),F(4,5))))
# This independent replay pins the two literal paths rather than parsing
# all their definitions. The rational theorem in Lean checks the paths.
L=[1]*5+[3,2,1,1,1,1,1]
R=[1]*5+[3,1,1,1,2,1,1,1,1]
base=tail(tails[0])
def den(w,x):
    _,_,c,d=matrix(w)
    return add(mul(point(c),x),point(d))
ratio=sq(div(den(L,base),den(R,base)))
def coord(w,t):
    _,_,c,d=matrix(w)
    r=point(F(c,d))
    x=tail(tails[t])
    return mul(sub(x,base),div(add(point(1),mul(r,base)),add(point(1),mul(r,x))))
def ev(l,r,k):
    def lerp(w,i):
        u,v=moves[i]
        return add(mul(point(F(64-k,64)),coord(w,u)),mul(point(F(k,64)),coord(w,v)))
    return add(lerp(L,l),mul(ratio,lerp(R,r)))
def strictly_inside(x,k):
    return F(509,500)**k < x[0]**4 < x[1]**4 < F(509,500)**(k+1)
target=mul(point(F(1,2)),add(ev(0,0,28),ev(0,0,29)))
assert ev(0,0,28)[1] < target[0] < target[1] < ev(0,0,29)[0]
pieces={}
for line in (ROOT/'witness.txt').read_text().splitlines():
    op,*v=line.split()
    v=list(map(int,v))
    if op=='piece':
        k=v[0];pieces[k]=[]
    elif op=='hop':
        pieces[k].append(v)
(k,)=tuple(k for k in pieces if strictly_inside(ratio,k))
data=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(data).hexdigest()=='5e338a54e0e8fb5a148b8cb323462ed0937227a20dc3397fbb5150da1b38182a'
found=[]
for h in pieces[k]:
    pid,l,r,_,lg,rg,_,_,_,_,a,b,j,v,*_=h
    dx,dy=(sq(div(den(w,base),den(w+words[i],tail(children[i]))))
        for w,i in ((L,l),(R,r)))
    new=mul(ratio,div(dy,dx))
    if not ev(l,r,j)[1]<target[0]<target[1]<ev(l,r,v)[0]:
        continue
    for m in range(a,b+1):
        if F(509,500)**m < new[0] < new[1] < F(509,500)**(m+1):
            g,hh,q=(lg,rg,m) if m<0 else (rg,lg,-1-m)
            off=8*((g*56+hh)*155+155+q)
            mask=int.from_bytes(data[off:off+8],'little')
            assert all((mask>>t)&1 for t in range(j,v))
            found.append((pid,lg,rg,m,j,v,off))
assert found
print('anchor ratio', float(ratio[0]), 'quarter',k,
      'parent atom width', float(sub(ev(0,0,29),ev(0,0,28))[0]))
print('midpoint child witnesses (pair, left, right, bin, first, stop, byte):', found)
