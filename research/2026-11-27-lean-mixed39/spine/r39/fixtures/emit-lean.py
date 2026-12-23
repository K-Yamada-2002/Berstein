"""Emit the R7 direct chart witness; Lean recomputes all proof arithmetic."""
import json,sys
from fractions import Fraction as Q
from pathlib import Path
def q(y):
    t=Q(y)
    return str(t.numerator) if t.denominator==1 else f'({t.numerator}/{t.denominator})'
def box(a):
    return '⟨'+', '.join(map(q,a))+'⟩'
def word(s):
    return '['+', '.join(['one','two','three'][int(d)-1] for d in s)+']'
def chart(d):
    L,H,R,S=d['boxes']
    def bits():
        return '['+', '.join('true' if b else 'false' for b in d['bits'])+']'
    return f'''  {{ arms := ⟨{word(d['l'])}, {word(d['r'])}⟩
    leftData := ({box(L)}, {box(H)})
    rightData := ({box(R)}, {box(S)})
    leftShape := {box(d['shape'][0])}
    rightShape := {box(d['shape'][1])}
    ratioBin := {box(d['cut'])}
    geometry := {d['g']}
    bin := {d['bin']}
    loType := {d['types'][0]}
    hiType := {d['types'][1]}
    bits := {bits()} }}'''
if __name__=='__main__':
    o=json.loads(Path(sys.argv[1]).read_text())
    assert o['complete']
    entries=[('root',o['root'])]+[(f'child{i}',d) for i,d in enumerate(o['chain'])]
    print('''import DirectChart

/-!
Literal dyadic fixtures extracted from the pinned R7 release. They are inputs
to the kernel-checked DirectChart computation, not asserted comparisons.
-/
namespace Berstein.R7Entry
open Berstein.DirectChart Berstein.GuardTree
''')
    for name,d in entries:print(f'def {name} : Chart :=\n{chart(d)}\n')
    print('def children : List Chart := ['+', '.join(n for n,_ in entries[1:])+']')
    print('end Berstein.R7Entry')
