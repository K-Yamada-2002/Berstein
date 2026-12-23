import re
from pathlib import Path
import sys
d=Path(__file__).resolve().parent
prev=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else d.parent/'ternary-annulus'
r=re.findall(r'⟨(\d+), (-?\d+), (\d+), (\d+)⟩', (prev/'TernaryAnnulusBits.lean').read_text())
arms=re.findall(r'\],(\d+)⟩',(prev/'TernaryAnnulusActualWords.lean').read_text())
assert len(r)==19 and len(arms)==38
rows=[]
for i,(g,k,j,b) in enumerate(map(lambda t:tuple(map(int,t)),r)):
 l,v=map(int,arms[2*i:2*i+2])
 assert l*30+v==g and ((g*281+k+140)*32+j)==b
 rows.append(f'  ⟨{l}, {v}, {k+140}, {j}, ({k}), {b}⟩')
out='def addresses : List Address := [\n'+',\n'.join(rows)+']'
base=(d/'AnnulusAddresses.base.lean').read_text()
assert base.count('-- ADDRESSES')==1
(d/'AnnulusAddresses.lean').write_text(base.replace('-- ADDRESSES',out))
