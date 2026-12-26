#!/usr/bin/env python3
import json
from fractions import Fraction as F
from pathlib import Path
p=Path(__file__).resolve().parent
for name in ('410','416','427'):
 a=json.load(open(p/f'period{name}-audit.json'));b=json.load(open(p/f'period{name}-matrix.json'))
 assert a['period']==b['period'] and a['all_positions']==b['all_positions']==len(a['period'])
 assert F(a['cap_lo'])<=F(b['cap_lo'])<=F(b['cap_hi'])<=F(a['cap_hi'])
 assert F(a['target'])==F(b['target'])<F(a['cap_lo'])
print('All three independent matrix brackets are inside the finite-prefix brackets.')
