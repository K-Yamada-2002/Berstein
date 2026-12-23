"""Emit the actual published physical chart family for guarded profiles."""
from pathlib import Path
import runpy,json,sys
from direct_cert import *
D=Path(sys.argv[1])
S=Path(sys.argv[2])
old=runpy.run_path(str(Path(__file__).with_name('emit-lean.py')))
chart,box=old['chart'],old['box']
n,lo,pairs,ext,sides,calc,data,bits=source(D)
e=json.loads((S/'original-chain.json').read_text())
gu=json.loads((S/'coarse-guards.json').read_text())
keys=list(gu['guards'])
cap=Q(gu['rational_cap'])
upper=Q(e['chain'][0][1])
print('''import R43Ready

namespace Berstein.R43Guard
open Berstein.RootBridge Berstein.DirectChart Berstein.GuardTree Berstein.GuardedFamily
''')
index=[]
for i,(p,q,l,r,g,k,a,offset,b) in enumerate(reversed(e['chain'])):
    if Q(q)<cap: continue
    p=max(Q(p),cap)
    j=keys.index(gu['assignment'][l+'/'+r])
    assert offset==(g*281+k-lo)*32+a
    details=data(l,r,g,k-lo,a,b)
    X,Y,_,bins,_=calc(l,r,g)
    assert k-lo in bins and interp(X[1],Y[1],Q(a,32))<=p<=Q(q)<=interp(X[0],Y[0],Q(b+1,32))
    print(f'def chart{i} : Chart :=\n{chart(details)}')
    print(f'def root{i} : RootBand := ⟨chart{i}, {box((p,q))}⟩')
    print(f'def graft{i} : Graft := ⟨profileOf .c{j}, root{i}⟩\n')
    index.append((i,j))
print(f'def span : QBounds := {box((cap,upper))}')
print('def roots : List Graft := ['+', '.join(f'graft{i}' for i,_ in index)+']')
print('theorem proofs (b : Graft) (hb : b ∈ roots) : Ready b.profile := by')
print('  simp [roots] at hb')
print('  rcases hb with '+ ' | '.join('rfl' for _ in index))
for _,j in index: print(f'  · exact readyOf .c{j}')
print('end Berstein.R43Guard')
