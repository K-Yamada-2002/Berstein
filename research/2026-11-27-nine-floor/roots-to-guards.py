"""Exact smallest left endpoint for each root up to reversal."""
from fractions import Fraction
from pathlib import Path
import json,sys
rows=json.loads(Path(sys.argv[1]).read_text())['chain']
D={}
for lo,hi,l,r,*_ in rows:
    k=tuple(sorted((l,r)))
    z=Fraction(lo)
    D[k]=min(z,D.get(k,z))
for (l,r),q in sorted(D.items()):
    print(l,r,f'{q.numerator}/{q.denominator}')
