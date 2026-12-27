from fractions import Fraction as F
from pathlib import Path
import json
root=Path(__file__).resolve().parent
for name,t in [('local427','4.270052859'),('short80','4.270052859'),('union431','4.311667731')]:
 t=F(t); a=json.load(open(root/(name+'-period-audit.json')));b=json.load(open(root/(name+'-period-matrix.json')));c=json.load(open((root/'ablation/short80-cap.json') if name=='short80' else root/(name+'-cap.json')))
 assert a['period']==b['period']
 al,ah=F(a['cap_lo']),F(a['cap_hi'])
 bl,bh=F(b['cap_lo']),F(b['cap_hi'])
 cl,ch=F(c['cap_lo']),F(c['cap_hi'])
 assert t<al<=bl<=bh<=ah
 assert t<cl<=ch
 if name in ('local427','short80'):assert F('4.270052832380398')<bl<=bh<F('4.270052886931252')
 else:assert bh<F('4.311704506035894')
 print(name,len(a['period']),float(bl-t),float(bh-t),float(cl-t),float(ch-t))
