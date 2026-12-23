"""Convert proposed descriptors to the Lean reader's compact text input."""
from pathlib import Path
from fractions import Fraction as F
import sys,json
d=Path(sys.argv[1])
A=json.loads((d/'periodic-labels.json').read_text())
S=json.loads((d/'shape-tags.json').read_text())
I=json.loads((d/'candidate.json').read_text())
def word(w): return w or '-'
def ratio(q):
    f=F(q)
    return f'{f.numerator} {f.denominator}'
def line(seq):print(' '.join(map(str,seq)))
print('TERNARY_ATLAS_V1')
print(len(A['labelPool']))
for p,c in A['labelPool']:print(word(p),word(c))
print(len(A['states']))
for x,(a,b) in zip(A['states'],S['shapes'],strict=True):
    ln=[word(x['summary']),ratio(a),ratio(b),len(x['labels'])]
    ln.extend(i for i,n in x['labels'])
    line(ln)
print(len([''.join(map(str,x)) for x in I['extensions']]))
line(map(word,[''.join(map(str,x)) for x in I['extensions']]))
print(max(map(int,S['tags']))+1)
for i in range(max(map(int,S['tags']))+1):line(S['tags'].get(str(i),['none']))
