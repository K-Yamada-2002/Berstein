"""Emit #53 physical entry for independent Lean checking."""
from pathlib import Path
import sys,runpy
from direct_cert import *
D=Path(sys.argv[1])
old=runpy.run_path(str(Path(__file__).with_name('emit-lean.py')))
chart,box=old['chart'],old['box']
n,lo,pairs,ext,sides,calc,data,bits=source(D)
E=json.loads((D/'entry.json').read_text())
print('''import RootBridge

namespace Berstein.OutwardSecondRootData
open Berstein.RootBridge Berstein.DirectChart Berstein.GuardTree
''')
for i,(p,q,l,r,g,k,a,offset,b) in enumerate(E['chain']):
    assert offset==(g*281+k-lo)*32+a
    details=data(l,r,g,k-lo,a,b)
    X,Y,_,bins,_=calc(l,r,g)
    assert k-lo in bins
    assert interp(X[1],Y[1],Q(a,32))<=Q(p)<=Q(q)<=interp(X[0],Y[0],Q(b+1,32))
    print(f'def chart{i} : Chart :=\n{chart(details)}')
    print(f'def root{i} : RootBand := ⟨chart{i}, {box((p,q))}⟩\n')
print(f'def span : QBounds := {box((E["guard_floor"],E["upper"]))}')
print('def roots : List RootBand := ['+', '.join(f'root{i}' for i in reversed(range(len(E['chain']))))+']')
print('end Berstein.OutwardSecondRootData')
