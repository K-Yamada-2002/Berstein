from pathlib import Path
from fractions import Fraction as Q
from itertools import groupby
from direct_cert import source,interp
from sys import argv
import json
from runpy import run_path
d=Path(argv[1]); old=Path(argv[2]); helpers=run_path(str(Path(__file__).parent/'five-fixture'/'emit-lean.py'))
box,chart=helpers['box'],helpers['chart']
n,lo,_,_,_,calc,data,bits=source(d)
assert (n,lo)==(18,-140)
chains=[json.loads((old/f).read_text()) for f in ['chain-lower.json','chain-sqrt.json']]
q=10**14
assert all(c['denominator']==q for c in chains)
target=(Q(chains[1]['edge'],q),Q('4.50929088'))
seam=Q(chains[0]['seam'],q)
assert chains[0]['edge']==chains[1]['seam']
out=['import Short313Wide','namespace Berstein.Short313Roots',
    'open Berstein.RootBridge Berstein.DirectChart Berstein.GuardTree Berstein.GuardedFamily',
    'open Berstein.GuardCases Berstein.TernaryAnnulus.WideRoot','def profile : Profile := ⟨[], [], [[3,1,3]], 447213595499959/100000000000000⟩']
B=[]
def row(l,r,g,k,a,b,p0,p1):
    ch=data(l,r,g,k-lo,a-1,b)
    # Chart bits describe the width-1 envelope knots. Actual adoption
    # is separately checked on the native width-2 types below.
    ch['bits']=[int(a-1<=j<=b) for j in range(32)]
    A,U,R,ks,_=calc(l,r,g)
    assert k-lo in ks or (l==r and g//n==g%n and ch['cut'][0]<=1<=ch['cut'][1])
    assert all(bits(g,k-lo)[a:b+1])
    p,q=max(p0,interp(A[1],U[1],Q(a-1,32))),min(p1,interp(A[0],U[0],Q(b+1,32)))
    assert p<=q
    j=len(B)
    out.extend([f'def chart{j} : Chart :=\n{chart(ch)}',f'def root{j} : RootBand := ⟨chart{j}, {box((p,q))}⟩'])
    ts=','.join(str(j) for j in range(a,b+1))
    out.append(f'def wide{j} : WideGraft := ⟨root{j}, [{ts}]⟩')
    B.append((p,q))
L,R='1211','1311'
md=json.loads((d/'candidate.json').read_text())
g,k=divmod(md['root'],281); k+=lo
assert k==md['root_bin']
ab=[]
for k1,it in groupby(range(32),key=lambda j:bool(bits(g,k-lo)[j])):
    js=list(it)
    if not k1:continue
    a,b=js[0],js[-1]
    X,Y,*_=calc(L,R,g)
    if interp(X[1],Y[1],Q(a-1,32))<=seam and interp(X[0],Y[0],Q(b+1,32))>=target[1]:
        ab.append((a,b))
assert len(ab)==1,ab
row(L,R,g,k,*ab[0],seam,target[1])
for c in chains:
    for x in c['chain']:
        assert x['use']==x['normal']
        row(x['a'],x['b'],x['g'],x['k'],x['type'],x['type'],Q(x['l'],q),Q(x['r'],q))
span=target[0]
for l,r in sorted(B):
    assert l<=span,(l-span,float(l),float(span))
    span=max(span,r)
assert span==target[1]
out += ['def span : QBounds := '+box(target),
        'def roots : List WideGraft := ['+
            ','.join(f'wide{i}' for i in range(len(B)-1,-1,-1))+']',
        'end Berstein.Short313Roots']
print('\n'.join(out))
